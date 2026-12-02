# Climbing Tracker

**Live demo:** [climbing-tracker-red.vercel.app](https://climbing-tracker-red.vercel.app/)

![CI](https://github.com/mateuszniechwiej/Climbing-Tracker/actions/workflows/ci.yml/badge.svg)

A personal full-stack climbing application designed to log climbing sessions, track grades and monitor progress over time.

Originally developed as a React application, the project is now being extended with a Django backend and PostgreSQL database.

## Project Status

- ✅ React frontend deployed (March 2026)
- ✅ Automated testing and CI workflows
- ✅ Django backend initialized (December 2026)
- ✅ PostgreSQL database connected
- ✅ Initial database migrations applied
- 🚧 REST API and frontend integration in development

The current live demo uses client-side IndexedDB storage.

## Technology Stack

### Frontend

- React
- JavaScript
- Tailwind CSS
- IndexedDB
- Vitest
- Playwright
- ESLint

### Backend

- Python 3.12
- Django 5.2 LTS
- PostgreSQL 17
- Psycopg 3
- Docker

### DevOps

- Git and GitHub
- GitHub Actions
- Vercel
- Environment-based configuration

## Project Structure

```text
Climbing-Tracker/
├── src/
│   ├── components/
│   │   ├── AddSession.jsx
│   │   ├── SessionList.jsx
│   │   └── Stats.jsx
│   ├── App.jsx
│   ├── index.css
│   └── main.jsx
├── api/
│   ├── config/
│   │   ├── __init__.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── asgi.py
│   │   └── wsgi.py
│   ├── manage.py
│   └── requirements.txt
├── tests/
├── .github/
│   └── workflows/
├── .gitignore
└── README.md
```

## Frontend Features

| Feature | Status |
|---------|--------|
| React state management | ✅ Done |
| Add climbing sessions | ✅ Done |
| IndexedDB persistence | ✅ Done |
| Climbing grade colours | ✅ Done |
| Session statistics | ✅ Done |
| Delete sessions | ✅ Done |
| Edit sessions | ✅ Done |
| CSV export and import | ✅ Done |
| Unit tests (Vitest) | ✅ Done |
| E2E tests (Playwright) | ✅ Done |
| ESLint and React Hooks rules | ✅ Done |
| PropTypes validation | ✅ Done |
| GitHub Actions CI | ✅ Done |
| Vercel deployment | ✅ Done |

## Backend Roadmap

| Feature | Status |
|---------|--------|
| Python virtual environment | ✅ Done |
| Django project initialization | ✅ Done |
| PostgreSQL configuration | ✅ Done |
| Environment-based credentials | ✅ Done |
| Initial database migrations | ✅ Done |
| Dependency management | ✅ Done |
| Climbing application and models | 📋 Planned |
| Django REST Framework | 📋 Planned |
| CRUD API endpoints | 📋 Planned |
| User authentication | 📋 Planned |
| Frontend and API integration | 📋 Planned |
| Backend automated testing | 📋 Planned |
| Backend CI integration | 📋 Planned |
| Backend deployment | 📋 Planned |

## Local Development

### Frontend Setup

From the repository root:

```bash
npm install
npm run dev -- --host
```

### Backend Setup

Prerequisites:

- Python 3.12
- Docker
- PostgreSQL 17

Create and activate a virtual environment:

```bash
cd api
python3 -m venv .venv
source .venv/bin/activate
```

Install Python dependencies:

```bash
python -m pip install -r requirements.txt
```

### PostgreSQL Setup

Set the database password:

```bash
read -rsp "Database password: " DB_PASSWORD
export DB_PASSWORD
echo
```

Create a local PostgreSQL container:

```bash
docker run --name pg17 \
  -e POSTGRES_PASSWORD="$DB_PASSWORD" \
  -e POSTGRES_DB=climbing_tracker \
  -p 127.0.0.1:5432:5432 \
  -v climbing_pgdata:/var/lib/postgresql/data \
  -d postgres:17
```

If the container already exists, start it instead:

```bash
docker start pg17
```

If the existing container does not contain the project database, create it:

```bash
docker exec -it pg17 createdb -U postgres climbing_tracker
```

### Environment Variables

Configure the database credentials:

```bash
export DB_USER=postgres

read -rsp "Database password: " DB_PASSWORD
export DB_PASSWORD
echo
```

The password must match the existing PostgreSQL user's password.

Generate a local Django secret key:

```bash
export DJANGO_SECRET_KEY="$(python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())')"
```

These environment variables are available for the current terminal session only. Generating a new secret key may invalidate existing signed sessions and tokens.

### Database Migrations

Apply existing migrations:

```bash
python manage.py migrate
```

Check migration status:

```bash
python manage.py showmigrations
```

When Django models are modified, generate new migrations:

```bash
python manage.py makemigrations
```

Apply the generated migrations:

```bash
python manage.py migrate
```

### Run the Backend

Start the Django development server:

```bash
python manage.py runserver
```

The backend is available locally at:

http://127.0.0.1:8000/

## Testing and Linting

Run frontend commands from the repository root.

### Unit Tests

```bash
npm test
```

### Vitest Interactive UI

```bash
npm run test:ui
```

### Test Coverage

```bash
npm run test:coverage
```

### ESLint

```bash
npm run lint
```

### Django System Checks

From the `api` directory:

```bash
python manage.py check
```

## Playwright E2E Testing

End-to-end tests are located under `tests/e2e` and configured through `playwright.config.js`.

Install browser dependencies:

```bash
npx playwright install --with-deps
```

Run the full Playwright suite:

```bash
npx playwright test
```

## Continuous Integration

GitHub Actions workflows:

- `.github/workflows/ci.yml`: runs ESLint and unit tests using `npm test -- --run`.
- `.github/workflows/playwright.yml`: runs Playwright E2E tests and uploads the `playwright-report/` artifact.

Backend CI integration is planned.

## Deployment

- **Frontend:** [Vercel](https://climbing-tracker-red.vercel.app/)
- **Repository:** [GitHub](https://github.com/mateuszniechwiej/Climbing-Tracker)
- **Backend:** Local development

### GitHub Deployment

```bash
npm run deploy
```

### Vercel Production Deployment

```bash
vercel --prod
```

## Security and Configuration

Sensitive credentials are managed through environment variables and must not be committed to version control.

The following files and directories are excluded through `.gitignore`:

- Python virtual environments
- Python cache files
- Local database files
- Environment files

The current Django configuration is intended for local development, not production.

## Attribution

Climbing icon by [Freepik](https://www.flaticon.com/free-icons/climbing) from [Flaticon](https://www.flaticon.com/).
