# 🚀 Django Enterprise Cookiecutter Template

[![License](https://img.shields.io/badge/license-Proprietary-red.svg)]()
[![Python 3.12](https://img.shields.io/badge/python-3.12-blue.svg)](https://www.python.org/downloads/)
[![Django 5.2](https://img.shields.io/badge/django-5.2-green.svg)](https://docs.djangoproject.com/)
[![Cookiecutter](https://img.shields.io/badge/cookiecutter-template-orange.svg)](https://github.com/cookiecutter/cookiecutter)

**Enterprise-ready Django template** that generates production-ready projects with modern development practices, Docker support, and comprehensive DevOps configuration.

**✨ Based on:** [django-enterprise-template](https://github.com/CFBruna/django-enterprise-template.git) - A proven production Django architecture.

---

## 🎯 What This Template Generates

This Cookiecutter template creates a **complete Django project** with enterprise-level features:

### 🏗️ **Architecture & Patterns**
- **Service Layer Pattern** for business logic separation
- **Repository Pattern** for data access abstraction
- **Clean Architecture** principles throughout
- **Domain Events** for loose coupling
- **Dependency Injection** for testable code

### 🚀 **DevOps & Infrastructure**
- **Multi-stage Docker builds** for optimized production images
- **Docker Compose** for complete development environment
- **GitHub Actions CI/CD** with comprehensive pipeline
- **Pre-commit hooks** for code quality enforcement
- **Health checks** for all services

### 🧪 **Quality & Testing**
- **pytest** with high coverage requirements
- **Type checking** with MyPy
- **Code formatting** with Ruff
- **Security scanning** with Bandit + Safety
- **Automated testing** in CI/CD pipeline

### 📊 **Monitoring & Observability**
- **Health endpoints** for service monitoring
- **Structured logging** for better debugging
- **Error tracking** with Sentry (optional)
- **Performance monitoring** ready

---

## 🚀 Quick Start

### Prerequisites
- Python 3.12+
- [Cookiecutter](https://cookiecutter.readthedocs.io/en/stable/installation.html)
- Docker & Docker Compose

### Generate Your Project

```
# Install cookiecutter
pip install cookiecutter

# Generate project from this template
cookiecutter https://github.com/CFBruna/cookiecutter-django-enterprise.git

# Follow the interactive prompts:
# project_name: My Enterprise API
# repo_name: my-enterprise-api  
# use_celery: yes
# use_sentry: yes
# docker_web_port: 8000
# ... and more

# Navigate to your new project
cd my-enterprise-api

# Start the complete development environment
make setup
```

**🎉 That's it!** Your enterprise Django project is running with:
- API docs at http://localhost:8000/api/docs/
- Admin interface at http://localhost:8000/admin/
- Health checks at http://localhost:8000/health/

---

## ⚙️ Template Configuration Options

| Variable | Description | Default | Options |
|----------|-------------|---------|---------|
| `project_name` | Human-readable project name | `PetCare System` | Any string |
| `repo_name` | Repository/folder name | `petcare-system` | Auto-generated |
| `package_name` | Python package name | `petcare_system` | Auto-generated |
| `use_celery` | Include Celery for async tasks | `yes` | `yes` / `no` |
| `use_sentry` | Include Sentry error tracking | `yes` | `yes` / `no` |
| `docker_web_port` | Web application port | `8000` | Any valid port |
| `docker_redis_port` | Redis service port | `6379` | Any valid port |
| `license` | Project license | `Proprietary` | `MIT` / `Apache-2.0` |

---

## 🏗️ Generated Project Architecture

```
your-generated-project/
├── 📁 src/                     # Source code (Clean Architecture)
│   ├── 📁 apps/                # Django applications
│   │   └── 📁 core/            # Core app with base models
│   ├── 📁 config/              # Project configuration
│   │   ├── 📁 settings/        # Modular settings (dev/prod)
│   │   ├── 📄 urls.py          # Main URL configuration
│   │   └── 📄 celery.py        # Celery configuration (if enabled)
│   └── 📄 manage.py            # Django management
├── 📁 scripts/                 # Deployment & utility scripts
├── 📁 docs/                    # Project documentation
├── 📁 .devcontainer/           # VS Code DevContainer config
├── 📁 .github/workflows/       # GitHub Actions CI/CD
├── 🐳 docker-compose.yml       # Development environment
├── 🐳 Dockerfile              # Production-ready image
├── ⚙️ .pre-commit-config.yaml # Code quality hooks
├── 📋 Makefile                # Development commands
├── 🧪 pytest.ini              # Testing configuration
└── 📖 README.md               # Project documentation
```

---

## 💡 Why Choose This Template?

### 🎯 **For Individual Developers**
- ⚡ **Zero setup time** - complete environment in one command
- 🏗️ **Enterprise patterns** learned through practical implementation
- 🎓 **Best practices** built-in from day one
- 📚 **Well-documented** code and architecture decisions

### 🏢 **For Development Teams**
- 🔄 **Consistent** project structure across all projects
- 🚀 **Faster onboarding** for new team members
- 📊 **Quality gates** prevent technical debt
- 🛡️ **Security** considerations built-in

### 🏭 **For Production Workloads**
- 🐳 **Production-ready** Docker configuration
- 📊 **Monitoring** and health checks included
- 🔒 **Security** headers and best practices
- ⚡ **Performance** optimizations applied

---

## 🔍 Key Features Deep Dive

### 🏗️ **Enterprise Architecture**
Based on proven patterns from high-scale Django applications:
- **Service Layer** separates business logic from views
- **Repository Pattern** abstracts data access for testability
- **Domain Events** enable loose coupling between components
- **Dependency Injection** makes testing and mocking easier

### 🐳 **Production Docker Setup**
Multi-stage builds optimized for production:
- **Development**: Hot-reload, debugging tools, dev dependencies
- **Production**: Minimal image, security-hardened, optimized layers
- **Health checks** for container orchestration
- **Non-root user** for security

### 🧪 **Comprehensive Testing**
Enterprise-grade testing setup:
- **pytest** with advanced fixtures
- **Factory Boy** for test data generation
- **Coverage** reporting with failure thresholds
- **Integration tests** for critical paths
- **API testing** with DRF test client

---

## 📄 License & Usage

**This Cookiecutter template is proprietary and intended for portfolio demonstration.**

### ✅ **Allowed**
- **Viewing** and studying the template structure
- **Learning** enterprise Django development patterns
- **Understanding** DevOps and CI/CD implementations

### ❌ **Not Allowed**
- **Commercial use** of this template
- **Redistribution** or forking of the template
- **Production use** without explicit permission

**Note:** Projects *generated* by this template can be licensed under your chosen license (configurable during generation).

---

## 🙋‍♀️ About the Author

**Bruna Menezes** - Backend Developer & Software Architect

This template demonstrates expertise in:
- 🏗️ **Enterprise Architecture** (Service Layer, Repository Pattern, Clean Architecture)
- 🐳 **DevOps & Containerization** (Docker, CI/CD, GitHub Actions)
- 🧪 **Quality Engineering** (Testing, Code quality, Security scanning)
- 📊 **Production Systems** (Monitoring, Health checks, Performance)

### 🌐 **Connect**
- 🐙 **GitHub**: [@CFBruna](https://github.com/CFBruna)
- 💼 **LinkedIn**: [bruna-c-menezes](https://www.linkedin.com/in/bruna-c-menezes/)
- 📧 **Email**: brunaads.ti@gmail.com

---

### 🤝 **Inspiration & Credits**
This template was built upon the solid foundation of [django-enterprise-template](https://github.com/CFBruna/django-enterprise-template.git), incorporating enterprise-grade patterns and modern DevOps practices.

⭐ **Star this repository** if you find the architecture patterns and implementations valuable for learning enterprise Django development!