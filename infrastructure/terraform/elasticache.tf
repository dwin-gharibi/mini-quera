# ElastiCache Redis for Celery Broker & Caching

# Random password for Redis
resource "random_password" "redis_auth" {
  count   = 1
  length  = 32
  special = false
}

# Subnet Group for ElastiCache
resource "aws_elasticache_subnet_group" "main" {
  name       = "${var.project_name}-cache-subnet-group"
  subnet_ids = aws_subnet.private[*].id

  tags = {
    Name = "${var.project_name}-cache-subnet-group"
  }
}

# Parameter Group
resource "aws_elasticache_parameter_group" "main" {
  family = "redis7"
  name   = "${var.project_name}-redis-params"

  parameter {
    name  = "maxmemory-policy"
    value = "allkeys-lru"
  }

  parameter {
    name  = "timeout"
    value = "300"
  }

  tags = {
    Name = "${var.project_name}-redis-params"
  }
}

# Redis Cluster (Cluster mode disabled for simplicity)
resource "aws_elasticache_replication_group" "main" {
  replication_group_id          = "${var.project_name}-redis"
  description                   = "Redis replication group for ${var.project_name}"
  engine                        = "redis"
  engine_version                = "7.0"
  node_type                     = "cache.t3.medium"
  num_cache_clusters            = var.environment == "prod" ? 3 : 1
  automatic_failover_enabled    = var.environment == "prod" ? true : false
  multi_az_enabled              = var.environment == "prod" ? true : false
  subnet_group_name             = aws_elasticache_subnet_group.main.name
  parameter_group_name          = aws_elasticache_parameter_group.main.name
  security_group_ids            = [aws_security_group.elasticache.id]
  at_rest_encryption_enabled    = true
  transit_encryption_enabled    = true
  auth_token                    = random_password.redis_auth[0].result
  port                          = 6379

  # Maintenance window
  maintenance_window = "Mon:05:00-Mon:06:00"

  # Snapshot configuration
  snapshot_retention_limit = var.environment == "prod" ? 30 : 7
  snapshot_window          = "02:00-03:00"

  # Auto scaling (production only)
  automatic_failover_enabled = var.environment == "prod" ? true : false

  tags = {
    Name = "${var.project_name}-redis"
  }
}

# Outputs
output "redis_primary_endpoint" {
  description = "Redis primary endpoint"
  value       = aws_elasticache_replication_group.main.primary_endpoint_address
}

output "redis_port" {
  description = "Redis port"
  value       = aws_elasticache_replication_group.main.port
}

output "redis_auth_token" {
  description = "Redis auth token"
  value       = random_password.redis_auth[0].result
  sensitive   = true
}
