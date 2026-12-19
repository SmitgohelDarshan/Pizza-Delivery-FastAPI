# Stage 11: Docker & Deployment 🚀

This stage covers containerization and deployment of the **Pizza Delivery API** using Docker, Docker Hub, PostgreSQL, and Render.

## 1. What is Docker?

Docker is a platform that allows developers to package an application and its dependencies into containers.

It helps applications run consistently across different environments without requiring developers to manually install every dependency.

### Important Docker Concepts

| Concept          | Description                                            |
| ---------------- | ------------------------------------------------------ |
| Docker           | Platform for building and running containers           |
| Dockerfile       | Instructions for building a Docker image               |
| Docker Image     | Packaged application containing code and dependencies  |
| Docker Container | Running instance of a Docker image                     |
| Docker Hub       | Online registry for storing and sharing Docker images  |
| Docker Compose   | Tool for managing multiple containers together         |
| Volume           | Stores persistent data outside a container's lifecycle |
| Network          | Allows containers to communicate with each other       |

### Docker Workflow

```text
Application Source Code
        |
        v
    Dockerfile
        |
        v
   Docker Image
        |
        v
    Container
        |
        v
 Running Application
```

## 2. Dockerfile

A Dockerfile defines how to build the application image.

Our project uses Python, `uv`, and FastAPI.

```dockerfile
FROM python:3.15-slim

WORKDIR /app

RUN pip install --no-cache-dir uv

COPY pyproject.toml uv.lock ./

RUN uv sync --frozen --no-dev --no-install-project

ENV PATH="/app/.venv/bin:$PATH"

COPY app ./app
COPY alembic ./alembic
COPY alembic.ini ./

EXPOSE 8000

CMD ["sh", "-c", "fastapi run app/main.py --host 0.0.0.0 --port ${PORT:-8000}"]
```

### Explanation

- `FROM`: Selects the base image.
- `WORKDIR`: Sets the working directory inside the container.
- `RUN`: Executes commands while building the image.
- `COPY`: Copies project files into the image.
- `ENV`: Sets environment variables.
- `EXPOSE`: Documents the application's listening port.
- `CMD`: Defines the default command to start the application.

### .dockerignore

This file prevents unnecessary files from being copied into the Docker image.

```text
.venv/
__pycache__/
.pytest_cache/
.git/
.env
.env.*
tests/
*.pyc
```

Never include secrets or local environment files in your Docker image.

## 3. Docker Compose

Docker Compose allows us to manage multiple containers using a single YAML configuration file.

Our application requires two services:

1. FastAPI application.
2. PostgreSQL database.

### docker-compose.yml

```yaml
services:
  api:
    image: smitgohel/pizza-delivery-api:1.0
    container_name: pizza_api
    ports:
      - "8000:8000"
    environment:
      DATABASE_URL: postgresql+psycopg://${POSTGRES_USER}:${POSTGRES_PASSWORD}@db:5432/${POSTGRES_DB}
      JWT_SECRET_KEY: ${JWT_SECRET_KEY}
      JWT_ALGORITHM: ${JWT_ALGORITHM:-HS256}
      ACCESS_TOKEN_EXPIRE_MINUTES: ${ACCESS_TOKEN_EXPIRE_MINUTES:-30}
    depends_on:
      db:
        condition: service_healthy
    restart: unless-stopped

  db:
    image: postgres:16
    container_name: pizza_postgres
    environment:
      POSTGRES_USER: ${POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
      POSTGRES_DB: ${POSTGRES_DB}
    ports:
      - "5433:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U ${POSTGRES_USER} -d ${POSTGRES_DB}"]
      interval: 5s
      timeout: 5s
      retries: 5
    restart: unless-stopped

volumes:
  postgres_data:
```

### Understanding the configuration

| Configuration | Purpose                            |
| ------------- | ---------------------------------- |
| `services`    | Defines application services       |
| `api`         | FastAPI application                |
| `db`          | PostgreSQL database                |
| `image`       | Specifies which image to use       |
| `ports`       | Maps host and container ports      |
| `environment` | Supplies environment variables     |
| `depends_on`  | Defines service startup dependency |
| `volumes`     | Preserves database data            |
| `healthcheck` | Checks database readiness          |
| `restart`     | Defines container restart behavior |

## 4. Environment Variables

The `.env` file contains configuration and sensitive information.

Example `.env.example`:

