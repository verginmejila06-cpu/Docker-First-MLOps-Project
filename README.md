# Docker First Project – MLOps

## Project Overview
This project demonstrates how to containerize and run a Python application using Docker. It is part of the Module 6 – MLOps learning journey.

## Objectives
- Understand Docker and containerization.
- Create a Python application.
- Write a Dockerfile.
- Build a custom Docker image.
- Run a Python application inside a Docker container.
- Verify Docker images and containers.

## Technologies Used
- Python 3.13
- Docker
- Docker Desktop
- Visual Studio Code
- Windows PowerShell

## Project Structure

```text
Docker_First_Project/
│
├── app.py
├── Dockerfile
└── README.md
```

## Application
The `app.py` file contains a simple Python program that displays messages when executed inside a Docker container.

## Dockerfile
The Dockerfile defines the environment required to run the application.

```dockerfile
FROM python:3.13-slim
WORKDIR /app
COPY app.py .
CMD ["python", "app.py"]
```

## Build Docker Image

```powershell
docker build -t my-first-mlops-app .
```

## Run Docker Container

```powershell
docker run my-first-mlops-app
```

## Expected Output

```text
Hello from my first Docker container!
This is my Module 6 MLOps experiment.
Docker is running my Python application.
```

## Verification Commands

```powershell
docker images
docker ps -a
```

## Result
Successfully created a custom Docker image and executed a Python application inside a Docker container.

## Author
MLOps – Module 6 Project