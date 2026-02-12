import os
import boto3
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())

AWS_REGION = os.getenv("AWS_REGION")

s3 = boto3.client("s3", region_name=AWS_REGION)

def upload_file(file_obj, bucket, key):
    s3.upload_fileobj(file_obj, bucket, key)

def download_file(bucket, key):
    response = s3.get_object(Bucket=bucket, Key=key)
    return response["Body"].read()
