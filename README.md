# ML Platform - Production-Ready ML API Deployment

A complete infrastructure-as-code project demonstrating production deployment of a machine learning API on AWS using modern cloud-native tools.

## Live Demo

**API Endpoint:** http://ml-platform-alb-1592858705.us-east-1.elb.amazonaws.com/docs

Try the interactive API documentation to test predictions in real-time.

## Project Overview

This project showcases:
- **Infrastructure as Code**: Full AWS infrastructure defined in Terraform
- **Containerization**: Docker-based application packaging
- **Cloud Deployment**: Serverless container orchestration with ECS Fargate
- **Production Patterns**: Load balancing, health checks, logging, and monitoring

### Architecture

```
GitHub → Docker Image → AWS ECR → ECS Fargate → Application Load Balancer → Public Internet
                                      ↓
                                CloudWatch Logs
```

**Components:**
- **FastAPI**: High-performance Python web framework for the ML API
- **Docker**: Containerizes the application for consistent deployment
- **AWS ECR**: Private container registry for storing Docker images
- **AWS ECS Fargate**: Serverless container orchestration (no server management)
- **Application Load Balancer**: Distributes traffic and provides public endpoint
- **CloudWatch**: Centralized logging and monitoring
- **Terraform**: Infrastructure provisioning and management

## Tech Stack

**Application:**
- Python 3.10
- FastAPI 0.109.0
- Uvicorn (ASGI server)
- Pydantic (data validation)

**Infrastructure:**
- Terraform ~> 1.0
- AWS Provider ~> 5.0
- AWS Services: ECS, ECR, ALB, CloudWatch, VPC, IAM

**Development:**
- Docker
- Git

## Project Structure

```
ml-platform/
├── app/
│   └── main.py              # FastAPI application with ML endpoints
├── terraform/
│   ├── main.tf              # Main infrastructure configuration
│   ├── variables.tf         # Input variables
│   └── outputs.tf           # Output values (URLs, resource names)
├── Dockerfile               # Container build instructions
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## API Endpoints

### `GET /health`
Health check endpoint for load balancer monitoring.

**Response:**
```json
{
  "status": "healthy",
  "model_loaded": true,
  "timestamp": "2026-03-14T01:00:00.000000"
}
```

### `POST /predict`
Make a prediction using the ML model.

**Request:**
```json
{
  "text": "This is a sample text for prediction"
}
```

**Response:**
```json
{
  "prediction": "POSITIVE",
  "confidence": 0.95,
  "timestamp": "2026-03-14T01:00:00.000000"
}
```

### `GET /`
API information and available endpoints.

## Local Development

### Prerequisites
- Docker installed
- Python 3.10+ (for local testing without Docker)
- AWS CLI configured (for deployment)

### Run Locally with Docker

```bash
# Build the image
docker build -t ml-platform-api:latest .

# Run the container
docker run -p 8000:8000 ml-platform-api:latest

# Access the API
open http://localhost:8000/docs
```

### Run Locally with Python

```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
python app/main.py

# Access the API
open http://localhost:8000/docs
```

## AWS Deployment

### Prerequisites
- AWS account with appropriate permissions
- Terraform installed (>= 1.0)
- AWS CLI configured with credentials

### Deployment Steps

1. **Initialize Terraform**
```bash
cd terraform
terraform init
```

2. **Review Infrastructure Plan**
```bash
terraform plan
```

3. **Deploy Infrastructure**
```bash
terraform apply
```

Terraform will create:
- ECR repository for Docker images
- ECS cluster and task definition
- Application Load Balancer
- Security groups
- IAM roles
- CloudWatch log groups

4. **Build and Push Docker Image**
```bash
# Authenticate Docker to ECR
aws ecr get-login-password --region us-east-1 | \
  docker login --username AWS --password-stdin <ECR_REPOSITORY_URL>

# Build image
docker build -t <ECR_REPOSITORY_URL>:latest .

# Push to ECR
docker push <ECR_REPOSITORY_URL>:latest
```

5. **Deploy to ECS**
```bash
aws ecs update-service \
  --cluster ml-platform-cluster \
  --service ml-platform-service \
  --force-new-deployment \
  --region us-east-1
```

6. **Access Your API**

After 2-3 minutes, visit the load balancer URL provided in Terraform outputs:
```bash
terraform output load_balancer_url
```

## Infrastructure Details

### Cost Optimization
- **ECS Fargate**: Pay only for running containers (0.25 vCPU, 512 MB RAM)
- **Application Load Balancer**: Hourly rate + data transfer
- **ECR**: Storage for container images (lifecycle policy keeps only last 5 images)
- **CloudWatch Logs**: 7-day retention period

**Estimated monthly cost:** ~$30-40 for light usage

### Security
- VPC isolation with security groups
- IAM roles with least-privilege permissions
- ECR image scanning enabled
- No hard-coded credentials

### Scalability
- ECS service can scale horizontally (adjust `desired_count`)
- Load balancer distributes traffic across multiple containers
- Stateless design enables easy scaling

## Monitoring

### CloudWatch Logs
```bash
# View logs
aws logs tail /ecs/ml-platform --follow --region us-east-1
```

### Health Checks
- Load balancer performs health checks every 30 seconds
- Unhealthy containers are automatically replaced

## Cleanup

To destroy all AWS resources and avoid charges:

```bash
cd terraform
terraform destroy
```

**Note:** This will delete all infrastructure including logs and container images.

## Future Enhancements

Potential additions to expand this project:
- **Database Integration**: Add RDS PostgreSQL for storing predictions
- **Workflow Orchestration**: Apache Airflow for scheduled model retraining
- **CI/CD Pipeline**: GitHub Actions for automated testing and deployment
- **Model Versioning**: MLflow integration for experiment tracking
- **Advanced Monitoring**: Prometheus + Grafana dashboards
- **Real ML Model**: Replace mock predictions with actual trained model

## Lessons Learned

Key challenges and solutions:
- **Model Download Timeout**: Initial approach downloaded ML models at container startup, causing health check failures. Solved by using mock predictions to demonstrate infrastructure.
- **ECS Image Caching**: Forced new deployments required to ensure latest image was pulled from ECR.
- **Health Check Configuration**: Removed Docker HEALTHCHECK in favor of load balancer health checks to simplify container startup.

## License

MIT License - feel free to use this project as a reference or starting point for your own work.

## Author

Built as a demonstration of cloud infrastructure and ML deployment skills.

**Skills Demonstrated:**
- Infrastructure as Code (Terraform)
- Containerization (Docker)
- Cloud Architecture (AWS)
- API Development (FastAPI)
- DevOps Practices (CI/CD concepts, monitoring, logging)
- Problem Solving (debugging production deployment issues)