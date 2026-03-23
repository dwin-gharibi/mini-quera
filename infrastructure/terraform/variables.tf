# Variables for mini-quera Infrastructure

# =============================================================================
# General Variables
# =============================================================================

variable "environment" {
  description = "Environment name (dev, staging, prod)"
  type        = string
  default     = "dev"
}

variable "project_name" {
  description = "Project name"
  type        = string
  default     = "mini-quera"
}

# =============================================================================
# AWS Variables
# =============================================================================

variable "aws_region" {
  description = "AWS region"
  type        = string
  default     = "us-east-1"
}

variable "aws_availability_zones" {
  description = "List of availability zones"
  type        = list(string)
  default     = ["us-east-1a", "us-east-1b"]
}

variable "vpc_cidr" {
  description = "CIDR block for VPC"
  type        = string
  default     = "10.0.0.0/16"
}

variable "public_subnet_cidrs" {
  description = "CIDR blocks for public subnets"
  type        = list(string)
  default     = ["10.0.1.0/24", "10.0.2.0/24"]
}

variable "private_subnet_cidrs" {
  description = "CIDR blocks for private subnets"
  type        = list(string)
  default     = ["10.0.10.0/24", "10.0.20.0/24"]
}

# =============================================================================
# EKS Cluster Variables
# =============================================================================

variable "eks_version" {
  description = "Kubernetes version"
  type        = string
  default     = "1.28"
}

variable "eks_node_groups" {
  description = "EKS node group configuration"
  type = map(object({
    instance_types = list(string)
    capacity_type  = string
    scaling_config = object({
      desired_size = number
      max_size     = number
      min_size     = number
    })
    disk_size = number
  }))
  default = {
    general = {
      instance_types = ["t3.medium"]
      capacity_type  = "ON_DEMAND"
      scaling_config = {
        desired_size = 2
        max_size     = 4
        min_size     = 1
      }
      disk_size = 50
    }
    judge = {
      instance_types = ["t3.large"]
      capacity_type  = "ON_DEMAND"
      scaling_config = {
        desired_size = 2
        max_size     = 6
        min_size     = 1
      }
      disk_size = 100
    }
  }
}

# =============================================================================
# Database Variables
# =============================================================================

variable "db_instance_class" {
  description = "RDS instance class"
  type        = string
  default     = "db.t3.medium"
}

variable "db_allocated_storage" {
  description = "RDS allocated storage in GB"
  type        = number
  default     = 50
}

variable "db_engine_version" {
  description = "PostgreSQL engine version"
  type        = string
  default     = "15.4"
}

variable "db_name" {
  description = "Database name"
  type        = string
  default     = "miniquera"
}

variable "db_username" {
  description = "Database master username"
  type        = string
  default     = "miniquera_admin"
  sensitive   = true
}

variable "db_password" {
  description = "Database master password"
  type        = string
  sensitive   = true
}

# =============================================================================
# Application Variables
# =============================================================================

variable "app_replicas" {
  description = "Number of Django app replicas"
  type        = number
  default     = 3
}

variable "celery_worker_replicas" {
  description = "Number of Celery worker replicas"
  type        = number
  default     = 2
}

variable "judge_worker_replicas" {
  description = "Number of Judge worker replicas"
  type        = number
  default     = 3
}

variable "docker_image_tag" {
  description = "Docker image tag for the application"
  type        = string
  default     = "latest"
}

variable "docker_registry" {
  description = "Docker registry URL"
  type        = string
  default     = "public.ecr.aws"
}

variable "docker_repository" {
  description = "Docker repository name"
  type        = string
  default     = "mini-quera"
}

# =============================================================================
# RabbitMQ Variables
# =============================================================================

variable "rabbitmq_username" {
  description = "RabbitMQ username"
  type        = string
  default     = "rabbitmq_user"
  sensitive   = true
}

variable "rabbitmq_password" {
  description = "RabbitMQ password"
  type        = string
  sensitive   = true
}

# =============================================================================
# Monitoring & Logging Variables
# =============================================================================

variable "enable_monitoring" {
  description = "Enable CloudWatch monitoring"
  type        = bool
  default     = true
}

variable "enable_container_insights" {
  description = "Enable EKS Container Insights"
  type        = bool
  default     = true
}

# =============================================================================
# GCP Variables (for GCP deployment)
# =============================================================================

variable "gcp_project_id" {
  description = "GCP Project ID"
  type        = string
  default     = ""
}

variable "gcp_region" {
  description = "GCP Region"
  type        = string
  default     = "us-central1"
}

# =============================================================================
# Azure Variables (for Azure deployment)
# =============================================================================

variable "azure_subscription_id" {
  description = "Azure Subscription ID"
  type        = string
  default     = ""
}

variable "azure_location" {
  description = "Azure Region"
  type        = string
  default     = "eastus"
}