```env
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your_password
POSTGRES_DB=pizza_delivery_db

JWT_SECRET_KEY=your_secret_key
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Create your own `.env` file using `.env.example`.

**Important:**

- Never upload your actual `.env` file to GitHub.
- Never expose your JWT secret or database password.
- Each developer should configure their own credentials.

## 5. Important Docker Commands

### Image Commands

| Command                    | Description                    |
| -------------------------- | ------------------------------ |
| `docker images`            | Lists downloaded images        |
| `docker pull IMAGE`        | Downloads an image             |
| `docker build -t NAME .`   | Builds an image                |
| `docker tag SOURCE TARGET` | Creates another image tag      |
| `docker push IMAGE`        | Uploads an image to Docker Hub |
| `docker rmi IMAGE`         | Removes an image               |

### Container Commands

| Command                   | Description                      |
| ------------------------- | -------------------------------- |
| `docker ps`               | Shows running containers         |
| `docker ps -a`            | Shows all containers             |
| `docker start NAME`       | Starts a stopped container       |
| `docker stop NAME`        | Stops a container                |
| `docker restart NAME`     | Restarts a container             |
| `docker logs NAME`        | Displays container logs          |
| `docker exec -it NAME sh` | Opens a shell inside a container |
| `docker rm NAME`          | Removes a container              |

### Docker Compose Commands

| Command                                        | Description                                      |
| ---------------------------------------------- | ------------------------------------------------ |
| `docker compose up -d`                         | Creates and starts services in background        |
| `docker compose up --build -d`                 | Builds images and starts services                |
| `docker compose down`                          | Stops and removes Compose containers and network |
| `docker compose pull`                          | Downloads configured service images              |
| `docker compose ps`                            | Lists Compose services and their status          |
| `docker compose logs -f`                       | Displays live logs                               |
| `docker compose restart`                       | Restarts services                                |
| `docker compose exec api sh`                   | Opens a shell inside API container               |
| `docker compose exec api alembic upgrade head` | Applies database migrations                      |

**Important:** `docker compose down` does not delete named volumes. Avoid `docker compose down -v` when you want to preserve local PostgreSQL data.

## 6. Docker Image vs Docker Compose File

These two things have different purposes.

| Docker Hub                                          | docker-compose.yml                     |
| --------------------------------------------------- | -------------------------------------- |
| Stores Docker images                                | Defines how to run services            |
| Contains packaged application code and dependencies | Defines API and database containers    |
| Used to download application images                 | Used to configure and start containers |
| Example: `smitgohel/pizza-delivery-api:1.0`         | Local project configuration            |

Changing `docker-compose.yml` does not update the Docker Hub image.

If application code, dependencies, or Dockerfile changes, rebuild and push a new image.

Example:

```powershell
docker build -t smitgohel/pizza-delivery-api:1.1 .

docker push smitgohel/pizza-delivery-api:1.1
```

Then update the image tag in `docker-compose.yml`.

## 7. How PostgreSQL Connects to FastAPI in Docker

Our project runs two separate containers:

```text
       Docker Compose Network
       
  +--------------------------+
  |                          |
  |    FastAPI Container     |
  |                          |
  |    pizza_api             |
  |    Port: 8000            |
  |          |               |
  |          |               |
  |    DATABASE_URL          |
  |          |               |
  |          v               |
  |    db:5432               |
  |          |               |
  |          v               |
  |    PostgreSQL Container  |
  |                          |
  |    pizza_postgres        |
  |    Port: 5432            |
  |                          |
  +--------------------------+
```

### Database URL

```env
DATABASE_URL=postgresql+psycopg://USER:PASSWORD@db:5432/DATABASE_NAME
```

**Why use `db` instead of `localhost`?**

Because FastAPI runs inside its own container.

Docker Compose provides internal DNS, allowing the API container to find PostgreSQL using the service name `db`.

### Port Mapping

```yaml
ports:
  - "5433:5432"
```

- `5433`: Port on the developer's computer.
- `5432`: Port inside the PostgreSQL container.

Therefore:

- FastAPI connects to PostgreSQL using `db:5432`.
- pgAdmin connects to PostgreSQL using `localhost:5433`.

## 8. How Another Developer Runs This Project

A developer can clone the GitHub repository and run the project without installing Python or PostgreSQL locally, provided Docker Desktop is installed.

### Step 1: Clone the repository

```powershell
git clone https://github.com/SmitgohelDarshan/Pizza-Delivery-FastAPI

cd "Pizza Delivery API"
```

### Step 2: Configure environment variables

Create `.env` using `.env.example`.

Set their own PostgreSQL credentials and JWT secret.

### Step 3: Download Docker images

```powershell
docker compose pull
```

This downloads the API image from Docker Hub and the PostgreSQL image.

### Step 4: Start the containers

```powershell
docker compose up -d
```

### Step 5: Apply database migrations

```powershell
docker compose exec api alembic upgrade head
```

This creates the database tables using Alembic migrations.

### Step 6: Verify containers

```powershell
docker compose ps
```

### Step 7: Open the API

- API: [http://localhost:8000](http://localhost:8000)
- Swagger UI: [http://localhost:8000/docs](http://localhost:8000/docs)

Each developer gets an independent local PostgreSQL database.

## 9. Connecting Local PostgreSQL to pgAdmin 4

To inspect the PostgreSQL database running inside Docker:

Open pgAdmin 4 → Register → Server.

Use the following connection details:

| Field                | Value                      |
| -------------------- | -------------------------- |
| Name                 | Local Pizza Database       |
| Host                 | localhost                  |
| Port                 | 5433                       |
| Maintenance Database | Value of POSTGRES_DB       |
| Username             | Value of POSTGRES_USER     |
| Password             | Value of POSTGRES_PASSWORD |

After connecting:

```text
Servers
  └── Local Pizza Database
       └── Databases
            └── pizza_delivery_db
                 └── Schemas
                      └── public
                           └── Tables
