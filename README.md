# 🔢 NumberLab API

### A containerized mathematical REST API with automated CI/CD, Kubernetes orchestration, and real-time monitoring.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.15-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/FastAPI-REST%20API-009688?logo=fastapi&logoColor=white" />
  <img src="https://img.shields.io/badge/Docker-Containerization-2496ED?logo=docker&logoColor=white" />
  <img src="https://img.shields.io/badge/Kubernetes-Orchestration-326CE5?logo=kubernetes&logoColor=white" />
  <img src="https://img.shields.io/badge/Jenkins-CI%2FCD-D24939?logo=jenkins&logoColor=white" />
  <img src="https://img.shields.io/badge/Prometheus-Monitoring-E6522C?logo=prometheus&logoColor=white" />
  <img src="https://img.shields.io/badge/Grafana-Observability-F46800?logo=grafana&logoColor=white" />
  <img src="https://img.shields.io/badge/k6-Load%20Testing-7D64FF?logo=k6&logoColor=white" />
</p>

---

## 📌 Overview

**NumberLab** is a mathematical REST API built to demonstrate an end-to-end DevOps workflow.

The application exposes mathematical operations through REST endpoints and runs inside a Docker container deployed to a local Kubernetes cluster using Minikube.

A Jenkins Declarative Pipeline automates dependency installation, application testing, Docker image creation, image loading into Minikube, and Kubernetes deployment.

Prometheus collects application metrics, while Grafana provides dashboards for monitoring API traffic, response latency, CPU usage, and memory consumption. k6 is used to evaluate application behaviour under staged load.

The project brings together application development, containerization, orchestration, CI/CD, monitoring, and performance testing in one environment.

## 🏗️ Architecture

```text
                   ┌──────────────────┐
                   │     Developer    │
                   │   Code Changes   │
                   └────────┬─────────┘
                            │
                            ▼
                   ┌──────────────────┐
                   │      GitHub      │
                   │   Source Code    │
                   └────────┬─────────┘
                            │
                            ▼
                   ┌──────────────────┐
                   │     Jenkins      │
                   │   CI/CD Pipeline │
                   └────────┬─────────┘
                            │
                ┌───────────┴───────────┐
                │                       │
                ▼                       ▼
         ┌─────────────┐        ┌────────────────┐
         │   Pytest    │        │ Docker Build   │
         │  Test Suite │        │ Versioned Image│
         └─────────────┘        └───────┬────────┘
                                       │
                                       ▼
                              ┌─────────────────┐
                              │ Minikube Image  │
                              │      Load       │
                              └────────┬────────┘
                                       │
                                       ▼
                         ┌────────────────────────┐
                         │   Kubernetes Cluster   │
                         │                        │
                         │   NumberLab Deployment │
                         │   NumberLab Service    │
                         │                        │
                         │   ┌────────────────┐   │
                         │   │  FastAPI Pod   │   │
                         │   └───────┬────────┘   │
                         │           │            │
                         │      /metrics          │
                         │           │            │
                         │   ┌───────▼────────┐   │
                         │   │   Prometheus   │   │
                         │   └───────┬────────┘   │
                         │           │            │
                         │   ┌───────▼────────┐   │
                         │   │    Grafana     │   │
                         │   └────────────────┘   │
                         └────────────────────────┘
```

## ⚙️ Technology Stack

| Layer            | Technology    | Purpose                                    |
| ---------------- | ------------- | ------------------------------------------ |
| Application      | Python 3.15   | Application runtime                        |
| API Framework    | FastAPI       | REST API development                       |
| API Server       | Uvicorn       | ASGI application server                    |
| Testing          | Pytest, HTTPX | Automated API testing                      |
| Containerization | Docker        | Application image creation                 |
| Orchestration    | Kubernetes    | Container deployment and management        |
| Local Cluster    | Minikube      | Local Kubernetes environment               |
| CI/CD            | Jenkins       | Automated build, test, and deployment      |
| Monitoring       | Prometheus    | Metrics collection and time-series storage |
| Visualization    | Grafana       | Monitoring dashboards                      |
| Load Testing     | k6            | Staged load and performance testing        |
| Version Control  | Git, GitHub   | Source code management                     |

