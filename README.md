
# Auto Dealer CI/CD & Cloud Deployment

A containerized vehicle service management API built with Flask and PostgreSQL.

## Project Overview

This project demonstrates a DevOps workflow for a vehicle service management application. It includes Docker containerization, automated testing, CI/CD automation, infrastructure as code, and cloud deployment.

## Technology Stack

- Python 3.12
- Flask
- PostgreSQL
- Docker
- Docker Compose
- GitHub Actions
- Terraform
- Prometheus and Grafana

## Current Features

- API health check
- Vehicle registration
- Vehicle listing
- Service booking creation
- Service booking listing
- PostgreSQL database integration

## Project Structure

```text
Auto-Dealer-CICD/
├── app/
│   ├── src/
│   │   └── app.py
│   ├── tests/
│   │   └── test_app.py
│   ├── requirements.txt
│   ├── requirements-dev.txt
│   ├── Dockerfile
│   └── .dockerignore
├── .github/
│   └── workflows/
├── docker/
├── terraform/
├── monitoring/
├── docs/
├── docker-compose.yml
└── README.md
```

## Run Locally with Docker

Make sure Docker Desktop is running.

```bash
docker compose up --build
```

The API will be available at:

- http://localhost:5000/
- http://localhost:5000/health

## Stop the Application

```bash
docker compose down
```

## Run Automated Tests

```bash
cd app
pip install -r requirements-dev.txt
pytest -v
```

## Project Status

Application foundation and initial Docker configuration are being developed. CI/CD, cloud infrastructure, monitoring, and deployment automation are planned next.
