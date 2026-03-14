# terraform/outputs.tf
# Output values displayed after terraform apply

output "ecr_repository_url" {
  description = "URL of the ECR repository"
  value       = aws_ecr_repository.ml_api.repository_url
  # This is where you push your Docker images
}

output "load_balancer_url" {
  description = "URL of the Application Load Balancer"
  value       = "http://${aws_lb.main.dns_name}"
  # This is the public URL to access your API
}

output "ecs_cluster_name" {
  description = "Name of the ECS cluster"
  value       = aws_ecs_cluster.main.name
}

output "cloudwatch_log_group" {
  description = "CloudWatch log group name"
  value       = aws_cloudwatch_log_group.ecs.name
  # Use this to view container logs
}