## 🧮 Application Features

NumberLab exposes the following mathematical operations:

| Endpoint                       | Description                             |
| ------------------------------ | --------------------------------------- |
| `GET /`                        | API information and available resources |
| `GET /health`                  | Application health check                |
| `GET /api/v1/primes`           | Generate prime numbers within a range   |
| `GET /api/v1/prime/{number}`   | Check whether a number is prime         |
| `GET /api/v1/factors/{number}` | Calculate positive factors              |
| `GET /api/v1/gcd?a=&b=`        | Calculate greatest common divisor       |
| `GET /api/v1/lcm?a=&b=`        | Calculate least common multiple         |
| `GET /api/v1/fibonacci?count=` | Generate a Fibonacci sequence           |
| `GET /api/v1/collatz/{number}` | Generate a Collatz sequence             |
| `GET /metrics`                 | Expose Prometheus metrics               |

Interactive API documentation is available through FastAPI Swagger UI at `/docs`.

### Example Requests

```bash
# Generate prime numbers
curl "http://localhost:8000/api/v1/primes?start=1&end=100"

# Check whether a number is prime
curl http://localhost:8000/api/v1/prime/97

# Calculate factors
curl http://localhost:8000/api/v1/factors/120

# Calculate GCD
curl "http://localhost:8000/api/v1/gcd?a=48&b=18"

# Generate Fibonacci sequence
curl "http://localhost:8000/api/v1/fibonacci?count=10"

# Check application health
curl http://localhost:8000/health
```

## 🔄 CI/CD Pipeline

The CI/CD workflow is implemented using a Jenkins Declarative Pipeline defined in the root-level `Jenkinsfile`.

### Pipeline Stages

| Stage                       | Operation                                                             |
| --------------------------- | --------------------------------------------------------------------- |
| 1. Checkout                 | Retrieves source code from GitHub                                     |
| 2. Install Dependencies     | Creates a Python virtual environment and installs requirements        |
| 3. Run Tests                | Executes automated tests using Pytest                                 |
| 4. Build Docker Image       | Builds a versioned Docker image using the Jenkins build number        |
| 5. Load Image into Minikube | Makes the newly built image available to the local Kubernetes cluster |
| 6. Deploy to Kubernetes     | Updates the Deployment image and waits for rollout completion         |

### Deployment Workflow

```text
GitHub Repository
       │
       ▼
Jenkins Pipeline
       │
       ▼
Install Dependencies
       │
       ▼
Run Pytest
       │
       ▼
Build Docker Image
       │
       ▼
numberlab-api:<BUILD_NUMBER>
       │
       ▼
minikube image load
       │
       ▼
kubectl set image
       │
       ▼
kubectl rollout status
       │
       ▼
Updated Application Pod
```

Each pipeline build uses a unique Docker image tag based on the Jenkins build number.

Kubernetes updates the application Deployment with the new image and waits for the rollout to complete.

## ☸️ Kubernetes Infrastructure

The application and monitoring components are deployed as Kubernetes workloads inside Minikube.

### Application Deployment

- **Workload:** Kubernetes Deployment
- **Replicas:** 1
- **Service Type:** ClusterIP
- **Container Port:** `8000`
- **Readiness Probe:** HTTP check on `/health`
- **Liveness Probe:** HTTP check on `/health`
- **CPU Request:** `100m`
- **CPU Limit:** `500m`
- **Memory Request:** `128Mi`
- **Memory Limit:** `512Mi`

### Monitoring Workloads

| Component     | Kubernetes Resource            | Port |
| ------------- | ------------------------------ | ---: |
| NumberLab API | Deployment + ClusterIP Service | 8000 |
| Prometheus    | Deployment + ClusterIP Service | 9090 |
| Grafana       | Deployment + ClusterIP Service | 3000 |

All services communicate internally using Kubernetes service DNS.

Prometheus scrapes the application using:

```text
numberlab-api.default.svc.cluster.local:8000/metrics
```

The monitoring stack is deployed using Kubernetes YAML manifests.

## 📊 Monitoring & Observability

NumberLab exposes application metrics using `prometheus-client`.

Prometheus scrapes the `/metrics` endpoint every 15 seconds.

