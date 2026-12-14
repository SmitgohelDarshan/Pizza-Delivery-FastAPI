# 🍕 FastAPI Pizza Delivery API

A RESTful Pizza Delivery backend application built from scratch using **Python and FastAPI**.

![Python](https://img.shields.io/badge/Python-3.12+-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Framework-009688?logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-4169E1?logo=postgresql&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-ORM-D71F00?logo=sqlalchemy&logoColor=white)
![Pydantic](https://img.shields.io/badge/Pydantic-Validation-E92063?logo=pydantic&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Containerization-2496ED?logo=docker&logoColor=white)

---

## 🧭 Table of Contents

- [Overview & Vision](#-overview--vision)
- [What I'm Building](#-what-im-building)
- [Development Roadmap](#-development-roadmap)
- [Planned Tech Stack](#-planned-tech-stack)
- [Expected Project Structure](#-expected-project-structure)
- [Getting Started](#-getting-started)
  - [Prerequisites](#1-prerequisites)
  - [Clone & Run Locally](#2-clone--run-locally)
  - [Interactive API Documentation](#3-interactive-api-documentation)
- [API Preview](#-api-preview)
- [Learning Objectives](#-learning-objectives)
- [Database Relationships (Stage 04)](#database-relationships-stage-04)
---

## 💡 Overview & Vision

This project aims to build a complete **Pizza Delivery REST API** from the ground up using FastAPI.

The idea is to develop a backend system that handles the essential operations of an online pizza ordering platform, including user management, pizza catalogues, order processing, and delivery tracking.

Rather than building isolated API endpoints, this repository focuses on developing a structured backend application while exploring modern Python backend development concepts such as database integration, authentication, authorization, and application architecture.

The project is being developed incrementally, with each stage introducing new concepts and improving the overall application.

---

## 🎯 What I'm Building

The application is designed to support the following functionalities:

- **Pizza Catalogue Management:** Managing pizza products, categories, prices, descriptions, and availability through RESTful CRUD operations.
- **User Management:** Customer registration, login, user profiles, and account management.
- **Authentication & Security:** Secure password hashing, JWT-based authentication, protected endpoints, and role-based authorization.
- **Order Management:** Placing pizza orders, managing order items, calculating order totals, and handling customer orders.
- **Order Tracking:** Managing order statuses such as Pending, Confirmed, Preparing, Out for Delivery, and Delivered.
- **Database Management:** Integrating PostgreSQL with SQLAlchemy ORM and managing database schema changes using Alembic.
- **API Documentation:** Providing interactive API documentation through FastAPI's Swagger UI.
- **Containerization & Deployment:** Preparing the application for containerized development and deployment using Docker.

---

## 🗺️ Development Roadmap

The project will be developed through the following stages:

| Stage | Focus Area |
|:---:|---|
| **01** | Project initialization, environment setup, FastAPI fundamentals, and basic API endpoints |
| **02** | Path parameters, query parameters, request validation, response handling, and exception handling |
| **03** | Modular project architecture, APIRouter, and separation of application components |
| **04** | PostgreSQL integration, SQLAlchemy ORM, database models, and relationships |
| **05** | Database operations, CRUD functionality, and Alembic migrations |
| **06** | User registration, login, password hashing, and JWT authentication |
| **07** | Protected endpoints, current-user dependencies, and role-based authorization |
| **08** | Pizza catalogue, categories, and product management |
| **09** | Order creation, order items, order management, and order status tracking |
| **10** | API testing, validation, error handling, and application improvements |
| **11** | Docker configuration, environment management, and deployment |

---

## 🧰 Planned Tech Stack

### Core Application
- **Programming Language:** Python
- **Backend Framework:** FastAPI
- **ASGI Server:** Uvicorn
- **Data Validation:** Pydantic
- **Package Management:** uv

### Database & Persistence
- **Relational Database:** PostgreSQL
- **ORM:** SQLAlchemy
- **Database Migrations:** Alembic
- **Database Driver:** Psycopg

### Authentication & Security
- **Authentication:** JSON Web Tokens (JWT)
- **Token Management:** PyJWT
- **Password Hashing:** pwdlib with Argon2
- **Configuration Management:** Pydantic Settings

### Development & Deployment
- **API Documentation:** Swagger UI / OpenAPI
- **API Testing:** Postman
- **Containerization:** Docker
- **Version Control:** Git & GitHub

---

## 📁 Expected Project Structure

As development progresses, the application is expected to follow a modular structure similar to:

```text
Pizza-Delivery-FastAPI/
│
├── app/
│   ├── routers/                 # API route handlers
│   │   ├── auth.py              # Authentication endpoints
│   │   ├── users.py             # User management
│   │   ├── pizzas.py            # Pizza management
│   │   └── orders.py            # Order management
│   │
│   ├── models/                  # SQLAlchemy database models
│   ├── schemas/                 # Pydantic request/response schemas
│   ├── services/                # Business logic
│   ├── core/                    # Security and application settings
│   ├── database/                # Database connection and sessions
│   └── main.py                  # FastAPI application entry point
│
├── migrations/                  # Alembic migration files
├── tests/                       # Automated API tests
│
├── .env                         # Environment variables
├── .gitignore
├── pyproject.toml               # Project dependencies
├── uv.lock                      # Locked dependency versions
└── README.md
```

*Note: This represents the expected architecture. The actual structure will evolve as different development stages are implemented.*

---

## 🚀 Getting Started

Follow these instructions to set up and run the project locally.

### 1. Prerequisites

Make sure the following tools are installed:

- [Python 3.12+](https://www.python.org/downloads/)
- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Git](https://git-scm.com/)

PostgreSQL and Docker will be introduced in later development stages.

### 2. Clone & Run Locally

**Clone the repository:**

```bash
git clone https://github.com/SmitgohelDarshan/Pizza-Delivery-FastAPI
```

**Navigate to the project directory:**

```bash
cd Pizza-Delivery-FastAPI
```

**Install project dependencies:**

```bash
uv sync
```

**Run the development server:**

```bash
uv run fastapi dev main.py
```

The application will be available at:

```text
http://127.0.0.1:8000
```

### 3. Interactive API Documentation

FastAPI automatically generates interactive API documentation using OpenAPI.

Once the application is running, explore the available endpoints:

| Documentation | URL |
|---|---|
| Swagger UI | http://127.0.0.1:8000/docs |
| OpenAPI JSON | http://127.0.0.1:8000/openapi.json |

---

## 🔗 API Preview

The initial development stage introduces basic pizza management endpoints.

| HTTP Method | Endpoint | Description |
|:---:|---|---|
| GET | `/` | Welcome message |
| GET | `/pizzas` | Retrieve all pizzas |
| GET | `/pizzas/{pizza_id}` | Retrieve a pizza by ID |
| POST | `/pizzas` | Create a new pizza |
| PUT | `/pizzas/{pizza_id}` | Update an existing pizza |
| DELETE | `/pizzas/{pizza_id}` | Delete a pizza |

Additional endpoints for authentication, users, orders, and delivery tracking will be introduced throughout development.

---

## 📚 Learning Objectives

Through this project, I aim to gain practical experience in:

- Understanding FastAPI and modern Python backend development.
- Designing and developing RESTful APIs.
- Building modular and maintainable backend architectures.
- Working with PostgreSQL and SQLAlchemy ORM.
- Understanding database relationships and migrations.
- Implementing secure authentication and authorization.
- Managing application configuration and environment variables.
- Testing APIs and handling application errors.
- Containerizing and deploying backend applications.

---

## Database Relationships (Stage 04)
![Pizza Delivery Database ER Diagram](docs/database-relationships.png)