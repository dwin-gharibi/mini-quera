# Infrastructure for mini-quera

This directory contains all infrastructure code for deploying mini-quera Online Judge System.

## Directory Structure

```
infrastructure/
├── terraform/              # Infrastructure as Code
│   ├── providers.tf        # Provider configurations
│   ├── variables.tf        # Input variables
│   ├── vpc.tf             # VPC and networking
│   ├── eks.tf             # EKS cluster configuration
│   ├── rds.tf             # RDS PostgreSQL database
│   ├── elasticache.tf     # ElastiCache Redis
│   ├── ecr.tf             # ECR repositories
│   └── outputs.tf         # Output values
│
├── ansible/                # Configuration Management
│   ├── inventory.yml       # Host inventory
│   ├── ansible.cfg         # Ansible configuration
│   ├── site.yml            # Main playbook
│   └── roles/
│       ├── common/         # Base configuration
│       ├── docker/         # Docker installation
│       ├── kubernetes/     # K8s tools
│       ├── bastion/        # Bastion host setup
│       └── monitoring/     # Monitoring stack
│
├── kubernetes/             # Kubernetes Manifests
│   ├── namespace.yml       # Namespace definition
│   ├── configmap.yml       # ConfigMaps
│   ├── secret.yml          # Secrets
│   ├── app-deployment.yml  # Django app deployment
│   ├── celery-deployment.yml # Celery workers
│   ├── judge-worker-deployment.yml # Judge workers
│   ├── rabbitmq-deployment.yml # RabbitMQ
│   ├── services.yml        # Kubernetes services
│   ├── ingress.yml         # Ingress configuration
│   ├── hpa.yml             # Horizontal Pod Autoscaler
│   ├── pdb.yml             # Pod Disruption Budgets
│   ├── rbac.yml            # RBAC configuration
│   ├── network-policy.yml  # Network policies
│   ├── resource-quota.yml  # Resource quotas
│   └── kustomization.yml   # Kustomize configuration
│
├── helm/                   # Helm Charts
│   └── miniquera/
│       ├── Chart.yaml      # Chart metadata
│       ├── values.yaml     # Default values
│       ├── values-production.yaml
│       ├── values-development.yaml
│       └── templates/      # Kubernetes templates
│
└── cicd/                   # CI/CD Pipelines
    ├── .github/workflows/  # GitHub Actions
    ├── deploy.sh           # Deployment script
    └── README.md           # CI/CD documentation
```

## Quick Start

### 1. Provision Infrastructure (Terraform)

```bash
cd terraform

# Initialize
terraform init

# Plan
terraform plan -var="environment=dev"

# Apply
terraform apply -var="environment=dev"
```

### 2. Configure Servers (Ansible)

```bash
cd ../ansible

# Test connectivity
ansible all -m ping -i inventory.yml

# Run playbooks
ansible-playbook site.yml -i inventory.yml
```

### 3. Deploy Application (Kubernetes/Helm)

```bash
# Using Helm
cd ../helm
helm install miniquera ./miniquera -n miniquera --create-namespace

# Using kubectl
cd ../kubernetes
kubectl apply -k .
```

## Environments

| Environment | Namespace | Replicas | Purpose |
|-------------|-----------|----------|---------|
| Development | miniquera-dev | 1 | Local development and testing |
| Staging | miniquera-staging | 2 | Pre-production testing |
| Production | miniquera | 5+ | Live production environment |

## Components

### Core Services

- **Django App**: Main web application (Gunicorn)
- **Celery Worker**: Background task processing
- **Celery Beat**: Periodic task scheduler
- **Judge Worker**: Code execution and judging

### Dependencies

- **PostgreSQL**: Primary database (RDS)
- **Redis**: Caching and session storage (ElastiCache)
- **RabbitMQ**: Message broker (Amazon MQ or self-hosted)

### Monitoring

- **Prometheus**: Metrics collection
- **Grafana**: Visualization and dashboards
- **CloudWatch**: AWS logging and monitoring

## Security

- All secrets managed via AWS Secrets Manager or Kubernetes Secrets
- Network policies restrict pod-to-pod communication
- Pod Security Standards enforced
- TLS enabled for all external traffic
- WAF configured for web application firewall

## Cost Optimization

- Use Spot instances for Judge Workers
- Auto-scaling based on demand
- Reserved instances for production databases
- S3 for static and media file storage

## Disaster Recovery

- RDS automated backups with 30-day retention
- Multi-AZ deployment for production
- EKS cluster backup via Velero
- Runbook for disaster recovery procedures

## Support

For issues or questions:
- Check the [main README](../../README.md)
- Review [QWEN.md](../../QWEN.md) for project context
- Open an issue on the repository
