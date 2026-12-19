# 🍕 FastAPI Pizza Delivery API

A complete RESTful Pizza Delivery backend application built using **Python, FastAPI, and PostgreSQL**, featuring JWT authentication, role-based authorization, order management, automated testing, and Docker containerization.

![Python](https://img.shields.io/badge/Python-3.15+-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Framework-009688?logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-4169E1?logo=postgresql&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-ORM-D71F00?logo=sqlalchemy&logoColor=white)
![Pydantic](https://img.shields.io/badge/Pydantic-Validation-E92063?logo=pydantic&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Containerization-2496ED?logo=docker&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-Testing-0A9EDC?logo=pytest&logoColor=white)

---

## 🧭 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Development Roadmap](#-development-roadmap)
- [Technologies Used](#-technologies-used)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
  - [Prerequisites](#1-prerequisites)
  - [Clone Repository](#2-clone-repository)
  - [Environment Configuration](#3-environment-configuration)
  - [Run Locally](#4-run-locally)
- [Docker Setup](#-docker-setup)
- [Database Migrations](#-database-migrations)
- [API Documentation](#-api-documentation)
- [API Endpoints](#-api-endpoints)
- [Automated Testing](#-automated-testing)
- [Database Relationships](#-database-relationships)
- [Docker & Deployment Guide](#-docker--deployment-guide)
- [Learning Objectives](#-learning-objectives)

---

## 💡 Overview

This project is a complete **Pizza Delivery REST API** developed from scratch using FastAPI.

The application provides backend functionality for an online pizza ordering platform, including user registration, authentication, pizza catalogue management, order processing, and order status tracking.

The project follows a modular architecture and demonstrates practical implementation of modern backend development concepts, including:

- RESTful API development
- PostgreSQL database integration
- SQLAlchemy ORM and database relationships
- Alembic database migrations
- JWT authentication and role-based authorization
- Automated API testing with Pytest
- Docker and Docker Compose

---

## 🎯 Features

- **Pizza Catalogue Management:** Create, retrieve, update, delete, and manage pizza availability.
- **Category Management:** Manage pizza categories with CRUD operations.
- **User Management:** Customer registration, login, and current-user profile retrieval.
- **Authentication & Security:** Argon2 password hashing and JWT-based authentication.
- **Role-Based Authorization:** Different permissions for customers, staff, and administrators.
- **Order Management:** Create orders containing multiple pizzas and automatically calculate order totals.
- **Order Tracking:** Manage order statuses such as Pending, Confirmed, Preparing, Out for Delivery, Delivered, and Cancelled.
- **Order Authorization:** Customers can access their own orders, while staff and administrators can manage orders.
- **Database Management:** PostgreSQL integration with SQLAlchemy and Alembic migrations.
- **Automated Testing:** API tests using Pytest and FastAPI TestClient.
- **Containerization:** Run the API and PostgreSQL database using Docker Compose.

---

## 🗺️ Development Roadmap

| Stage | Focus Area |
|:---:|---|
| 01 | Project initialization and FastAPI fundamentals |
| 02 | Parameters, validation, responses, and exception handling |
| 03 | Modular architecture and APIRouter |
| 04 | PostgreSQL, SQLAlchemy, models, and relationships |
| 05 | CRUD operations and Alembic migrations |
| 06 | Registration, login, password hashing, and JWT |
| 07 | Protected endpoints and role-based authorization |
| 08 | Pizza catalogue and category management |
| 09 | Order creation and order status management |
| 10 | Automated testing and application improvements |
| 11 | Docker containerization and Render deployment |

---

## 🧰 Technologies Used

### Core Application
- Python 3.15+
- FastAPI
- Uvicorn
- Pydantic
- uv

### Database & Persistence
- PostgreSQL
- SQLAlchemy ORM
- Alembic
- Psycopg

### Authentication & Security
- JWT
- PyJWT
- pwdlib
- Argon2
- Pydantic Settings

### Testing & Deployment
- Pytest
- HTTPX
- Docker
- Docker Compose
- Git & GitHub

---

## 📁 Project Structure

```text
Pizza-Delivery-FastAPI/
│
├── alembic/
│   ├── versions/                 # Database migration files
│   └── env.py
│
├── app/
│   ├── core/
│   │   ├── dependencies.py       # Authentication and authorization
│   │   ├── security.py           # Password hashing
│   │   └── token.py              # JWT token handling
│   │
│   ├── database/
│   │   └── connection.py         # Database connection and sessions
│   │
│   ├── models/                   # SQLAlchemy models
│   ├── schemas/                  # Pydantic schemas
│   ├── routers/                  # API route handlers
│   └── main.py                   # FastAPI application entry point
│
├── docs/
│   ├── database-relationships.png
│   ├── pytest-testing-workflow.png
│   └── STAGE_11_DOCKER_DEPLOYMENT.md
│
├── tests/
│   ├── conftest.py
│   ├── test_auth.py
│   ├── test_basic.py
│   ├── test_category.py
│   ├── test_order.py
│   ├── test_pizza.py
│   └── test_user.py
│
├── .dockerignore
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── alembic.ini
├── pyproject.toml
├── uv.lock
└── README.md
```

---

## 🚀 Getting Started

### 1. Prerequisites

Install the following tools:

- [Python](https://www.python.org/downloads/)
- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- [Git](https://git-scm.com/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [PostgreSQL](https://www.postgresql.org/download/)

For Docker setup, also install:

- [Docker Desktop](https://www.docker.com/products/docker-desktop/)

### 2. Clone Repository

```bash
git clone https://github.com/SmitgohelDarshan/Pizza-Delivery-FastAPI.git

cd Pizza-Delivery-FastAPI
```

### 3. Environment Configuration

Create your environment file from the provided example:

```bash
copy .env.example .env
```

Update the database credentials and JWT secret in `.env`.

Example configuration:

```env
DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/pizza_delivery_db

JWT_SECRET_KEY=YOUR_SECURE_SECRET
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Create the PostgreSQL database named `pizza_delivery_db` before running the application.

**Important:** Never commit `.env` or expose your actual database credentials or JWT secret.

### 4. Run Locally

Install dependencies:

```bash
uv sync
```

Apply database migrations:

```bash
uv run alembic upgrade head
```

Start the development server:

```bash
uv run fastapi dev app/main.py
```

The API will be available at:

```text
http://127.0.0.1:8000
```

---

## 🐳 Docker Setup

Docker Compose allows you to run the FastAPI application and PostgreSQL database together without installing PostgreSQL locally.

### 1. Configure Environment Variables

Create `.env` from `.env.example` if you haven't already.

Configure the Docker PostgreSQL settings:

```env
POSTGRES_USER=postgres
POSTGRES_PASSWORD=YOUR_POSTGRES_PASSWORD
POSTGRES_DB=pizza_delivery_db

JWT_SECRET_KEY=YOUR_SECURE_SECRET
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Use a secure password and JWT secret.

### 2. Download Docker Images

```bash
docker compose pull
```

This downloads the API image from Docker Hub and the PostgreSQL image from Docker Hub.

### 3. Start Containers

```bash
docker compose up -d
```

This creates and starts the API and PostgreSQL containers in the background.

### 4. Verify Containers

```bash
docker compose ps
```

You should see the API and PostgreSQL containers running.

### 5. Apply Database Migrations

```bash
docker compose exec api alembic upgrade head
```

This creates the application tables inside the Docker PostgreSQL database.

### 6. Access the Application

| Service | URL |
|---|---|
| FastAPI | http://localhost:8000 |
| Swagger UI | http://localhost:8000/docs |
| OpenAPI JSON | http://localhost:8000/openapi.json |
| PostgreSQL | localhost:5433 |

### 7. View Container Logs

```bash
docker compose logs api
```

To view both services:

```bash
docker compose logs
```

### 8. Stop Containers

```bash
docker compose down
```

The PostgreSQL data is stored in a named Docker volume, so stopping the containers does not normally delete the database.

To remove the containers and database volume permanently:

```bash
docker compose down -v
```

**Warning:** The `-v` option deletes the persisted Docker database data.

---

## 🗄️ Database Migrations

Alembic is used to manage database schema changes.

Apply existing migrations:

```bash
uv run alembic upgrade head
```

Create a new migration after changing SQLAlchemy models:

```bash
uv run alembic revision --autogenerate -m "migration description"
```

Apply the new migration:

```bash
uv run alembic upgrade head
```

For Docker, run migration commands inside the API container using:

```bash
docker compose exec api alembic upgrade head
```

---

## 📖 API Documentation

FastAPI automatically generates interactive API documentation through OpenAPI.

After starting the application, access:

| Documentation | URL |
|---|---|
| Swagger UI | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |
| OpenAPI JSON | http://127.0.0.1:8000/openapi.json |

Swagger UI allows you to explore endpoints, provide request data, authenticate, and execute API requests.

---

## 🔗 API Endpoints

### General

| Method | Endpoint | Description |
|:---:|---|---|
| GET | `/` | Welcome message |

### User & Authentication

| Method | Endpoint | Description |
|:---:|---|---|
| POST | `/users/register` | Register a customer |
| POST | `/users/login` | Authenticate and generate JWT |
| GET | `/users/me` | Retrieve current user |

### Pizza Management

| Method | Endpoint | Description |
|:---:|---|---|
| GET | `/pizzas/` | Retrieve pizzas with optional filters |
| GET | `/pizzas/{pizza_id}` | Retrieve pizza by ID |
| POST | `/pizzas/` | Create pizza |
| PUT | `/pizzas/{pizza_id}` | Update pizza |
| DELETE | `/pizzas/{pizza_id}` | Delete pizza |
| PATCH | `/pizzas/{pizza_id}/availability` | Update pizza availability |

### Category Management

| Method | Endpoint | Description |
|:---:|---|---|
| GET | `/categories/` | Retrieve categories |
| GET | `/categories/{category_id}` | Retrieve category by ID |
| POST | `/categories/` | Create category |
| PUT | `/categories/{category_id}` | Update category |
| DELETE | `/categories/{category_id}` | Delete category |

### Order Management

| Method | Endpoint | Description |
|:---:|---|---|
| POST | `/orders/` | Create an order |
| GET | `/orders/` | Retrieve current customer's orders |
| GET | `/orders/{order_id}` | Retrieve customer's order |
| GET | `/orders/all` | Retrieve all orders |
| PATCH | `/orders/{order_id}/status` | Update order status |
| PATCH | `/orders/{order_id}/cancel` | Cancel an eligible order |

**Authorization:** Endpoint access depends on the authenticated user's role. Customers, staff, and administrators have different permissions.

---

## 🧪 Automated Testing

The project uses **Pytest and FastAPI TestClient** to test API functionality.

Run all tests:

```bash
uv run pytest -v
```

Run a specific test file:

```bash
uv run pytest tests/test_user.py -v
```

Run tests with a short summary:

```bash
uv run pytest -q
```

The tests use a separate PostgreSQL test database to avoid modifying development data.

Configure the test database in `.env.test` before running the test suite.

---

## 🗂️ Database Relationships

The database uses SQLAlchemy ORM relationships and PostgreSQL foreign keys.

![Pizza Delivery Database ER Diagram](docs/database-relationships.png)

The main relationships include:

- One Category can have many Pizzas.
- One User can have many Orders.
- One Order can have many OrderItems.
- One Pizza can appear in many OrderItems.
- Orders and Pizzas have a many-to-many relationship through OrderItems.

---

## 📚 Docker & Deployment Guide

For detailed explanations of Docker, Docker Compose, Docker Hub,
PostgreSQL connections, and Render deployment, check out:

📖 [Stage 11: Docker & Deployment Guide](docs/STAGE_11_DOCKER_DEPLOYMENT.md)

---

## 📚 Learning Objectives

Through this project, I gained practical experience in:

- Understanding FastAPI and modern Python backend development.
- Designing and developing RESTful APIs.
- Building modular and maintainable backend architectures.
- Working with PostgreSQL and SQLAlchemy ORM.
- Understanding database relationships and migrations.
- Implementing secure authentication and authorization.
- Managing application configuration and environment variables.
- Writing automated API tests with Pytest.
- Containerizing applications using Docker and Docker Compose.
- Preparing backend applications for deployment.