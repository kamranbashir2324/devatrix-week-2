# Devatrix Week 2 – Containerize an Application

## Project Overview

This project demonstrates containerization of a Python Flask API using Docker and Docker Compose.

The application uses Redis to store and manage visit counts. It also provides health monitoring and handles Redis connection failures.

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
| `/` | Displays welcome message and visit count |
| `/health` | Checks API and Redis health |
| `/visits` | Returns total visit count |

## Setup and Installation

### 1. Clone the Repository

```bash
git clone https://github.com/kamranbashir2324/devatrix-week-2.git
cd devatrix-week-2
```

### 2. Build and Start Containers

```bash
sudo docker compose up -d --build
```

### 3. Check Container Status

```bash
sudo docker compose ps
```

### 4. Test API Endpoints

```bash
curl http://localhost:5000/
curl http://localhost:5000/health
curl http://localhost:5000/visits
```

## Testing and Validation

The following tests were performed:

- Successfully built the Flask API Docker image.
- Started Flask API and Redis using Docker Compose.
- Verified API health and Redis connectivity.
- Tested the visit counter.
- Stopped Redis to test API failure handling.
- Verified HTTP 503 responses when Redis was unavailable.
- Restarted Redis and confirmed service recovery.
- Restarted Redis and verified that visit data persisted.

## Docker Management

View container logs:

```bash
sudo docker compose logs
```

Stop containers:

```bash
sudo docker compose down
```

Start containers again:

```bash
sudo docker compose up -d
```

## Key Learning Outcomes

- Containerizing a Python Flask application.
- Managing multiple services using Docker Compose.
- Connecting Flask with Redis.
- Using Docker networks and named volumes.
- Implementing container health checks.
- Running containers with a non-root user.
- Handling service failures and recovery.

## Author

Kamran Bashir

GitHub: https://github.com/kamranbashir2324
