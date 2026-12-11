# End-to-End Kubernetes DevOps Deployment

## Overview

This project demonstrates the containerization, deployment, and management of a Python Flask application using Docker, Kubernetes, Helm, and GitHub Actions.

I developed this project to gain hands-on experience with container orchestration, automated testing, application scaling, release management, and CI/CD pipelines.

## Technologies Used

- Python Flask
- Docker and Docker Hub
- Kubernetes
- Minikube
- Helm
- GitHub Actions
- kind (Kubernetes testing cluster)
- Pytest
- Git and GitHub

## Architecture

```mermaid
flowchart TD
    A[Developer] --> B[GitHub Repository]
    B --> C[GitHub Actions]
    C --> D[Pytest]
    D --> E[Docker Image Build]
    E --> F[kind Cluster - Helm Deployment Test]
    F -. Optional publishing .-> G[Docker Hub]
    G --> H[Minikube - Helm Deployment]
    I[User] --> J[Kubernetes Service]
    J --> K[Flask Application Pods]
    H --> K
    L[Horizontal Pod Autoscaler] --> K
```

## Project Structure

```text
end-to-end-kubernetes-devops/
├── .github/
│   └── workflows/
│       └── ci.yml
├── k8s/
│   ├── namespace.yml
│   ├── configmap.yml
│   ├── deployment.yml
│   ├── service.yml
│   └── hpa.yml
├── helm/
│   └── devops-app/
│       ├── Chart.yaml
│       ├── values.yaml
│       ├── .helmignore
│       └── templates/
│           ├── configmap.yml
│           ├── deployment.yml
│           ├── service.yml
│           └── hpa.yml
├── app.py
├── test_app.py
├── Dockerfile
├── requirements.txt
└── README.md
```

## Features

- Flask application containerized using Docker and served through Gunicorn.
- Kubernetes Deployment and Service configuration.
- Application configuration using ConfigMaps and Kubernetes Secrets.
- Liveness and readiness probes for application health checks.
- CPU and memory resource requests and limits.
- Horizontal Pod Autoscaler configuration for CPU-based scaling.
- Support for rolling updates, rollbacks, and automatic Pod replacement.
- Reusable Helm chart with centralized configuration through `values.yaml`.
- Automated application testing using Pytest.
- Automated Kubernetes deployment verification using GitHub Actions and kind.
- Optional Docker image publishing to Docker Hub through GitHub Actions.

## Application Endpoints

| Endpoint | Description |
| --- | --- |
| `/` | Displays the application message and Pod hostname. |
| `/health` | Returns the application health status. |
| `/work` | Generates CPU workload for autoscaling experiments. |

## Getting Started

### Prerequisites

- Docker
- Minikube
- kubectl
- Helm
- Git
- Access to the application's Docker image

### Deployment Using Helm

Start the local Kubernetes cluster:

```bash
minikube start --driver=docker
minikube addons enable metrics-server
```

Set `image.repository` and `image.tag` in `helm/devops-app/values.yaml` to an existing Docker image. The default application configuration uses container port 5000 and Service port 80.

Create the namespace and the application Secret if they do not already exist:

```bash
kubectl create namespace devops
kubectl create secret generic app-secret \
  --from-literal=APP_TOKEN="$(openssl rand -hex 24)" -n devops
```

Deploy the application using Helm:

```bash
helm upgrade --install devops-app helm/devops-app -n devops
```

If the same resources were previously deployed manually from `k8s/`, remove those resources before switching to Helm to avoid ownership conflicts. Retain the namespace and application Secret.

Access the application using port forwarding:

```bash
kubectl port-forward service/devops-service 8080:80 -n devops
```

Open http://localhost:8080 in your browser.

## CI/CD Pipeline

The GitHub Actions workflow is organized into three stages:

| Stage | Purpose |
| --- | --- |
| `test` | Installs Python dependencies and runs automated tests using Pytest. |
| `kubernetes-test` | Builds the Docker image, creates a temporary kind cluster, validates the Helm chart, deploys the application, and checks its health endpoint. |
| `publish` | Optionally publishes the Docker image to Docker Hub after the testing stages pass. |

The automated application and Kubernetes deployment tests have passed. Registry publishing requires valid Docker Hub repository secrets (`DOCKERHUB_USERNAME` and `DOCKERHUB_TOKEN`) if the publish stage is enabled.

The workflow verifies deployment in a temporary Kubernetes cluster; it does not automatically update the local Minikube cluster.

## Security

Docker Hub tokens, Kubernetes Secret values, and kubeconfig credentials should not be committed to the repository. Store CI credentials in GitHub Actions secrets and create application Secrets separately from tracked configuration files.