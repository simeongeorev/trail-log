# TrailLog

**TrailLog** is a Django web application and REST API for discovering hiking trails across national parks, logging trail condition reports, and sharing community reviews.

- **Live Demo:** https://trail-log-ycxe.onrender.com/
- **Repository:** https://github.com/simeongeorev/trail-log

---

## Tech Stack & Dependencies

- **Backend:** Python 3.14, Django 6.1, Django REST Framework
- **Database:** PostgreSQL (`psycopg2-binary`, `dj-database-url`)
- **Asynchronous Processing:** Celery + Redis (background photo resizing, with automatic inline fallback)
- **Static & Media:** WhiteNoise, Pillow
- **Production Server:** Gunicorn on Render

All Python dependencies are pinned in `requirements.txt`.

---

## Project Structure

The project is organized into five Django apps:

- **`accounts`** — Custom user model (`TrailUser`), registration, login/logout, and profile views.
- **`parks`** — `NationalPark` and `TrailFeature` models, list/detail views, and the `0002_seed_initial_data` data migration that seeds the two permission groups and starter parks/features on `migrate`.
- **`trails`** — `Trail` model, search/filtering, full CRUD views, and a saved-trails page.
- **`conditions`** — `ConditionReport` and `TrailReview` models with full CRUD views, plus a Celery task (`resize_condition_photo`) that downsizes uploaded condition photos (falling back to inline execution if the Celery broker is unavailable).
- **`api`** — Django REST Framework endpoints for listing/filtering trails and managing condition reports, protected by `IsAuthenticatedOrReadOnly` and a custom `IsAuthorOrReadOnly` permission.

---

## How TrailLog Works

### Access & Permissions
- **Public (Anonymous Users):** Can browse national parks, search and view trails, read condition reports and reviews, and query public `GET` endpoints under `/api/`.
- **Authenticated Users:** Can create and manage their own trails, post condition reports and reviews, save favorite trails, and write to the API.
- **User Groups (Seeded Automatically):**
  - **`Hikers`** — Standard permissions to view parks and create/manage trails, condition reports, and reviews.
  - **`Park Rangers`** — Full permissions across `parks`, `trails`, and `conditions`.

### Creating Parks & Trail Features
- **Starter Data:** Running `python manage.py migrate` automatically seeds starter `NationalPark` and `TrailFeature` records so the app is ready to use immediately.
- **Adding More Parks & Features:** Log in to the Django Admin panel (`/admin/`) as a superuser or staff member to create, edit, or remove **National Parks** and **Trail Features**.

### Creating & Managing Trails
1. Register or log in to your account.
2. Navigate to the **Trails** section and click **Create Trail** (or **Add Trail**).
3. Select a **National Park**, enter the trail details (name, difficulty, distance, elevation, description), and choose any applicable **Trail Features**.
4. Trail authors can edit or delete their own trails from the trail detail page.

### Posting Condition Reports & Reviews
1. Open any **Trail** detail page while logged in.
2. Submit a **Condition Report** (with an optional photo) or a **Trail Review**.
3. When a photo is attached to a condition report, `resize_condition_photo` automatically resizes it in the background via Celery/Redis (or inline if no broker is running).
4. Authors can edit or delete their own condition reports and reviews from the UI or via `/api/conditions/<pk>/`.

---

## Local Setup & Installation

### 1. Clone the Repository

```bash
git clone https://github.com/simeongeorev/trail-log.git
cd trail-log
```

### 2. Create & Activate a Virtual Environment

Windows (PowerShell):

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
py -3.14 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Start a Local PostgreSQL Database

Option A — Docker:

```bash
docker run --name traillog-postgres \
  -e POSTGRES_DB=traillog_db \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=postgres \
  -p 5432:5432 \
  -d postgres
```

Option B — Existing local PostgreSQL: create a database named `traillog_db` (matching `DB_NAME` in `.env`).

### 5. Configure Environment Variables (`.env`)

Create a `.env` file in the project root (next to `manage.py`). You can copy `.env.example` and adjust as needed:

```env
SECRET_KEY=replace-with-a-50-plus-char-random-secret-key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

# PostgreSQL
DB_NAME=traillog_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=127.0.0.1
DB_PORT=5432

# Email (prints to the terminal during local development)
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend

# Celery / Redis (optional locally)
CELERY_BROKER_URL=redis://127.0.0.1:6379/0
CELERY_RESULT_BACKEND=redis://127.0.0.1:6379/0
```

