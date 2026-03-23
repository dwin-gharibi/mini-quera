# Deployment Scripts for mini-quera

## Quick Deploy

```bash
# Deploy to development
./deploy.sh dev

# Deploy to staging
./deploy.sh staging

# Deploy to production
./deploy.sh prod
```

## Scripts

### deploy.sh

Main deployment script that handles all environments.

```bash
#!/bin/bash
set -euo pipefail

ENVIRONMENT="${1:-dev}"
IMAGE_TAG="${2:-latest}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

log_info() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

log_warn() {
    echo -e "${YELLOW}[WARN]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Validate environment
if [[ ! "$ENVIRONMENT" =~ ^(dev|staging|prod)$ ]]; then
    log_error "Invalid environment: $ENVIRONMENT. Must be dev, staging, or prod."
    exit 1
fi

log_info "Starting deployment to $ENVIRONMENT with tag $IMAGE_TAG"

# Set environment-specific variables
case $ENVIRONMENT in
    dev)
        NAMESPACE="miniquera-dev"
        VALUES_FILE="values-development.yaml"
        REPLICAS_APP=1
        REPLICAS_CELERY=1
        REPLICAS_JUDGE=1
        ;;
    staging)
        NAMESPACE="miniquera-staging"
        VALUES_FILE="values-staging.yaml"
        REPLICAS_APP=2
        REPLICAS_CELERY=1
        REPLICAS_JUDGE=2
        ;;
    prod)
        NAMESPACE="miniquera"
        VALUES_FILE="values-production.yaml"
        REPLICAS_APP=5
        REPLICAS_CELERY=4
        REPLICAS_JUDGE=6
        ;;
esac

# Get ECR registry
ECR_REGISTRY=$(aws sts get-caller-identity --query Account --output text).dkr.ecr.$(aws configure get region).amazonaws.com

log_info "ECR Registry: $ECR_REGISTRY"

# Build and push images
log_info "Building Docker images..."

docker build -t "$ECR_REGISTRY/miniquera-app:$IMAGE_TAG" -f Dockerfile "$PROJECT_ROOT"
docker build -t "$ECR_REGISTRY/miniquera-judge-worker:$IMAGE_TAG" -f "$PROJECT_ROOT/judge-worker.Dockerfile" "$PROJECT_ROOT"

log_info "Pushing images to ECR..."

aws ecr get-login-password --region $(aws configure get region) | docker login --username AWS --password-stdin "$ECR_REGISTRY"

docker push "$ECR_REGISTRY/miniquera-app:$IMAGE_TAG"
docker push "$ECR_REGISTRY/miniquera-judge-worker:$IMAGE_TAG"

log_info "Images pushed successfully"

# Update kubeconfig
log_info "Configuring kubectl..."
aws eks update-kubeconfig --name "miniquera-eks-$ENVIRONMENT" --region $(aws configure get region)

# Create namespace if not exists
kubectl create namespace "$NAMESPACE" --dry-run=client -o yaml | kubectl apply -f -

# Deploy with Helm
log_info "Deploying with Helm..."

helm upgrade --install miniquera "$PROJECT_ROOT/infrastructure/helm/miniquera" \
    --namespace "$NAMESPACE" \
    --create-namespace \
    --set image.app.repository="$ECR_REGISTRY/miniquera-app" \
    --set image.app.tag="$IMAGE_TAG" \
    --set image.judgeWorker.repository="$ECR_REGISTRY/miniquera-judge-worker" \
    --set image.judgeWorker.tag="$IMAGE_TAG" \
    --set replicaCount.app=$REPLICAS_APP \
    --set replicaCount.celery=$REPLICAS_CELERY \
    --set replicaCount.judgeWorker=$REPLICAS_JUDGE \
    -f "$PROJECT_ROOT/infrastructure/helm/miniquera/$VALUES_FILE" \
    --wait --timeout 10m

log_info "Deployment initiated"

# Wait for rollout
log_info "Waiting for deployment rollout..."

kubectl rollout status deployment/miniquera-app -n "$NAMESPACE" --timeout=5m
kubectl rollout status deployment/miniquera-celery -n "$NAMESPACE" --timeout=5m
kubectl rollout status deployment/miniquera-judge-worker -n "$NAMESPACE" --timeout=5m

# Health checks
log_info "Running health checks..."

if [[ "$ENVIRONMENT" == "prod" || "$ENVIRONMENT" == "staging" ]]; then
    ENDPOINT=$(kubectl get ingress miniquera -n "$NAMESPACE" -o jsonpath='{.status.loadBalancer.ingress[0].hostname}')
    
    for i in {1..10}; do
        if curl -sf "https://$ENDPOINT/health/" > /dev/null; then
            log_info "Health check passed!"
            break
        fi
        log_warn "Health check attempt $i failed, retrying..."
        sleep 5
    done
fi

log_info "Deployment to $ENVIRONMENT completed successfully!"
log_info "Application URL: $(kubectl get ingress miniquera -n "$NAMESPACE" -o jsonpath='{.status.loadBalancer.ingress[0].hostname}')"
```

### rollback.sh

Rollback to previous deployment.

```bash
#!/bin/bash
set -euo pipefail

ENVIRONMENT="${1:-staging}"
REVISION="${2:-}"

NAMESPACE="miniquera"
if [[ "$ENVIRONMENT" == "dev" ]]; then
    NAMESPACE="miniquera-dev"
elif [[ "$ENVIRONMENT" == "staging" ]]; then
    NAMESPACE="miniquera-staging"
fi

echo "Rolling back $ENVIRONMENT deployment..."

if [[ -n "$REVISION" ]]; then
    helm rollback miniquera "$REVISION" -n "$NAMESPACE"
else
    helm rollback miniquera -n "$NAMESPACE"
fi

echo "Rollback completed"
```

### scale.sh

Scale deployments.

```bash
#!/bin/bash
set -euo pipefail

COMPONENT="${1:-app}"
REPLICAS="${2:-3}"
ENVIRONMENT="${3:-staging}"

NAMESPACE="miniquera"
if [[ "$ENVIRONMENT" == "dev" ]]; then
    NAMESPACE="miniquera-dev"
elif [[ "$ENVIRONMENT" == "staging" ]]; then
    NAMESPACE="miniquera-staging"
fi

echo "Scaling miniquera-$COMPONENT to $REPLICAS replicas in $ENVIRONMENT..."

kubectl scale deployment "miniquera-$COMPONENT" --replicas="$REPLICAS" -n "$NAMESPACE"

echo "Scale completed"
```

### status.sh

Check deployment status.

```bash
#!/bin/bash
set -euo pipefail

ENVIRONMENT="${1:-staging}"

NAMESPACE="miniquera"
if [[ "$ENVIRONMENT" == "dev" ]]; then
    NAMESPACE="miniquera-dev"
elif [[ "$ENVIRONMENT" == "staging" ]]; then
    NAMESPACE="miniquera-staging"
fi

echo "=== Deployment Status for $ENVIRONMENT ==="
echo ""

echo "=== Pods ==="
kubectl get pods -n "$NAMESPACE" -o wide
echo ""

echo "=== Deployments ==="
kubectl get deployments -n "$NAMESPACE"
echo ""

echo "=== Services ==="
kubectl get services -n "$NAMESPACE"
echo ""

echo "=== Ingress ==="
kubectl get ingress -n "$NAMESPACE"
echo ""

echo "=== Helm Release ==="
helm status miniquera -n "$NAMESPACE"
```
