# ePitch cloud expansion notes

This document is a migration checklist for the future move from local XAMPP development to a cloud provider. It is a planning document, not a deployment recipe for a specific provider. Review the provider's current supported runtimes and database versions before choosing exact versions.

## Current local baseline

Last verified locally on 2026-12-30:

- OS: Windows 8.0, 64-bit
- Python: 3.8
- Django: 4.2.30
- Database driver: PyMySQL 1.1.2
- Database engine: MariaDB 10.4.32, bundled with XAMPP 3.3.0
- Django database backend: `django.db.backends.mysql`
- Database name: `epitch_db`
- Database user: `epitch_user`
- Local database host/port: `127.0.0.1:3306`

The current runtime versions reflect local machine constraints. Do not assume they should be copied unchanged to a new cloud environment.

## 1. Choose the hosting architecture

Before migrating, decide:

- Cloud provider and region.
- Linux application runtime (prefer a currently supported Ubuntu or Debian LTS image).
- Application hosting model: virtual machine, container platform, or platform-as-a-service.
- Database hosting model: managed MariaDB/MySQL service or a separately managed database server.
- Domain name, DNS, and TLS termination.
- How background jobs, scheduled tasks, and realtime features (Django Channels/Daphne) will be hosted if they are enabled.

Keep the application and database independently deployable. Do not make the production application depend on XAMPP.

## 2. Select supported runtime versions

At migration time, choose a Python version supported by the selected Django LTS release and by every pinned dependency.

The current local Python 3.8 / Django 4.2 combination is a compatibility baseline for this Windows 8 development machine, not a recommended new cloud runtime. Plan a deliberate upgrade to a currently supported Python release and a Django release that supports it.

Before upgrading:

1. Review Django's official supported-version and release notes.
2. Review Python's supported-version schedule.
3. Check every dependency in `requirements.txt` for compatibility.
4. Upgrade in a separate branch and run the full test suite.
5. Regenerate and review dependency pins after testing.

Do not upgrade Django, Python, or major dependencies directly on the production server without testing the upgrade locally or in staging.

## 3. Select the production database version

The local database is MariaDB 10.4.32. It is suitable as the current local compatibility target, but it is an old series and should not be selected for a new production deployment.

When choosing the cloud database:

- Prefer a currently maintained MariaDB LTS release offered by the provider.
- Confirm the selected Django release supports that MariaDB version.
- Check the provider's upgrade policy, backup retention, storage limits, connection limits, and restore procedure.
- Keep the database engine MariaDB/MySQL-compatible to avoid an unnecessary database-backend rewrite.
- Test migrations and representative queries against the exact major/minor version offered by the provider.

Do not assume a cloud provider offers MariaDB merely because it offers MySQL. Confirm the actual engine and compatibility guarantees.

## 4. Keep configuration environment-based

The Django settings already read database connection values from environment variables. Preserve this pattern.

Set the production equivalents of:

- `DJANGO_DEBUG`
- `DJANGO_SECRET_KEY`
- `DJANGO_ALLOWED_HOSTS`
- `MYSQL_DATABASE`
- `MYSQL_USER`
- `MYSQL_PASSWORD`
- `MYSQL_HOST`
- `MYSQL_PORT`

Use the provider's database hostname and credentials in production. Never point the deployed application at the developer's local XAMPP instance.

Keep local `.env` files out of Git. Configure production variables through the hosting provider's environment-variable or secret configuration.

## 5. Prepare static and uploaded media

Before deployment, review:

- Run `python manage.py collectstatic` as part of the deployment process.
- Serve static assets through the chosen web server, CDN, or object storage.
- Move user-uploaded media out of the application container/ephemeral filesystem to persistent object storage or another durable volume.
- Configure `STATIC_ROOT`, `MEDIA_ROOT`, and the corresponding storage settings for the chosen hosting platform.
- Confirm that uploaded profile avatars remain available after application restarts and redeployments.

## 6. Database migration and data transfer

For a new empty production database:

1. Create the production database and application database user.
2. Configure the production environment variables.
3. Deploy the application code.
4. Run `python manage.py migrate`.
5. Create the initial administrator account with `python manage.py createsuperuser`.
6. Verify login, registration, profile creation, and admin access.

If local user data must be transferred:

1. Stop writes to the local application during the final export.
2. Create a database dump using MariaDB's `mysqldump`.
3. Transfer the dump securely to the migration environment.
4. Import it into the production database.
5. Verify table counts, user records, foreign-key relationships, and uploaded media.
6. Re-enable application writes only after validation.

Test the export/import process on a staging database before the actual cutover. Keep a verified backup until the new deployment has been accepted.

## 7. Production application process

Do not use Django's `runserver` as the public production server.

Choose a production process appropriate to the hosting platform, for example:

- Gunicorn for a conventional WSGI deployment.
- Daphne or another ASGI server if the deployed application needs ASGI/Channels functionality.
- Nginx or the platform's ingress/reverse proxy for HTTP and TLS handling.

Confirm which entry point is actually needed by the deployed ePitch features. Do not run multiple application servers without a clear reason.

## 8. Pre-launch verification checklist

- [ ] Python and Django versions are supported and compatible.
- [ ] All dependencies install successfully on the cloud Linux runtime.
- [ ] The production MariaDB version is maintained and supported by the selected Django version.
- [ ] Production environment variables are configured.
- [ ] The application connects using the production database user, not the database root account.
- [ ] All migrations apply successfully to a clean staging database.
- [ ] Login, registration, logout, profile, and admin workflows pass.
- [ ] Static files are collected and served.
- [ ] Uploaded media uses durable storage.
- [ ] Database backups and a restore test are in place.
- [ ] Domain, DNS, and HTTPS are configured.
- [ ] Application logs and database monitoring are accessible.
- [ ] A rollback plan and previous working release are available.

## 9. Useful references

- Django database documentation: https://docs.djangoproject.com/en/stable/ref/databases/
- Django deployment checklist: https://docs.djangoproject.com/en/stable/howto/deployment/checklist/
- Django supported versions: https://www.djangoproject.com/download/
- Python supported versions: https://devguide.python.org/versions/
- MariaDB documentation: https://mariadb.com/kb/en/

---

Review and update this document immediately before selecting a provider. Cloud product names, supported versions, pricing, and service limits change over time.
