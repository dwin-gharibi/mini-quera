# Infrastructure Guide for mini-quera

This guide provides comprehensive instructions for deploying mini-quera Online Judge System using Terraform, Ansible, Kubernetes, and Helm.

## Table of Contents

1. [Architecture Overview](#architecture-overview)
2. [Prerequisites](#prerequisites)
3. [Terraform Deployment](#terraform-deployment)
4. [Ansible Configuration](#ansible-configuration)
5. [Kubernetes Deployment](#kubernetes-deployment)
6. [Helm Chart Installation](#helm-chart-installation)
7. [CI/CD Pipeline](#cicd-pipeline)
8. [Monitoring and Logging](#monitoring-and-logging)
9. [Backup and Recovery](#backup-and-recovery)
10. [Troubleshooting](#troubleshooting)

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────────┐
│                              AWS Cloud                                   │
│  ┌─────────────────────────────────────────────────────────────────┐    │
│  │                           VPC                                    │    │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐              │    │
│  │  │  Public     │  │  Private    │  │  Private    │              │    │
│  │  │  Subnet A   │  │  Subnet A   │  │  Subnet B   │              │    │
│  │  │             │  │             │  │             │              │    │
│  │  │  ┌───────┐  │  │  ┌───────┐  │  │  ┌───────┐  │              │    │
│  │  │  │  NAT  │  │  │  │  EKS  │  │  │  │  EKS  │  │              │    │
│  │  │  │ Gateway│  │  │  Nodes  │  │  │  │  Nodes  │  │              │    │
│  │  │  └───────┘  │  │  └───────┘  │  │  └───────┘  │              │    │
│  │  │             │  │             │  │             │              │    │
│  │  │  ┌───────┐  │  │  ┌───────┐  │  │  ┌───────┐  │              │    │
│  │  │  │  ALB  │  │  │  │ RDS   │  │  │  │Elasti │  │              │    │
│  │  │  │       │  │  │  │(Postgres)│ │  │ │Cache  │  │              │    │
│  │  │  └───────┘  │  │  └───────┘  │  │  └───────┘  │              │    │
│  │  └─────────────┴──┴─────────────┴──┴─────────────┘              │    │
│  └─────────────────────────────────────────────────────────────────┘    │
│                                                                          │
│  ┌─────────────────────────────────────────────────────────────────┐    │
│  │                    EKS Cluster                                   │    │
│  │  ┌────────────┐  ┌────────────┐  ┌────────────┐                 │    │
│  │  │Django App  │  │   Celery   │  │   Judge    │                 │    │
│  │  │Deployment  │  │  Workers   │  │  Workers   │                 │    │
│  │  │ (3-5 pods) │  │ (2-4 pods) │  │ (3-6 pods) │                 │    │
│  │  └────────────┘  └────────────┘  └────────────┘                 │    │
│  └─────────────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────────────┘
```

## Prerequisites

### Required Tools

```bash
# AWS CLI
aws --version  # >= 2.0

# Terraform
terraform --version  # >= 1.5.0

# Ansible
ansible --version  # >= 2.14

# kubectl
kubectl version --client  # >= 1.28

# Helm
helm version  # >= 3.10

# Docker
docker --version  # >= 24.0
```

### AWS Credentials

```bash
# Configure AWS credentials
aws configure
# Or use environment variables
export AWS_ACCESS_KEY_ID="your-access-key"
export AWS_SECRET_ACCESS_KEY="your-secret-key"
export AWS_DEFAULT_REGION="us-east-1"
```

## Terraform Deployment

### Initialize Terraform

```bash
cd infrastructure/terraform

# Initialize Terraform
terraform init

# Format configuration
terraform fmt

# Validate configuration
terraform validate
```

### Plan and Apply

```bash
# Create a plan
terraform plan -var="environment=dev" -out=tfplan

# Review the plan
terraform show tfplan

# Apply the configuration
terraform apply tfplan

# Or apply directly
terraform apply -var="environment=dev" -auto-approve
```

### Output Values

```bash
# Get all outputs
terraform output

# Get specific output
terraform output eks_cluster_endpoint
terraform output rds_endpoint
terraform output redis_primary_endpoint
```

### Destroy Infrastructure

```bash
# Destroy all resources
terraform destroy -var="environment=dev"

# Destroy specific resource
terraform destroy -target=aws_eks_cluster.cluster -var="environment=dev"
```

### State Management

```bash
# View state
terraform state list

# Show specific resource
terraform state show aws_eks_cluster.cluster

# Move resource in state
terraform state mv aws_s3_bucket.old aws_s3_bucket.new

# Import existing resource
terraform import aws_s3_bucket.my_bucket bucket-name
```

## Ansible Configuration

### Inventory Setup

```bash
cd infrastructure/ansible

# Update inventory with your hosts
vim inventory.yml

# Test connectivity
ansible all -m ping -i inventory.yml
```

### Run Playbooks

```bash
# Run site playbook
ansible-playbook site.yml -i inventory.yml

# Run specific role
ansible-playbook site.yml -i inventory.yml --tags docker

# Run with extra variables
ansible-playbook site.yml -i inventory.yml -e "env_name=production"

# Dry run
ansible-playbook site.yml -i inventory.yml --check

# Limit to specific hosts
ansible-playbook site.yml -i inventory.yml --limit management
```

### Vault for Secrets

```bash
# Create vault password file
echo "your-vault-password" > ~/.ansible_vault_pass
chmod 600 ~/.ansible_vault_pass

# Encrypt a file
ansible-vault encrypt group_vars/all/secrets.yml

# Edit encrypted file
ansible-vault edit group_vars/all/secrets.yml

# View encrypted file
ansible-vault view group_vars/all/secrets.yml

# Run playbook with vault
ansible-playbook site.yml -i inventory.yml --vault-password-file ~/.ansible_vault_pass
```

## Kubernetes Deployment

### Using kubectl and Kustomize

```bash
cd infrastructure/kubernetes

# Configure kubectl
aws eks update-kubeconfig --region us-east-1 --name miniquera-eks

# Apply all manifests
kubectl apply -k .

# Apply specific resource
kubectl apply -f namespace.yml
kubectl apply -f app-deployment.yml

# Check deployment status
kubectl get pods -n miniquera
kubectl get deployments -n miniquera
kubectl get services -n miniquera
```

### Using Helm

```bash
cd infrastructure/helm

# Add dependencies
helm dependency update miniquera

# Install chart
helm install miniquera ./miniquera \
  --namespace miniquera \
  --create-namespace \
  -f values-production.yaml

# Upgrade release
helm upgrade miniquera ./miniquera \
  --namespace miniquera \
  -f values-production.yaml

# Uninstall release
helm uninstall miniquera --namespace miniquera

# Check release status
helm status miniquera --namespace miniquera
helm list --namespace miniquera

# Rollback
helm rollback miniquera 1 --namespace miniquera
```

### Values Files

Create environment-specific values files:

```yaml
# values-production.yaml
replicaCount:
  app: 5
  celery: 4
  judgeWorker: 5

resources:
  app:
    requests:
      cpu: 500m
      memory: 1Gi
    limits:
      cpu: 2000m
      memory: 2Gi

database:
  host: your-rds-endpoint.rds.amazonaws.com
  password: your-password

ingress:
  hosts:
    - host: miniquera.example.com
      paths:
        - path: /
          pathType: Prefix

django:
  debug: false
  secretKey: your-secret-key
```

## CI/CD Pipeline

### GitHub Actions Workflow

```yaml
# .github/workflows/deploy.yml
name: Deploy to EKS

on:
  push:
    branches: [main]

jobs:
  build-and-deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Configure AWS credentials
        uses: aws-actions/configure-aws-credentials@v2
        with:
          aws-access-key-id: ${{ secrets.AWS_ACCESS_KEY_ID }}
          aws-secret-access-key: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
          aws-region: us-east-1
      
      - name: Login to Amazon ECR
        id: login-ecr
        uses: aws-actions/amazon-ecr-login@v1
      
      - name: Build and push Docker images
        env:
          ECR_REGISTRY: ${{ steps.login-ecr.outputs.registry }}
          IMAGE_TAG: ${{ github.sha }}
        run: |
          docker build -t $ECR_REGISTRY/miniquera-app:$IMAGE_TAG .
          docker push $ECR_REGISTRY/miniquera-app:$IMAGE_TAG
      
      - name: Update kubeconfig
        run: aws eks update-kubeconfig --name miniquera-eks
      
      - name: Deploy to Kubernetes
        run: |
          helm upgrade --install miniquera ./infrastructure/helm/miniquera \
            --set image.app.tag=$IMAGE_TAG \
            --namespace miniquera
```

## Monitoring and Logging

### Prometheus and Grafana

```bash
# Install kube-prometheus-stack
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm install kube-prometheus prometheus-community/kube-prometheus-stack \
  --namespace monitoring \
  --create-namespace

# Access Grafana
kubectl port-forward svc/kube-prometheus-grafana -n monitoring 3000:80
# Default credentials: admin/prom-operator
```

### CloudWatch Logs

```bash
# View logs
aws logs describe-log-groups --log-group-name-prefix /aws/eks/miniquera

# Stream logs
aws logs tail /aws/eks/miniquera/app --follow
```

## Backup and Recovery

### Database Backup

```bash
# Create RDS snapshot
aws rds create-db-snapshot \
  --db-instance-identifier miniquera-db \
  --db-snapshot-identifier miniquera-snapshot-$(date +%Y%m%d-%H%M%S)

# Restore from snapshot
aws rds restore-db-instance-from-db-snapshot \
  --db-instance-identifier miniquera-db-restored \
  --db-snapshot-identifier miniquera-snapshot-20240101-120000
```

### etcd Backup (EKS managed)

EKS manages etcd automatically, but you can backup application data:

```bash
# Backup Kubernetes resources
kubectl get all -n miniquera -o yaml > k8s-backup.yaml

# Backup ConfigMaps and Secrets
kubectl get configmaps -n miniquera -o yaml > configmaps-backup.yaml
kubectl get secrets -n miniquera -o yaml > secrets-backup.yaml
```

## Troubleshooting

### Common Issues

1. **Pod not starting**
```bash
kubectl describe pod <pod-name> -n miniquera
kubectl logs <pod-name> -n miniquera
```

2. **Database connection issues**
```bash
kubectl exec -it <pod-name> -n miniquera -- python manage.py dbshell
```

3. **Celery worker not processing tasks**
```bash
kubectl exec -it <celery-pod> -n miniquera -- celery -A core inspect active
kubectl exec -it <celery-pod> -n miniquera -- celery -A core inspect registered
```

4. **Judge worker issues**
```bash
kubectl exec -it <judge-pod> -n miniquera -- docker ps
kubectl exec -it <judge-pod> -n miniquera -- ls -la /judge
```

### Useful kubectl Commands

```bash
# Get all resources
kubectl get all -n miniquera

# Describe resource
kubectl describe deployment miniquera-app -n miniquera

# View logs
kubectl logs -f deployment/miniquera-app -n miniquera

# Execute command
kubectl exec -it deployment/miniquera-app -n miniquera -- python manage.py shell

# Port forward
kubectl port-forward svc/miniquera-app -n miniquera 8080:80

# Scale deployment
kubectl scale deployment miniquera-app --replicas=5 -n miniquera

# Rolling restart
kubectl rollout restart deployment/miniquera-app -n miniquera
```
