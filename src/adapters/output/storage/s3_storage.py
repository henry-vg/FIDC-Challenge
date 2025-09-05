from __future__ import annotations
import boto3
from botocore.client import Config as BotoConfig
from src.core.ports.output.storage_port import StoragePort


class S3Storage(StoragePort):
    def __init__(self, *, endpoint_url: str, access_key: str, secret_key: str, bucket: str, region: str = "us-east-1", path_style: bool = True) -> None:
        self.bucket = bucket
        self.client = boto3.client(
            "s3",
            endpoint_url=endpoint_url,
            aws_access_key_id=access_key,
            aws_secret_access_key=secret_key,
            region_name=region,
            config=BotoConfig(
                s3={"addressing_style": "path" if path_style else "virtual"})
        )

    def put(self, key: str, content: bytes, content_type: str = "application/json") -> str:
        self.client.put_object(
            Bucket=self.bucket,
            Key=key,
            Body=content,
            ContentType=content_type,
        )
        return f"s3://{self.bucket}/{key}"
