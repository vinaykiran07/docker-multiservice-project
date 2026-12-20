# Containerized Multi-Service Application Using Docker

## Project Overview

This project deploys a multi-service web application using Docker
and Docker Compose on an AWS EC2 Ubuntu instance.

The application consists of three independent services:

- Python Flask: Backend application
- MySQL 8.4: Database
- Nginx: Reverse proxy

Docker Compose manages the containers, networking, persistent
storage, environment variables, health checks, and service dependencies.

## Architecture

Client
  |
  v
Nginx (Port 80)
  |
  v
Python Flask (Port 5000)
  |
  v
MySQL (Port 3306)

All services communicate through a custom Docker bridge network.

MySQL data is stored in a persistent Docker volume.

## Technologies Used

- AWS EC2
- Ubuntu Linux
- Docker
- Docker Compose
- Python
- Flask
- MySQL 8.4
- Nginx
- Git and GitHub

## Project Structure

docker-multiservice-project/
├── app/
│   ├── Dockerfile
│   ├── app.py
│   └── requirements.txt
├── database/
│   ├── Dockerfile
│   └── init.sql
├── nginx/
│   ├── Dockerfile
│   └── nginx.conf
├── .env
├── .gitignore
├── docker-compose.yml
└── README.md

## Application Endpoints

| Endpoint | Description |
|---|---|
| / | Application information |
| /health | Application health check |
| /db-test | MySQL connectivity test |
| /visitors | Insert and retrieve visitor records |

## Deployment Instructions

### 1. Clone the repository

git clone https://github.com/vinaykiran07/docker-multiservice-project.git

cd docker-multiservice-project

### 2. Configure environment variables

Create a .env file in the project root.

Configure these variables with your own strong passwords:

MYSQL_ROOT_PASSWORD=your_root_password
MYSQL_DATABASE=multiservice_db
MYSQL_USER=appuser
MYSQL_PASSWORD=your_app_password
DB_HOST=mysql
DB_PORT=3306
DB_NAME=multiservice_db
DB_USER=appuser
DB_PASSWORD=your_app_password

### 3. Build Docker images

docker compose build

### 4. Start all services

docker compose up -d

### 5. Check container status

docker compose ps

### 6. View application logs

docker compose logs

### 7. Test the application

curl http://localhost/
curl http://localhost/health
curl http://localhost/db-test
curl http://localhost/visitors

## Docker Features Implemented

- Separate Dockerfiles for all three services.
- Docker Compose multi-container orchestration.
- Custom bridge network for service communication.
- Named volume for MySQL data persistence.
- Environment-based application configuration.
- Container health checks.
- Service startup dependencies.
- Automatic container restart policies.
- Nginx reverse proxy configuration.

## Data Persistence

MySQL data is stored using a Docker named volume.

The database records remain available after containers are
removed and recreated using:

docker compose down
docker compose up -d

Do not use docker compose down -v when you want to preserve data.

## Author

Vinay Kiran

GitHub:
https://github.com/vinaykiran07
