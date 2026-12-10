# Devatrix Week 2 – Containerize an Application

## Project Overview

This project demonstrates the containerization of a Python Flask API using Docker and Docker Compose.

The application integrates Redis to store and manage visit counts. It also provides health monitoring, environment-based configuration, and error handling when Redis becomes unavailable.

The project demonstrates how multiple services can communicate through a private Docker network while maintaining persistent data using Docker volumes.

## Technologies Used

- Python 3.12
- Flask
- Redis
- Docker
- Docker Compose
- Linux
- Git and GitHub

## Project Structure

```text
devatrix-week-2/
├── src/
│   └── app.py
├── screenshots/
│   ├── 01-Home-Endpoint.png
│   ├── 02-Health-Endpoint.png
│   ├── 03-Visits-Endpoint.png
│   ├── 04-Docker-Containers-Healthy.png
│   ├── 05-Redis-Outage-Test.png
│   ├── 06-Redis-Recovery-Test.png
│   ├── 07-Redis-Data-Persistence.png
│   ├── 08-API-Logs.png
│   ├── 09-Redis-Logs.png
│   └── 10-Final-Container-Status.png
├── Dockerfile
├── compose.yaml
├── requirements.txt
├── .dockerignore
├── .env.example
├── .gitignore
└── README.md
```

## API Endpoints

| Endpoint | Description |
|---|---|
| `/` | Displays a welcome message and visit count |
| `/health` | Checks API and Redis health |
| `/visits` | Returns the total visit count |

## Application Configuration

The application uses environment variables for configuration:

- `APP_PORT` – Flask application port.
- `REDIS_HOST` – Redis service hostname.
- `REDIS_PORT` – Redis service port.

The `.env.example` file provides example configuration values. Actual environment files and secrets are excluded from Git.

## Docker Implementation

The project uses Docker Compose to manage two services:

**API Service**
- Runs the Python Flask application.
- Uses a custom Docker
