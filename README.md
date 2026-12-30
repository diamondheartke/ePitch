# ePitch

**An eFootball community and competitive platform.**

ePitch is being developed as a place where eFootball players can build their player identity, connect with the community, share football experiences, and take part in organised competition.

The project is under active development. The roadmap describes intended capabilities; a feature should not be considered available just because it appears in the roadmap or an earlier UI prototype.

## Product direction

ePitch is organised around four product pillars:

- **Player identity** — player profiles and eFootball-related information.
- **Community** — posts, discussion, squads, tactics, and highlights.
- **Competition** — tournaments, fixtures, match reporting, and rankings.
- **Football tools** — tactical and squad-building experiences.

See [Product vision](docs/VISION.md) and [Development roadmap](docs/ROADMAP.md).

## Technology stack

The current Django application uses:

- Python 3.8+
- Django 4.2
- Django Channels and Daphne for the ASGI/realtime foundation
- SQLite for the default local development database
- MariaDB/MySQL as an optional database backend through PyMySQL
- Django templates, CSS, and JavaScript for the current web interface

The repository also contains a React/Vite prototype under `src/`. Treat it as a design and interaction reference unless a feature is deliberately integrated into the Django application. Django is the primary application.

## Requirements

- Python 3.8 or a compatible newer Python version
- pip
- Git
- For the optional MariaDB setup: MariaDB/MySQL server

On Windows, use a Python installation compatible with your operating system. The dependency versions in `requirements.txt` are the project's pinned baseline.

## Local setup

Run these commands from the repository root.

1. Clone the repository and enter it:

   ```bash
   git clone https://github.com/diamondheartke/ePitch.git
   cd ePitch
   ```

2. Create and activate a virtual environment:

   **Windows Command Prompt**
   ```bat
   python -m venv venv
   venv\Scripts\activate
   ```

   **macOS/Linux**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. Apply database migrations:

   ```bash
   python manage.py migrate
   ```

   SQLite is selected by default, so no database server is required for a basic local run.

5. Start the development server:

   ```bash
   python manage.py runserver
   ```

6. Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser.

## Optional MariaDB configuration

The settings support MariaDB/MySQL when `USE_MYSQL` is enabled. Create a local `.env` file in the repository root and configure:

```dotenv
DJANGO_DEBUG=true
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost

USE_MYSQL=true
MYSQL_DATABASE=epitch_db
MYSQL_USER=epitch_user
MYSQL_PASSWORD=replace-with-your-local-password
MYSQL_HOST=127.0.0.1
MYSQL_PORT=3306
```

Create the database and database user in your MariaDB server before running migrations. Keep `.env` private and do not commit real credentials. If `USE_MYSQL` is false or omitted, Django uses SQLite.

## Useful commands

```bash
python manage.py check
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Project layout

```text
core/       Django project settings, URLs, ASGI and WSGI
apps/       Django applications
templates/  Django templates
static/     CSS, JavaScript and static assets
src/        React/Vite prototype and reference components
docs/       Project documentation
manage.py   Django management entry point
requirements.txt
```

## Player profiles

The profile system provides public UUID-based player IDs, editable display names and player details, avatar and cover-photo uploads, profile visibility controls, and authenticated profile editing. The public UUID is stable even if a player changes their display name. Account registration and login use Django's built-in password hashing and password validators.

After pulling profile-system changes into an existing checkout, apply the new database migration:

```bash
python manage.py migrate
python manage.py test apps.profiles
```

Profile media is stored under `MEDIA_ROOT`. Profile images are delivered through permission-aware Django routes, so private-profile images are not exposed by a public `/media/` directory. Do not configure your production web server or object storage to bypass those access checks; use private storage and authenticated delivery or short-lived signed URLs.

## Development status

ePitch is an evolving project. Some concepts represented in prototype components or the roadmap are not yet implemented as complete, production-ready Django features. The roadmap is the planning source of truth for intended development, not a feature-availability checklist.

## Contributing

For now, keep changes focused and consistent with the Django application as the primary product. Before building a new feature, check the roadmap and existing implementation so that working functionality is extended rather than duplicated.

## License

No license has been declared yet. Unless a license is added to this repository, the source should not be assumed to be available for unrestricted reuse.
