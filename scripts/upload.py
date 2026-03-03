import boto3
import os
import sys
from pathlib import Path


def get_client():
    return boto3.client(
        "s3",
        endpoint_url=os.getenv("MINIO_ENDPOINT", "http://localhost:9000"),
        aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID", "admin"),
        aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY", "password123"),
        config=boto3.session.Config(signature_version="s3v4"),
    )


def upload(bucket: str, path: str):
    client = get_client()
    file = Path(path)
    client.upload_file(str(file), bucket, file.name)
    print(f"uploaded {file.name} → {bucket}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("usage: upload.py <bucket> <file>")
        sys.exit(1)
    upload(sys.argv[1], sys.argv[2])