# Local MariaDB setup for ePitch (XAMPP on Windows)

ePitch uses the MariaDB server bundled with XAMPP. The verified local version is **MariaDB 10.4.32 (64-bit)** from XAMPP 3.3.0.

## 1. Start MariaDB

1. Open the XAMPP Control Panel.
2. Click **Start** beside **MySQL**. In XAMPP, this starts the bundled MariaDB server.
3. Confirm the module is running (normally shown in green).

Do not install a second MariaDB server alongside XAMPP for this setup. Both servers could compete for port 3306.

## 2. Verify the server

Open Command Prompt:

```bat
cd /d C:\xampp\mysql\bin
mysql --version
mysql -u root -e "SELECT VERSION();"
```

The current machine reports `10.4.32-MariaDB`.

If your XAMPP root account has a password, use `mysql -u root -p` and enter it when prompted. If it has no password, the command above should connect without `-p`.

## 3. Create the ePitch database and application user

Connect to MariaDB:

```bat
cd /d C:\xampp\mysql\bin
mysql -u root
```

If root has a password, use `mysql -u root -p`.

Run this SQL in the MariaDB prompt. Replace the sample password with a password you choose, and use the same value in the project's `.env` file:

```sql
CREATE DATABASE IF NOT EXISTS epitch_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

CREATE USER IF NOT EXISTS 'epitch_user'@'127.0.0.1'
  IDENTIFIED BY 'replace-with-your-local-password';

GRANT ALL PRIVILEGES ON epitch_db.*
  TO 'epitch_user'@'127.0.0.1';

FLUSH PRIVILEGES;
EXIT;
```

If `epitch_user` already exists and you need to change its password, run:

```sql
ALTER USER 'epitch_user'@'127.0.0.1'
  IDENTIFIED BY 'replace-with-your-local-password';
```

## 4. Configure Django

From the ePitch project directory, create your local environment file:

```bat
copy .env.example .env
```

Set these values in `.env`:

```ini
DJANGO_DEBUG=true
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost

MYSQL_DATABASE=epitch_db
MYSQL_USER=epitch_user
MYSQL_PASSWORD=replace-with-your-local-password
MYSQL_HOST=127.0.0.1
MYSQL_PORT=3306
```

The Django settings already use `django.db.backends.mysql` and call `pymysql.install_as_MySQLdb()`. No separate MySQL server or `mysqlclient` build is needed.

## 5. Install dependencies and create the tables

Activate the project's virtual environment, then run these commands from the folder containing `manage.py`:

```bat
python -m pip install -r requirements.txt
python manage.py check
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/accounts/login/.

## 6. Normal startup

1. Start **MySQL** in the XAMPP Control Panel.
2. Open Command Prompt in the ePitch project directory.
3. Activate the virtual environment.
4. Run `python manage.py runserver`.

Stop MariaDB from the XAMPP Control Panel when you finish.

## Troubleshooting

- **Can't connect / error 2003:** make sure XAMPP's MySQL module is running and port 3306 is available.
- **Access denied:** verify `MYSQL_USER`, `MYSQL_PASSWORD`, and the account host `127.0.0.1`.
- **Unknown database:** repeat the database creation SQL.
- **Port already in use:** check whether another MySQL/MariaDB service is already running; do not start two servers on port 3306.
- **Migration errors:** run `python manage.py check` and share the complete traceback before changing database versions.