### Custom Application Metrics

| Metric                                    | Type      | Description           |
| ----------------------------------------- | --------- | --------------------- |
| `numberlab_http_requests_total`           | Counter   | Total HTTP requests   |
| `numberlab_http_request_duration_seconds` | Histogram | HTTP request duration |

The metrics include relevant labels such as HTTP method and endpoint. The request counter also tracks response status.

Default Python process metrics are exposed as well, including CPU time and resident memory.

### Grafana Dashboard

The **NumberLab API Monitoring** dashboard visualizes:

- Total HTTP requests
- HTTP requests per second
- Average API response time
- API memory usage
- API CPU usage

### PromQL Examples

```promql
# Total HTTP requests
sum(numberlab_http_requests_total)

# Request rate
sum(rate(numberlab_http_requests_total[1m]))

# Average response latency in milliseconds
(
  sum(rate(numberlab_http_request_duration_seconds_sum[5m]))
  /
  sum(rate(numberlab_http_request_duration_seconds_count[5m]))
) * 1000

# Memory usage in MiB
process_resident_memory_bytes / 1024 / 1024

# CPU usage as percentage of one core
rate(process_cpu_seconds_total[1m]) * 100
```

## 🚀 Load Testing with k6

k6 is used to evaluate API performance under staged virtual-user load.

### Test Scenario

| Stage          |   Duration | Target Virtual Users |
| -------------- | ---------: | -------------------: |
| Ramp-up        | 30 seconds |                   10 |
| Increase load  | 30 seconds |                   25 |
| Sustained load |   1 minute |                   25 |
| Ramp-down      | 30 seconds |                    0 |

### Performance Thresholds

```javascript
thresholds: {
  http_req_failed: ["rate<0.01"],
  http_req_duration: ["p(95)<500"]
}
```

The test validates:

- HTTP request success.
- Request failure rate below 1%.
- 95th percentile response duration below 500 ms.

### Recorded Test Results

One local staged test run produced:

| Metric                |              Result |
| --------------------- | ------------------: |
| Total requests        |               2,544 |
| Peak virtual users    |                  25 |
| Average response time |             6.06 ms |
| 95th percentile       |             11.1 ms |
| Failed requests       |                  0% |
| Request rate          | ~16.85 requests/sec |

These results represent one local test run.

## 🖼️ Screenshots

### 1. Jenkins CI/CD Pipeline

![Jenkins Pipeline Success](docs/screenshots/jenkins-pipeline-success.png)

_Successful Jenkins pipeline showing automated testing, Docker image creation, Minikube image loading, and Kubernetes deployment._

### 2. Grafana Monitoring Dashboard

![Grafana Monitoring Dashboard](docs/screenshots/grafana-monitoring-dashboard.png)

_Application observability dashboard showing request traffic, response latency, CPU, and memory metrics._

### 3. Prometheus Targets

![Prometheus Targets](docs/screenshots/prometheus-targets-up.png)

_Prometheus successfully scraping the NumberLab API metrics endpoint._

## 📁 Project Structure

```text
numberlab-api/
│
├── app/
│   ├── __init__.py
│   ├── algorithms.py
│   ├── main.py
│   └── metrics.py
│
├── tests/
│   ├── __init__.py
│   └── test_api.py
│
├── k8s/
│   ├── deployment.yaml
│   ├── service.yaml
│   │
│   ├── prometheus/
│   │   ├── configmap.yaml
│   │   ├── deployment.yaml
│   │   └── service.yaml
│   │
│   └── grafana/
│       ├── deployment.yaml
│       └── service.yaml
│
├── load-tests/
│   └── staged-test.js
│
├── docs/
│   └── screenshots/
│       ├── jenkins-pipeline-success.png
│       ├── grafana-monitoring-dashboard.png
│       └── prometheus-targets-up.png
│
├── .dockerignore
├── .gitignore
├── Dockerfile
├── Jenkinsfile
├── requirements.txt
└── README.md
```

## 🛠️ Local Setup & Execution

### Prerequisites

- Python 3.15+
- Git
- Docker Engine
- kubectl
- Minikube
- Jenkins
- k6 (for load testing)

### 1. Clone the Repository

