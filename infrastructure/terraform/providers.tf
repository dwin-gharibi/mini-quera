# Terraform configuration for mini-quera Online Judge System
# Supports AWS, GCP, and Azure - select one provider block

terraform {
  required_version = ">= 1.5.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
    google = {
      source  = "hashicorp/google"
      version = "~> 5.0"
    }
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 3.0"
    }
    kubernetes = {
      source  = "hashicorp/kubernetes"
      version = "~> 2.23"
    }
    helm = {
      source  = "hashicorp/helm"
      version = "~> 2.12"
    }
    random = {
      source  = "hashicorp/random"
      version = "~> 3.5"
    }
  }

  backend "s3" {
    bucket = "mini-quera-terraform-state"
    key    = "terraform.tfstate"
    region = "us-east-1"
    # Uncomment for state locking
    # dynamodb_table = "terraform-locks"
    # encrypt        = true
  }
}

# Variable to select provider
variable "cloud_provider" {
  description = "Cloud provider to use (aws, gcp, azure)"
  type        = string
  default     = "aws"
}

# AWS Provider Configuration
provider "aws" {
  region = var.aws_region

  default_tags {
    tags = {
      Project     = "mini-quera"
      Environment = var.environment
      ManagedBy   = "terraform"
    }
  }
}

# GCP Provider Configuration (uncomment when using GCP)
# provider "google" {
#   project = var.gcp_project_id
#   region  = var.gcp_region
# }

# Azure Provider Configuration (uncomment when using Azure)
# provider "azurerm" {
#   features {}
#   subscription_id = var.azure_subscription_id
# }

# Kubernetes Provider (configured after EKS/GKE/AKS creation)
provider "kubernetes" {
  host                   = data.aws_eks_cluster.cluster[*].endpoint[0]
  cluster_ca_certificate = base64decode(data.aws_eks_cluster.cluster[*].certificate_authority[0].data[0])
  exec {
    api_version = "client.authentication.k8s.io/v1beta1"
    command     = "aws"
    args        = ["eks", "get-token", "--cluster-name", aws_eks_cluster.cluster[0].name]
  }
}

# Helm Provider
provider "helm" {
  kubernetes {
    host                   = data.aws_eks_cluster.cluster[*].endpoint[0]
    cluster_ca_certificate = base64decode(data.aws_eks_cluster.cluster[*].certificate_authority[0].data[0])
    exec {
      api_version = "client.authentication.k8s.io/v1beta1"
      command     = "aws"
      args        = ["eks", "get-token", "--cluster-name", aws_eks_cluster.cluster[0].name]
    }
  }
}
