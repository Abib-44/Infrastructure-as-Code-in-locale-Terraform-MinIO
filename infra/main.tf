provider "aws" {
  region                      = "us-east-1"
  access_key                  = "admin"
  secret_key                  = "password123"
  skip_credentials_validation = true
  skip_metadata_api_check     = true
  skip_requesting_account_id  = true
  s3_use_path_style           = true

  endpoints {
    s3 = var.minio_endpoint
  }
}

resource "aws_s3_bucket" "raw" {
  bucket        = "${var.environment}-raw-data"
  force_destroy = true
}

resource "aws_s3_bucket" "processed" {
  bucket        = "${var.environment}-processed-data"
  force_destroy = true
}

resource "aws_s3_bucket_versioning" "raw" {
  bucket = aws_s3_bucket.raw.id

  versioning_configuration {
    status = "Enabled"
  }
}