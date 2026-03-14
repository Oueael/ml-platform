# terraform/variables.tf
# Input variables for the infrastructure

variable "aws_region" {
  description = "AWS region to deploy resources"
  type        = string
  default     = "us-east-1"
  # default = sets a default value if not specified
}

variable "project_name" {
  description = "Project name used for resource naming"
  type        = string
  default     = "ml-platform"
}

variable "environment" {
  description = "Environment name (dev, staging, prod)"
  type        = string
  default     = "dev"
}
