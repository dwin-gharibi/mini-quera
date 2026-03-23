# ECR Repositories for mini-quera Docker Images

# Main Application Repository
resource "aws_ecr_repository" "app" {
  name                 = "${var.project_name}-app"
  image_tag_mutability = "MUTABLE"

  image_scanning_configuration {
    scan_on_push = true
  }

  encryption_configuration {
    encryption_type = "AES256"
  }

  tags = {
    Name = "${var.project_name}-app"
  }
}

# Judge Worker Repository
resource "aws_ecr_repository" "judge_worker" {
  name                 = "${var.project_name}-judge-worker"
  image_tag_mutability = "MUTABLE"

  image_scanning_configuration {
    scan_on_push = true
  }

  encryption_configuration {
    encryption_type = "AES256"
  }

  tags = {
    Name = "${var.project_name}-judge-worker"
  }
}

# Lifecycle Policy for App Repository
resource "aws_ecr_lifecycle_policy" "app" {
  repository = aws_ecr_repository.app.name

  policy = jsonencode({
    rules = [
      {
        rulePriority = 1
        description  = "Keep last 30 images"
        selection = {
          tagStatus     = "any"
          countType     = "imageCountMoreThan"
          countNumber   = 30
        }
        action = {
          type = "expire"
        }
      },
      {
        rulePriority = 2
        description  = "Keep tagged images"
        selection = {
          tagStatus     = "tagged"
          tagPrefixList = ["latest", "prod", "staging"]
          countType     = "sinceImagePushed"
          countUnit     = "days"
          countNumber   = 90
        }
        action = {
          type = "expire"
        }
      }
    ]
  })
}

# Lifecycle Policy for Judge Worker Repository
resource "aws_ecr_lifecycle_policy" "judge_worker" {
  repository = aws_ecr_repository.judge_worker.name

  policy = jsonencode({
    rules = [
      {
        rulePriority = 1
        description  = "Keep last 30 images"
        selection = {
          tagStatus     = "any"
          countType     = "imageCountMoreThan"
          countNumber   = 30
        }
        action = {
          type = "expire"
        }
      }
    ]
  })
}

# Outputs
output "ecr_app_repository_url" {
  description = "ECR repository URL for app"
  value       = aws_ecr_repository.app.repository_url
}

output "ecr_judge_worker_repository_url" {
  description = "ECR repository URL for judge worker"
  value       = aws_ecr_repository.judge_worker.repository_url
}
