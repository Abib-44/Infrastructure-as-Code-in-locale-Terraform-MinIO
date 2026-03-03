# Private Cloud Server
> Local secure infrastructure using Terraform, MinIO, PostgreSQL and Docker — Zero Cloud, Zero Cost.

## Stack

| Tool | Role |
|------|------|
| Terraform | Infrastructure as Code |
| MinIO | S3-compatible object storage |
| PostgreSQL | Relational database |
| pgAdmin | Database GUI |
| Docker Compose | Local orchestration |
| Python + boto3 | S3 upload scripting |

## Architecture
```
┌─────────────────────────────────────────────┐
│                Docker Network               │
│                                             │
│  ┌───────────┐     ┌──────────────────────┐ │
│  │ Terraform │────▶│  MinIO Dev           │ │
│  │ container │     │  API  :9000          │ │
│  │           │     │  Console :9001       │ │
│  │           │     └──────────────────────┘ │
│  │           │                             │ │
│  │           │────▶┌──────────────────────┐ │
│  │           │     │  MinIO Staging       │ │
│  └───────────┘     │  API  :9002          │ │
│                    │  Console :9003       │ │
│  ┌───────────┐     └──────────────────────┘ │
│  │  Python   │────▶  MinIO Dev              │
│  │  boto3    │                              │
│  └───────────┘                              │
│                                             │
│  ┌───────────┐     ┌──────────────────────┐ │
│  │ pgAdmin   │────▶│  PostgreSQL 17       │ │
│  │ :5050     │     │  :5432               │ │
│  └───────────┘     └──────────────────────┘ │
└─────────────────────────────────────────────┘
```

## Project Structure
```
.
├── .env
├── .gitignore
├── docker-compose.yml
├── dockerfiles/
│   ├── nginx/
│   │   └── nginx.conf
│   └── python/
│       └── Dockerfile
├── images/
├── infra/
│   ├── main.tf
│   ├── outputs.tf
│   ├── variables.tf
│   └── versions.tf
├── requirements.txt
├── scripts/
│   └── upload.py
└── README.md
```

## Quickstart

### 1. Clone
```sh
git clone https://github.com/yourname/private-cloud-server
cd private-cloud-server
```

### 2. Configure
```sh
cp .env.example .env
```

Edit `.env` with your values — never commit this file.

### 3. Start
```sh
docker compose up -d
```

### 4. Provision infrastructure
```sh
docker exec -it terraform sh

terraform init

# dev environment
terraform workspace new dev
terraform apply -var="minio_endpoint=http://minio-dev:9000" -var="environment=dev"

# staging environment
terraform workspace new staging
terraform apply -var="minio_endpoint=http://minio-staging:9000" -var="environment=staging"
```

### 5. Upload an image
```sh
docker compose run python python upload.py dev-raw-data /images/photo.jpg
```

## Services

| Service | URL | Credentials |
|---------|-----|-------------|
| MinIO Dev Console | http://localhost:9001 | See `.env` |
| MinIO Staging Console | http://localhost:9003 | See `.env` |
| pgAdmin | http://localhost:5050 | See `.env` |
| PostgreSQL | localhost:5432 | See `.env` |

## Terraform Workspaces

Each workspace maintains a fully isolated state file under `terraform.tfstate.d/`.
```sh
terraform workspace list
terraform workspace select dev
terraform workspace select staging
```

## Environment Variables

Create a `.env` file from `.env.example`:
```env
MINIO_ROOT_USER=
MINIO_ROOT_PASSWORD=

AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=

POSTGRES_USER=
POSTGRES_PASSWORD=
POSTGRES_DB=

PGADMIN_EMAIL=
PGADMIN_PASSWORD=
```

## What You Learn

- Terraform core workflow — init, plan, apply, destroy
- State file mechanics and drift detection
- S3-compatible provider configuration against MinIO
- Multi-environment isolation via Terraform workspaces
- `force_destroy`, `prevent_destroy`, `depends_on` semantics
- Programmatic S3 uploads via Python boto3
- Docker Compose multi-service orchestration with healthchecks

## .gitignore
```
.env
.terraform/
*.tfstate
*.tfstate.backup
terraform.tfstate.d/
.terraform.lock.hcl
```