import os
import boto3
import json
import numpy as np
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())

EMBED_MODEL_ID = os.getenv("EMBED_MODEL_ID")
AWS_REGION = os.getenv("AWS_REGION")

client = boto3.client("bedrock-runtime", region_name=AWS_REGION)

def embed_text(text: str):
    body = json.dumps({"inputText": text})

    response = client.invoke_model(
        modelId=EMBED_MODEL_ID,
        body=body,
        contentType="application/json",
        accept="application/json"
    )
    #print("=============EMBED TEXT============")
    #print(response)

    result = json.loads(response["body"].read())
    return np.array(result["embedding"], dtype="float32")