```bash
git clone https://github.com/sourabh-31/numberlab-api.git

cd numberlab-api
```

### 2. Run the Application Locally

```bash
python3 -m venv .venv

source .venv/bin/activate

pip install -r requirements.txt

uvicorn app.main:app --reload
```

Access the API:

- http://localhost:8000
- http://localhost:8000/docs
- http://localhost:8000/health

### 3. Run Automated Tests

```bash
pytest -v
```

### 4. Build the Docker Image

```bash
docker build -t numberlab-api:v1 .
```

### 5. Start Minikube

```bash
minikube start --driver=docker

kubectl get nodes
```

### 6. Load the Image into Minikube

```bash
minikube image load numberlab-api:v1
```

### 7. Deploy the Application

```bash
kubectl apply -f k8s/deployment.yaml

kubectl apply -f k8s/service.yaml
```

Verify the deployment:

```bash
kubectl get deployments

kubectl get pods

kubectl get services
```

### 8. Deploy Monitoring Components

```bash
kubectl apply -f k8s/prometheus/

kubectl apply -f k8s/grafana/
```

Verify:

```bash
kubectl get pods
```

### 9. Access Services

Use Kubernetes port forwarding to access the ClusterIP services locally.

Run each command in a separate terminal:

```bash
# NumberLab API
kubectl port-forward svc/numberlab-api 8000:8000

# Grafana
kubectl port-forward svc/grafana 3000:3000

# Prometheus
kubectl port-forward svc/prometheus 9090:9090
```

| Service       | Local URL                  |
| ------------- | -------------------------- |
| NumberLab API | http://localhost:8000      |
| Swagger UI    | http://localhost:8000/docs |
| Grafana       | http://localhost:3000      |
| Prometheus    | http://localhost:9090      |

### 10. Run the k6 Staged Test

With the API accessible through port `8000`:

```bash
k6 run load-tests/staged-test.js
```

## 🔍 Kubernetes Verification Commands

```bash
# View cluster nodes
kubectl get nodes

# View application and monitoring Pods
kubectl get pods

# View Deployments
kubectl get deployments

# View Services
kubectl get services

# Check application rollout
kubectl rollout status deployment/numberlab-api

# Inspect application Deployment
kubectl describe deployment numberlab-api

# View application logs
kubectl logs deployment/numberlab-api
```

## 🎯 Project Objectives & Key Learnings

This project explores the infrastructure and operational side of application delivery.

Key areas covered:

- Designing and exposing REST APIs using FastAPI.
- Writing automated tests and integrating them into CI/CD.
- Building and running non-root Docker containers.
- Managing Kubernetes workloads using Deployments and Services.
- Configuring readiness and liveness probes.
- Managing container image versions across Jenkins builds.
- Automating Kubernetes deployments using Jenkins and kubectl.
- Configuring Prometheus scraping and application metrics.
- Building Grafana dashboards using PromQL.
- Performing staged load testing using k6.
- Troubleshooting application, container, and Kubernetes deployment issues.

## 🎯 Deployment Environment

NumberLab runs in a self-contained local Kubernetes environment using Minikube.

| Area                | Implementation                                          |
| ------------------- | ------------------------------------------------------- |
| Orchestration       | Kubernetes workloads managed through Minikube           |
| CI/CD               | Jenkins Declarative Pipeline                            |
| Container Images    | Docker images built locally and loaded into Minikube    |
| Image Versioning    | Jenkins build-number-based tags                         |
| Networking          | Kubernetes ClusterIP Services and local port forwarding |
| Monitoring          | Prometheus metrics collection and Grafana dashboards    |
| Performance Testing | k6 staged virtual-user testing                          |

The infrastructure demonstrates application delivery, deployment automation, and observability in a hands-on environment.

---

## 👨‍💻 Author

**Sourabh Haldar**

Computer Science & Engineering | DevOps & Cloud Infrastructure Enthusiast

- GitHub: [@sourabh-31](https://github.com/sourabh-31)
- Project: [NumberLab API](https://github.com/sourabh-31/numberlab-api)

---

<p align="center">
  <b>Built to explore how applications move from code to deployment, and how they are monitored in production-style environments. 🚀</b>
</p>
