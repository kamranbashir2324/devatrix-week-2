# Devatrix Week 2 – Containerize an Application

## Project Overview

This project focuses on containerizing a Python Flask application using Docker and Docker Compose. The application integrates Redis to maintain a persistent visit counter and provides API endpoints for application health monitoring and visit tracking.

Docker Compose is used to manage the Flask API and Redis services, allowing them to communicate through a private Docker network. A named volume ensures that visit data remains available after Redis restarts.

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
│
├── src/
│   └── app.py
│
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
│
├── Dockerfile
├── compose.yaml
├── requirements.txt
├── .dockerignore
├── .env.example
├── .gitignore
└── README.md
```

## API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | Returns a welcome message and visit count |
| `/health` | GET | Checks API and Redis connectivity |
| `/visits` | GET | Returns the current visit count |

## Application Configuration

The application uses environment variables to configure its settings.

| Variable | Description | Default |
|---|---|---|
| `APP_PORT` | Flask application port | `5000` |
| `REDIS_HOST` | Redis service hostname | `redis` |
| `REDIS_PORT` | Redis service port | `6379` |

The `.env.example` file provides sample configuration values. Actual environment files are excluded through `.gitignore` and `.dockerignore`.

## Docker Configuration

### Flask API Service

- Built using a custom Dockerfile.
- Uses Python 3.12 slim image.
- Installs pinned application dependencies.
- Runs under a non-root user.
- Includes an application health check.

### Redis Service

- Uses Redis 7.4 Alpine image.
- Stores visit counts using Redis.
- Uses a named volume for data persistence.
- Includes a Redis health check.
- Is not exposed through a public host port.

### Networking and Storage

Both services communicate through a private Docker bridge network named `app-network`.

Redis data is stored in the `redis-data` named volume, allowing data to survive Redis container restarts.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/kamranbashir2324/devatrix-week-2.git
cd devatrix-week-2
```

### 2. Build and Start Services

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

The application and its supporting services were tested under normal and failure conditions.

| Test | Result |
|---|---|
| Flask API startup | Successful |
| Redis connectivity | Successful |
| Home endpoint | Successful |
| Health endpoint | Healthy |
| Visit counter | Working |
| Redis outage handling | HTTP 503 returned |
| Redis service recovery | Successful |
| Data persistence after Redis restart | Verified |
| Docker container health checks | Healthy |

## Docker Management Commands

**View running services**

```bash
sudo docker compose ps
```

**View application and Redis logs**

```bash
sudo docker compose logs
```

**View API logs**

```bash
sudo docker compose logs api
```

**View Redis logs**

```bash
sudo docker compose logs redis
```

**Restart services**

```bash
sudo docker compose restart
```

**Stop and remove containers**

```bash
sudo docker compose down
```

**Start services again**

```bash
sudo docker compose up -d
```

## Project Screenshots

The following screenshots show the application endpoints, Docker container status, Redis testing, data persistence, and service logs.

### 1. Home Endpoint

![Home Endpoint](screenshots/01-Home-Endpoint.png)

### 2. Health Endpoint

![Health Endpoint](screenshots/02-Health-Endpoint.png)

### 3. Visits Endpoint

![Visits Endpoint](screenshots/03-Visits-Endpoint.png)

### 4. Docker Containers

![Docker Containers](screenshots/04-Docker-Containers-Healthy.png)

### 5. Redis Outage Test

![Redis Outage Test](screenshots/05-Redis-Outage-Test.png)

### 6. Redis Recovery

![Redis Recovery](screenshots/06-Redis-Recovery-Test.png)

### 7. Redis Data Persistence

![Redis Data Persistence](screenshots/07-Redis-Data-Persistence.png)

### 8. API Logs

![API Logs](screenshots/08-API-Logs.png)

### 9. Redis Logs

![Redis Logs](screenshots/09-Redis-Logs.png)

### 10. Final Container Status

![Final Container Status](screenshots/10-Final-Container-Status.png)

## Key Learning Outcomes

- Building and running Docker images.
- Containerizing a Python Flask application.
- Managing multiple services with Docker Compose.
- Integrating Flask with Redis.
- Configuring applications through environment variables.
- Working with Docker networks and named volumes.
- Implementing container health checks.
- Running application containers with non-root privileges.
- Testing service failures and recovery.
- Verifying persistent data after container restarts.

## Author

**Kamran Bashir**

GitHub: [kamranbashir2324](https://github.com/kamranbashir2324)

Project Repository: [Devatrix Week 2](https://github.com/kamranbashir2324/devatrix-week-2)