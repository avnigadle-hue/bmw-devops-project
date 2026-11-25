# Automated Application Deployment and System Monitoring

## Project Overview

An end-to-end DevOps project demonstrating application development, automated testing, containerization, CI/CD, container orchestration, cloud deployment and system monitoring.

## Technologies Used

- Python, Flask, Psutil and Boto3
- Linux and Bash
- Git and GitHub
- Pytest
- Jenkins
- Docker and Docker Compose
- Kubernetes
- AWS EC2, S3, IAM and CloudWatch
- Cron and SNS

## Features

- REST API for application health and system metrics.
- Automated CPU, memory and disk monitoring.
- Threshold-based warning logs.
- Automated application testing using Pytest.
- Jenkins CI/CD pipeline for testing, building and deployment.
- Docker-based containerization.
- Persistent monitoring logs using Docker volumes.
- Kubernetes deployment, scaling and self-healing.
- Cloud deployment on AWS EC2.
- Secure S3 backup uploads using IAM roles.
- Cron-based backup scheduling and CloudWatch alert configuration.

## Application Endpoints

| Endpoint | Description |
|---|---|
| / | Application homepage |
| /health | Application health status |
| /metrics | System resource metrics |
| /version | Application version |

## Run Locally

```bash
docker compose up -d --build
```

Access the application at http://localhost:5000.

## Run Tests

```bash
python -m pytest -v
```

## Kubernetes Deployment

```bash
kubectl apply -f deployment.yaml
kubectl get pods
```

## Security

- IAM role-based AWS authentication.
- Private S3 backup storage.
- SSH-based EC2 access.
- No permanent AWS credentials in application code.
- Localhost-only Docker port binding.

## Project Status

Local container deployment, Kubernetes scaling and self-healing, EC2 deployment and S3 backup upload have been demonstrated successfully.

Final end-to-end CI/CD integration and scheduled notification delivery require verification.

## Learning Outcomes

Practical understanding of DevOps workflows, infrastructure management, cloud computing, automation, monitoring, troubleshooting and container orchestration.

This is an independent educational project.
