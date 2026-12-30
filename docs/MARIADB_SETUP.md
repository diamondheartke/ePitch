# Local MariaDB setup for ePitch (Windows)

ePitch uses a local MariaDB Server. It does not connect to a hosted database service.

## 1. Download

1. Open https://mariadb.com/downloads/.
2. Select **MariaDB Community Server**, **10.11 LTS**, and **MS Windows (64-bit)**.
3. Download the MSI installer.
4. Important: this project is developed on Windows 8.0. MariaDB's current download page does not promise Windows 8.0 compatibility. If the MSI refuses to install or start, stop and share the exact error rather than installing random DLLs or disabling Windows security.

## 2. Install the server

1. Run the downloaded MSI.
2. Accept the licence.
3. Keep **Database instance** and **Client programs** selected.
4. Choose an installation folder (the default is fine).
5. Set a strong password for the MariaDB `root` account and keep it private.
6. Enable **Install as service**. Keep the default service name (normally `MariaDB`).
7. Keep TCP port **3306** unless another local service already uses it.
8. Enable UTF-8 / utf8mb4 as the default character set if the installer offers the option.
9. Finish the installation.

## 3. Start and verify the Windows service

Open Command Prompt as Administrator:

```bat
net start MariaDB
sc query MariaDB
```

The service may already be running after installation. If `net start MariaDB` says it is already started, that is fine. If Windows reports that the service name is unknown, open Services (services.msc), find the MariaDB service, and use its exact service name.

Open a new Command Prompt and connect:

```bat
mariadb -u root -p
```

If `mariadb` is not recognised, use the full path to `mariadb.exe` inside the MariaDB installation's `bin` folder, or add that folder to PATH. Some installations also provide the client command as `mysql.exe`.

## 4. Create the ePitch database and application user

After connecting as root, run the following SQL. Replace the example password with a strong password of your own:

```sql
CREATE DATABASE epitch_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

CREATE USER 'epitch_user'@'127.0.0.1'
  IDENTIFIED BY 'replace-with-a-strong-password';

GRANT ALL PRIVILEGES ON epitch_db.*
  TO 'epitch_user'@'127.0.0.1';

FLUSH PRIVILEGES;
EXIT;
```

Do not use the root account in Django. Django gets its own restricted database user.

## 5. Configure the Django project

1. In the ePitch project folder, copy `.env.example` to `.env`.
2. Open `.env` and set `MYSQL_PASSWORD` to the exact password used when creating `epitch_user`.
3. Keep the database name, username, host and port as shown unless you changed them above.
4. Do not commit `.env` to GitHub. It contains a secret.

## 6. Install Python requirements and create tables

Activate the project's virtual environment, then run:

```bat
python -m pip install -r requirements.txt
python manage.py check
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/accounts/login/ to sign in or create an ePitch account.

## 7. Start and stop MariaDB later

```bat
net start MariaDB
net stop MariaDB
```

If the service uses a different name on your PC, substitute the name shown in Services.

## Troubleshooting

- **Can't connect / error 2003:** verify that the MariaDB service is running and port 3306 is available.
- **Access denied:** check the username, password, and that the SQL user host is `127.0.0.1`.
- **Unknown service:** find the exact MariaDB service name in `services.msc`.
- **MSI won't install on Windows 8.0:** send the exact installer error and Windows edition/build. Do not assume the newest MariaDB MSI supports Windows 8.0.
