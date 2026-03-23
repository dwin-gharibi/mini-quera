# Helm Chart for mini-quera Online Judge System

This Helm chart deploys the mini-quera Online Judge System on Kubernetes.

## Prerequisites

- Kubernetes 1.25+
- Helm 3.10+
- PV provisioner support in the underlying infrastructure
- (Optional) Prometheus Operator for monitoring
- (Optional) cert-manager for TLS certificates

## Installation

### Add the Helm repository

```bash
helm repo add miniquera https://charts.mini.quera.dwin.codes
helm repo update
```

### Install the chart

```bash
# With default values (for development)
helm install miniquera miniquera/miniquera -n miniquera --create-namespace

# With custom values
helm install miniquera miniquera/miniquera \
  -n miniquera \
  --create-namespace \
  -f values-production.yaml

# With inline values
helm install miniquera miniquera/miniquera \
  -n miniquera \
  --create-namespace \
  --set ingress.enabled=true \
  --set ingress.hosts[0].host=miniquera.example.com \
  --set database.host=my-rds-endpoint.rds.amazonaws.com
```

## Configuration

The following table lists the configurable parameters of the mini-quera chart and their default values.

| Parameter | Description | Default |
|-----------|-------------|---------|
| `replicaCount.app` | Number of Django app replicas | `3` |
| `replicaCount.celery` | Number of Celery worker replicas | `2` |
| `replicaCount.judgeWorker` | Number of Judge worker replicas | `3` |
| `image.app.repository` | Django app image repository | `miniquera-app` |
| `image.app.tag` | Django app image tag | `latest` |
| `image.judgeWorker.repository` | Judge worker image repository | `miniquera-judge-worker` |
| `database.type` | Database type (external/postgresql) | `external` |
| `database.host` | External database host | `""` |
| `database.postgresql.enabled` | Enable embedded PostgreSQL | `false` |
| `rabbitmq.enabled` | Enable embedded RabbitMQ | `true` |
| `redis.enabled` | Enable embedded Redis | `false` |
| `ingress.enabled` | Enable Ingress | `true` |
| `ingress.className` | Ingress class name | `nginx` |
| `autoscaling.app.enabled` | Enable HPA for app | `true` |
| `monitoring.enabled` | Enable monitoring | `true` |
| `features.plagiarismDetection` | Enable plagiarism detection | `true` |
| `features.contests` | Enable contests feature | `true` |
| `features.lms` | Enable LMS feature | `true` |

## Values Files

- `values.yaml` - Default values for development
- `values-production.yaml` - Production-ready values (create your own)
- `values-staging.yaml` - Staging environment values (create your own)

## Upgrade

```bash
helm upgrade miniquera miniquera/miniquera \
  -n miniquera \
  -f values-production.yaml
```

## Uninstall

```bash
helm uninstall miniquera -n miniquera
```

## Monitoring

If monitoring is enabled, the chart creates a ServiceMonitor resource that can be scraped by Prometheus.

Access Grafana dashboards (if deployed):
```bash
kubectl port-forward svc/grafana -n monitoring 3000:80
```

## Backup

### Database Backup

```bash
# PostgreSQL backup
kubectl exec -it miniquera-postgresql-0 -n miniquera -- pg_dump -U miniquera miniquera > backup.sql

# Restore
kubectl exec -i miniquera-postgresql-0 -n miniquera -- psql -U miniquera miniquera < backup.sql
```

### Media Files Backup

```bash
# Create a backup pod
kubectl run backup-pod --image=busybox -it --rm --restart=Never -- \
  tar czf - -C /media . > media-backup.tar.gz
```

## Troubleshooting

### Check pod status
```bash
kubectl get pods -n miniquera
kubectl describe pod <pod-name> -n miniquera
```

### View logs
```bash
kubectl logs -f deployment/miniquera-app -n miniquera
kubectl logs -f deployment/miniquera-celery -n miniquera
```

### Execute commands in pod
```bash
kubectl exec -it deployment/miniquera-app -n miniquera -- python manage.py shell
```

## Security Considerations

1. Use secrets management (AWS Secrets Manager, HashiCorp Vault) for production
2. Enable network policies to restrict pod-to-pod communication
3. Use pod security policies/admission for privilege restrictions
4. Enable TLS for all external communications
5. Regular security scanning of container images
