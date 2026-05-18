# Employee Daily Task Management System

Production-ready Flask application deployed on Google Kubernetes Engine (GKE) using GitOps workflow with GitLab CI/CD and ArgoCD.

---

# Project Overview

The Employee Daily Task Management System is a cloud-native web application developed using Python Flask and MySQL.

This application helps organizations manage and monitor employee daily work activities, task progress, productivity, and work-hour tracking from a centralized dashboard.

The project also demonstrates an enterprise-level DevOps implementation using:

- GitLab CI/CD
- Docker
- ArgoCD
- Kubernetes (GKE)
- Cloud SQL (MySQL)
- GitOps Deployment Workflow

---

# Application Purpose

The main purpose of this application is to simplify employee daily task tracking and improve team productivity management.

Organizations can use this application to:

- Track employee daily work
- Monitor task completion status
- Maintain daily activity records
- Calculate work hours
- Generate productivity visibility
- Improve reporting and task management

This project was also created to demonstrate real-world DevOps and Kubernetes deployment practices for production environments.

---

# Key Features

- Employee task management dashboard
- Add and manage daily tasks
- Task history tracking
- Daily work-hour calculation
- Flask + MySQL integration
- GitOps deployment using ArgoCD
- Automated CI/CD pipeline with GitLab
- Kubernetes deployment on GKE
- Horizontal Pod Autoscaling (HPA)
- ResourceQuota and resource limits
- Secure Secret management
- Production-ready health checks

---

# Application Workflow

```text
Employee Adds Task
        ↓
Flask Application Processes Request
        ↓
Task Stored in MySQL Database
        ↓
Dashboard Displays Task Details
        ↓
Manager Monitors Productivity & Work Hours
```

---

# DevOps / GitOps Architecture

```text
Developer
   ↓
GitLab Repository
   ↓
GitLab CI/CD Pipeline
   ↓
Docker Image Build
   ↓
Artifact Registry
   ↓
GitOps Repository
   ↓
ArgoCD
   ↓
GKE Cluster
   ↓
Cloud SQL MySQL
   ↓
Employee Task Management Application
```

---

# Technology Stack

| Category | Technology |
|---|---|
| Frontend | HTML, CSS, Bootstrap |
| Backend | Python Flask |
| Database | MySQL (Cloud SQL) |
| Containerization | Docker |
| CI/CD | GitLab CI/CD |
| GitOps | ArgoCD |
| Container Orchestration | Kubernetes (GKE) |
| Cloud Provider | Google Cloud Platform |

---

# Flask Application Flow

## Dashboard Route

```python
@app.route('/')
def dashboard():
```

### Purpose
- Displays all employee tasks
- Shows total daily working hours
- Fetches data from MySQL database

---

## Add Task Route

```python
@app.route('/add', methods=['GET', 'POST'])
def add_task():
```

### Purpose
- Add employee daily tasks
- Store task details in MySQL database

---

## View Task Route

```python
@app.route('/view')
def view_tasks():
```

### Purpose
- View all employee task records
- Display task history

---

# Database Table Structure

## employee_tasks

| Column Name | Description |
|---|---|
| employee_name | Employee name |
| task_title | Task title |
| task_description | Task description |
| hours_spent | Time spent on task |
| status | Task status |
| task_date | Task creation date |

---

# Kubernetes Deployment Configuration

## deployment.yaml

```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: employee-task-app

---

apiVersion: v1
kind: ResourceQuota
metadata:
  name: employee-task-resourcequota
  namespace: employee-task-app

spec:
  hard:
    requests.cpu: "2"
    requests.memory: 4Gi
    limits.cpu: "4"
    limits.memory: 8Gi
    pods: "10"

---

apiVersion: apps/v1
kind: Deployment
metadata:
  name: employee-task-app
  namespace: employee-task-app

spec:
  replicas: 2

  selector:
    matchLabels:
      app: employee-task-app

  template:
    metadata:
      labels:
        app: employee-task-app

    spec:
      containers:
      - name: employee-task-app

        image: asia-south1-docker.pkg.dev/devopsmar26/employee-task-app/employee-task-app:latest

        ports:
        - containerPort: 5000

        envFrom:
        - configMapRef:
            name: employee-task-config

        - secretRef:
            name: employee-task-secret

        resources:
          requests:
            memory: "512Mi"
            cpu: "250m"

          limits:
            memory: "1Gi"
            cpu: "500m"

        readinessProbe:
          httpGet:
            path: /
            port: 5000
          initialDelaySeconds: 10
          periodSeconds: 5

        livenessProbe:
          httpGet:
            path: /
            port: 5000
          initialDelaySeconds: 30
          periodSeconds: 10

---

apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: employee-task-hpa
  namespace: employee-task-app

spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: employee-task-app

  minReplicas: 2
  maxReplicas: 5

  metrics:
  - type: Resource
    resource:
      name: cpu

      target:
        type: Utilization
        averageUtilization: 70

---

apiVersion: v1
kind: Service
metadata:
  name: employee-task-service
  namespace: employee-task-app

spec:
  type: LoadBalancer

  selector:
    app: employee-task-app

  ports:
    - port: 80
      targetPort: 5000
```

---

# configmap.yaml

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: employee-task-config
  namespace: employee-task-app

data:
  MYSQL_HOST: "172.29.64.xx"
  MYSQL_USER: "vms"
  MYSQL_DB: "daily-task"
```

---

# secret.yaml

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: employee-task-secret
  namespace: employee-task-app

type: Opaque

stringData:
  MYSQL_PASSWORD: "your-password"
```

---

# GitOps Deployment Flow

## Step 1 — Developer Pushes Code

Developer pushes application code to GitLab repository.

---

## Step 2 — GitLab CI/CD Pipeline Starts

Pipeline automatically:

- Builds Docker image
- Pushes image to Artifact Registry
- Updates Kubernetes GitOps repository

---

## Step 3 — ArgoCD Detects Changes

ArgoCD continuously monitors GitOps repository.

When changes are detected:

- ArgoCD automatically syncs Kubernetes cluster

---

## Step 4 — GKE Deployment

Kubernetes deploys:

- Namespace
- Deployment
- Service
- ConfigMap
- Secret
- HPA
- ResourceQuota

---

## Step 5 — Application Accessible

LoadBalancer service exposes application externally.

Users access application using external IP.

---

# Kubernetes Commands

## Check Pods

```bash
kubectl get pods -n employee-task-app
```

## Check Services

```bash
kubectl get svc -n employee-task-app
```

## Check HPA

```bash
kubectl get hpa -n employee-task-app
```

## Check ResourceQuota

```bash
kubectl get resourcequota -n employee-task-app
```

## View Logs

```bash
kubectl logs POD_NAME -n employee-task-app
```

---

# Production Features Implemented

- GitOps deployment workflow
- Kubernetes autoscaling
- Resource management
- Namespace isolation
- Health checks
- Cloud-native deployment
- Secure secret management
- CI/CD automation
- High availability deployment

---

# Future Improvements

- User authentication
- RBAC implementation
- Monitoring with Prometheus & Grafana
- Helm chart deployment
- Terraform automation
- HTTPS Ingress
- Backup & Disaster Recovery

---

# About Me

## Shekhar Shukla

GCP DevOps Engineer with experience in:

- Google Cloud Platform (GCP)
- GitLab CI/CD
- Docker
- Kubernetes (GKE)
- ArgoCD
- Cloud SQL
- Linux Administration
- DevOps Automation

---
