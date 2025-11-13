# {{ cookiecutter.project_name }}

[![CI]({{ cookiecutter.project_url }}/actions/workflows/ci.yml/badge.svg)]({{ cookiecutter.project_url }}/actions/workflows/ci.yml)
[![Python {{ cookiecutter.python_version }}](https://img.shields.io/badge/python-{{ cookiecutter.python_version }}-blue.svg)](https://www.python.org/downloads/)
[![Django {{ cookiecutter.django_version }}](https://img.shields.io/badge/django-{{ cookiecutter.django_version }}-green.svg)](https://docs.djangoproject.com/)
[![Code style: ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![Coverage](https://img.shields.io/badge/coverage-90%25-brightgreen.svg)]()

{{ cookiecutter.description }}

---

## 🛠️ Tech Stack

| Component | Technology | Purpose |
|-----------|------------|----------|
| **Framework** | Django {{ cookiecutter.django_version }} | Web Framework |
| **API** | Django REST Framework | API Development & OpenAPI Docs |
| **Database** | PostgreSQL 15+ | Primary Database |
| **Cache & Message Broker** | Redis 7+ | Caching & Background Task Queues |
{% if cookiecutter.use_celery == 'yes' %}| **Async Tasks** | Celery 5.5 | Background Task Processing |{% endif %}
| **Testing** | Pytest | Test Framework |
| **Code Quality** | Ruff + MyPy | Linting, Formatting & Type Checking |
| **Security** | Bandit + Safety | Vulnerability Scanning |
{% if cookiecutter.use_sentry == 'yes' %}| **Error Tracking** | Sentry | Real-time Error Monitoring |{% endif %}

---

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose

### Get Started in 2 Steps

1.  **Start the development environment:**
    The `setup` command builds the containers, runs database migrations, and prepares the `.env` file.
    ```bash
    make setup
    ```

2.  **Access your application:**
    The initial setup automatically creates a superuser for you:
    - **Username:** `admin`
    - **Password:** `admin123`

    You can now access the main endpoints:
    - **API Docs:** [http://127.0.0.1:{{ cookiecutter.docker_web_port }}/api/docs/](http://127.0.0.1:{{ cookiecutter.docker_web_port }}/api/docs/)
    - **Admin:** [http://127.0.0.1:{{ cookiecutter.docker_web_port }}/admin/](http://127.0.0.1:{{ cookiecutter.docker_web_port }}/admin/)
    - **Health:** [http://127.0.0.1:{{ cookiecutter.docker_web_port }}/health/](http://127.0.0.1:{{ cookiecutter.docker_web_port }}/health/)

---

## ⚙️ Development Commands

All commands are executed via `make`.

| Command | Description |
|---|---|
| `make setup` | 🚀 **Initial setup:** builds containers, runs migrations, and creates a default superuser. |
| `make up` | ⬆️ Starts all services in the background. |
| `make down` | ⬇️ Stops all services. |
| `make test` | 🧪 Runs the full test suite with coverage report. |
| `make quality` | ✅ Runs all code quality checks (lint, format, types, tests). |
| `make shell` | 🐚 Opens a Django shell inside the running container. |
| `make superuser` | 👤 Creates a new, interactive superuser. |
| `make logs` | 📋 Tails the logs for all running services. |
| `make help` | ❓ Shows all available commands. |

---

## 🏗️ Architecture Overview

This project follows **Clean Architecture** principles to ensure separation of concerns and maintainability.

- **`src/apps/`**: Contains the different business domains of the application. Each app is a self-contained module.
- **`src/{{ cookiecutter.package_name }}/`**: Holds the project-level configuration, including settings, URL routing, and ASGI/WSGI entrypoints.
- **Service Layer**: Business logic is encapsulated in services, decoupled from Django's views.
- **Repository Pattern**: Data access is abstracted through repositories, making it easy to switch data sources and mock for tests.

---

## 🧪 Testing & Quality

This template is configured with a comprehensive quality suite.

Run all checks with a single command:
```bash
make quality
```

This command executes:
- **`pytest`**: For unit and integration tests.
- **`ruff`**: For code formatting and linting.
- **`mypy`**: For static type checking.
- **`bandit` & `safety`**: For security vulnerability scanning.

---

## 🚀 Production & Deployment

This project is configured for production deployment using Docker.

The `docker-compose.prod.yml` file orchestrates the `nginx` and `django` services for a production environment.

**To deploy to production:**

1.  Ensure your production `.env` file is configured with your domain, secrets, and `DJANGO_SETTINGS_MODULE={{ cookiecutter.package_name }}.settings.production`.
2.  Build and run the production containers:
    ```bash
    docker-compose -f docker-compose.prod.yml up -d --build
    ```

This will start the application served by Nginx, ready to handle production traffic.

---

## ⚖️ License

Licensed under the **{{ cookiecutter.license }} License**.

---

**Generated with [Django Enterprise Cookiecutter Template](https://github.com/CFBruna/cookiecutter-django-enterprise)** ⚡
