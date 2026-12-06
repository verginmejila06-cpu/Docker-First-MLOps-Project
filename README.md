# Docker First MLOps Project

## Project Overview
This project demonstrates how to build and deploy a Python Flask web application inside a Docker container.

It is developed as part of Module 6 – MLOps.

## Technologies Used
- Python 3.13
- Flask
- Docker
- Docker Desktop
- REST API
- Docker Health Check

## Project Features
- Flask web application
- Docker containerization
- Browser-based application access
- Health monitoring API
- Automatic Docker health checks

## Application Endpoints

### Home Page
URL: `http://localhost:5000/`

Displays the MLOps project welcome page.

### Health Check API
URL: `http://localhost:5000/health`

Returns JSON:

```json
{
  "status": "healthy",
  "application": "MLOps Flask App"
}
```

## Docker Instructions

### Build Docker Image
```bash
docker build -t my-first-mlops-app:v4 .
```

### Run Docker Container
```bash
docker run -d -p 5000:5000 --name mlops-flask-app my-first-mlops-app:v4
```

### Check Running Containers
```bash
docker ps
```

### Check Container Logs
```bash
docker logs mlops-flask-app
```

### Stop Container
```bash
docker stop mlops-flask-app
```

### Remove Container
```bash
docker rm mlops-flask-app
```

## Docker Health Monitoring

The Dockerfile includes a HEALTHCHECK instruction.

Docker automatically checks the Flask `/health` endpoint every 30 seconds.

A healthy container displays:

`Up (healthy)`

## Project Outcome

Successfully developed and deployed a Dockerized Flask application with a working health-check API and Docker health monitoring.

## Author
Vergin Mejila

## Module
FutureAI Internship – Module 6: MLOps