```

Important tables:

- users
- pizzas
- categories
- orders
- order_items
- alembic_version

Example SQL queries:

```sql
SELECT * FROM users;

SELECT * FROM pizzas;

SELECT * FROM categories;

SELECT * FROM orders;
```

## 10. Deploying FastAPI on Render

Our Pizza Delivery API is deployed on Render using:

- Render Web Service
- Docker runtime
- Render Managed PostgreSQL

### Deployment Architecture

```text
          Internet
              |
              v
       Render Web Service
              |
              v
       FastAPI Application
              |
              v
       Render PostgreSQL
              |
              v
        Production Data
```

### Deployment Steps

1. Push the project source code to GitHub.
2. Create a PostgreSQL database on Render.
3. Create a Render Web Service connected to the GitHub repository.
4. Select Docker as the runtime.
5. Configure environment variables.
6. Configure the health check path as `/`.
7. Deploy the application.
8. Apply Alembic migrations to the production database.
9. Test the live API through Swagger.

### Render Environment Variables

Configure these in the Render Web Service:

| Variable                      | Value                                                          |
| ----------------------------- | -------------------------------------------------------------- |
| `DATABASE_URL`                | Render PostgreSQL connection URL using `postgresql+psycopg://` |
| `JWT_SECRET_KEY`              | Secure generated secret                                        |
| `JWT_ALGORITHM`               | HS256                                                          |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | 30                                                             |

Use Render's Internal Database URL for the Web Service when both services are in the same Render region.

The database URL must use the SQLAlchemy-compatible driver scheme:

```text
postgresql+psycopg://
```

Never commit production credentials to GitHub.

## 11. Connecting Render PostgreSQL to pgAdmin 4

Render stores our production database on its managed PostgreSQL service.

To inspect production records, connect pgAdmin directly to Render PostgreSQL.

### Step 1: Get the connection details

1. Open Render Dashboard.
2. Select your PostgreSQL database.
3. Open the Connections section.
4. Copy the External Database URL.

### Step 2: Register a server in pgAdmin

Right-click Servers → Register → Server.

**General tab:**

```text
Name: Render Production Database
```

**Connection tab:**

| Field                | Value                         |
| -------------------- | ----------------------------- |
| Host                 | External hostname from Render |
| Port                 | Port from Render              |
| Maintenance Database | Database name from Render     |
| Username             | Database username from Render |
| Password             | Database password from Render |

**SSL tab:**

Set SSL mode to `Require` when required by the Render connection settings.

Click Save.

### Step 3: View production data

Navigate to:

```text
Servers
  └── Render Production Database
       └── Databases
            └── pizza_delivery_db
                 └── Schemas
                      └── public
                           └── Tables
```

Right-click a table → View/Edit Data → All Rows.

Example:

```sql
SELECT * FROM users;

SELECT * FROM pizzas;

SELECT * FROM orders;
```

**Security:** Keep the External Database URL private. It contains database credentials. Use it only from a trusted machine and never commit it to GitHub.

## 12. Local Database vs Production Database

Our project has three independent database environments.

| Environment              | Database Location    | Purpose                       |
| ------------------------ | -------------------- | ----------------------------- |
| Local Docker             | Developer's computer | Local development and testing |
| Other Developer's Docker | Their computer       | Independent development       |
| Render PostgreSQL        | Render cloud servers | Live production data          |

### Important Difference

When a customer registers using the local API, their data is stored in the local Docker PostgreSQL database.

When a customer registers using the deployed Render API, their data is stored in Render PostgreSQL.

The databases do not automatically synchronize.

## 13. Important Things to Remember

1. Dockerfile defines how to build an image.
2. Docker image packages application code and dependencies.
3. Docker container runs an image.
4. Docker Hub stores and shares images.
5. Docker Compose manages multiple containers.
6. `.env` stores configuration and secrets.
7. Docker volumes preserve PostgreSQL data.
8. Use `db:5432` for communication between Docker containers.
9. Use `localhost:5433` to connect pgAdmin to local Docker PostgreSQL.
10. Use Render's External Database URL to connect pgAdmin to production PostgreSQL.
11. Use Alembic migrations to create and update database tables.
12. Local and production databases are independent.