| Variable | Required | Default | Purpose |
| --- | --- | --- | --- |
| `SECRET_KEY` | yes | — | Django secret key (any long random string). |
| `DEBUG` | no | `False` | Set `True` locally; keep `False` in production. |
| `ALLOWED_HOSTS` | no | `127.0.0.1,localhost` | Comma-separated allowed hostnames. |
| `DB_NAME` | no | `traillog_db` | PostgreSQL database name (ignored if `DATABASE_URL` is set). |
| `DB_USER` | no | `postgres` | PostgreSQL user (ignored if `DATABASE_URL` is set). |
| `DB_PASSWORD` | no | `postgres` | PostgreSQL password (ignored if `DATABASE_URL` is set). |
| `DB_HOST` | no | `127.0.0.1` | PostgreSQL host (ignored if `DATABASE_URL` is set). |
| `DB_PORT` | no | `5432` | PostgreSQL port (ignored if `DATABASE_URL` is set). |
| `DATABASE_URL` | no | — | Full database URL; overrides `DB_*` when set (used in production). |
| `EMAIL_BACKEND` | no | `django.core.mail.backends.smtp.EmailBackend` | Use `console.EmailBackend` locally to print emails to the terminal. |
| `CELERY_BROKER_URL` | no | `redis://127.0.0.1:6379/0` | Celery broker URL (optional; inline fallback runs if unreachable). |
| `CELERY_RESULT_BACKEND` | no | `redis://127.0.0.1:6379/0` | Celery result backend URL. |

### 6. Apply Migrations (Seeds Groups, Parks & Features)

```bash
python manage.py migrate
```

This creates all tables and automatically runs `parks/migrations/0002_seed_initial_data.py` to seed the `Hikers` and `Park Rangers` groups, starter national parks, and trail features.

### 7. (Optional) Create an Admin Superuser

```bash
python manage.py createsuperuser
```

### 8. Run the Development Server

```bash
python manage.py runserver
```

*(Optional)* If you have Redis running locally and want to process tasks in a separate Celery worker, start it in a second terminal:

```bash
celery -A terra_log worker --loglevel=info
```

Open [http://localhost:8000](http://localhost:8000) in your browser.

### Running Tests

```bash
python manage.py test
```

---

## REST API

All endpoints live under `/api/`:

| Method | Endpoint | Permissions |
| --- | --- | --- |
| `GET` | `/api/trails/` (filters: `?difficulty=`, `?park=`) | Public |
| `GET` / `POST` | `/api/trails/<trail_pk>/conditions/` | Read: public; Write: authenticated |
| `GET` / `PATCH` / `PUT` / `DELETE` | `/api/conditions/<pk>/` | Read: public; Write: author only |

---

## Deployment (Render)

The application is deployed on **Render** using `build.sh` and `gunicorn`:

- **Build Command:** `./build.sh` — installs requirements, runs `collectstatic --no-input`, applies migrations, and creates the admin superuser if `DJANGO_SUPERUSER_*` variables are set.
- **Start Command (Web):** `gunicorn terra_log.wsgi:application`
- **Asynchronous Tasks:** If a Redis instance and dedicated Celery worker (`celery -A terra_log worker --loglevel=info`) are attached, photo resizing runs on the worker; on the free web-only tier without Redis, it falls back to running inline automatically.

**Environment Variables configured in Render:**

- `DATABASE_URL` — Render Managed PostgreSQL internal connection string
- `SECRET_KEY` — Long random production secret key
- `DEBUG=False` — Enables `SECURE_SSL_REDIRECT` and secure session/CSRF cookies
- `EMAIL_BACKEND` — SMTP backend (or console backend if email delivery is not configured)
- `DJANGO_SUPERUSER_USERNAME`, `DJANGO_SUPERUSER_EMAIL`, `DJANGO_SUPERUSER_PASSWORD` — Optional credentials used by `build.sh` to create the initial `/admin/` superuser on deploy
- `CELERY_BROKER_URL`, `CELERY_RESULT_BACKEND` — Optional Redis URLs when using a dedicated Celery worker service

`RENDER_EXTERNAL_HOSTNAME` is injected automatically by Render and appended to `ALLOWED_HOSTS`.
