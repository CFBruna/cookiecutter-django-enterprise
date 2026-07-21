# Django Enterprise Cookiecutter Template

### Template Cookiecutter para projetos Django com Docker, CI/CD e Clean Architecture

[![Python 3.12](https://img.shields.io/badge/python-3.12-blue.svg)](https://www.python.org/downloads/)
[![Django 5.2](https://img.shields.io/badge/django-5.2-green.svg)](https://docs.djangoproject.com/)
[![Cookiecutter](https://img.shields.io/badge/cookiecutter-template-orange.svg)](https://github.com/cookiecutter/cookiecutter)

Template Cookiecutter que gera projetos Django com arquitetura em camadas, Docker, CI/CD e ferramentas de qualidade configuradas.

---

## Funcionalidades

- Arquitetura com Service Layer e Repository Pattern.
- Docker multi-stage com ambiente de desenvolvimento e produção.
- CI/CD com GitHub Actions: lint, type check, security scan, testes.
- pytest, MyPy, Ruff, Bandit e pre-commit configurados.
- Suporte opcional a Celery e Sentry.

---

## Stack

- Python 3.12
- Django 5.2
- Docker
- PostgreSQL
- Redis
- Celery

---

## Como Usar

```bash
pip install cookiecutter
cookiecutter https://github.com/CFBruna/cookiecutter-django-enterprise.git
cd <nome-do-projeto>
make setup
```

### Acessos
- **API Docs:** http://localhost:8000/api/docs/
- **Admin:** http://localhost:8000/admin/
- **Health Check:** http://localhost:8000/health/

---

## 📄 Licença

Proprietária. Consulte o arquivo LICENSE para mais detalhes.