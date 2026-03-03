# Terraform + MinIO — Local S3 Infrastructure Lab

Zero-cost local infrastructure playground using Terraform and MinIO as an S3-compatible backend. No AWS account required.

## Stack

| Tool | Role |
|------|------|
| Terraform | Infrastructure as Code |
| MinIO | S3-compatible object storage |
| Docker Compose | Local orchestration |

## Architecture
```
┌─────────────────────────────────────┐
│           Docker Network            │
│                                     │
│  ┌──────────┐      ┌─────────────┐  │
│  │ Terraform│─────▶│  MinIO Dev  │  │
│  │ container│      │  :9000/9001 │  │
│  └──────────┘      └─────────────┘  │
│       │                             │
│       └───────────▶┌─────────────┐  │
│                    │MinIO Staging│  │
│                    │  :9002/9003 │  │
│                    └─────────────┘  │
└─────────────────────────────────────┘
```

## Quickstart
```sh
git clone https://github.com/yourname/terraform-minio-lab
cd terraform-minio-lab
docker compose up -d
docker exec -it terraform sh
terraform init
terraform workspace new dev
terraform apply -var="minio_endpoint=http://minio-dev:9000" -var="environment=dev"
```

MinIO console → http://localhost:9001 — `admin / password123`

## Multi-environment
```sh
terraform workspace new staging
terraform apply \
  -var="minio_endpoint=http://minio-staging:9000" \
  -var="environment=staging"
```

Each workspace maintains an isolated state file under `terraform.tfstate.d/`.

## What you learn

- Terraform core workflow — init, plan, apply, destroy
- State file mechanics and drift detection
- S3-compatible provider configuration
- Multi-environment isolation via workspaces
- `force_destroy`, `prevent_destroy`, `depends_on` semantics

## Project Structure
```
.
├── docker-compose.yml
├── main.tf
├── variables.tf
├── outputs.tf
└── versions.tf
```