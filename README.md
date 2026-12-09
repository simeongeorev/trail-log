# TrailAtlas

---

## Prerequisites

Before you begin, ensure you have the following installed on your machine:
* **Python** (3.8+ recommended)
* **Docker** (or a local PostgreSQL instance)
* **Git**

---

## Local Setup

Follow these steps to get your local development environment up and running:

### 1. Clone the Repository & Set Up a Virtual Environment

Clone the project to your local machine, create a virtual environment, and install the required dependencies:

```bash
git clone https://github.com/simeongeorev/trail-log.git
cd trailatlas

python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Start a Local PostgreSQL Database

Spin up a local PostgreSQL container using Docker:

```bash
docker run --name trailatlas-postgres \
  -e POSTGRES_DB=trailatlas_db \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=postgres \
  -p 5432:5432 \
  -d postgres
```

### 3. Configure Environment Variables

Create a `.env` file in the project root (in the same directory as `manage.py`) using `.env.example` as a template, and populate it with your local configuration:

### 4. Apply Migrations & Run the Server

Run the database migrations, create an admin superuser, and start the Django development server:

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
