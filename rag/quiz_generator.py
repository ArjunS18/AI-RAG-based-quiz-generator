import os
import boto3
import json
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())

LLM_MODEL_ID = os.getenv("LLM_MODEL_ID")
AWS_REGION = os.getenv("AWS_REGION")

client = boto3.client("bedrock-runtime", region_name=AWS_REGION)

def generate_quiz(context_chunks):
    formatted_context = ""
    for chunk in context_chunks:
        formatted_context += f"""
    Source File: {chunk['source_file']}
    Content:
    {chunk['text']}
    ---
    """

    prompt = f"""
    You are an AWS certification quiz generator.

    Using ONLY the provided context, generate 5 multiple-choice questions.

    Return STRICT JSON in this format:

    {{
      "questions": [
        {{
          "question": "...",
          "options": {{
            "A": "...",
            "B": "...",
            "C": "...",
            "D": "..."
          }},
          "correct_answer": "A",
          "explanation": "...",
          "source_chunk": "...",
          "source_file": "..."
        }}
      ]
    }}

    Context:
    {formatted_context}
    
    Output the response strictly in JSON format. Escape all special characters, do not include Markdown or HTML tags, and ensure the JSON is valid
    Only return plain text for source_chunk and explanation.
    """

    messages = [
        {"role": "user", "content": [{"text": prompt}]},
    ]

    model_response = client.converse(
        modelId=LLM_MODEL_ID,
        messages=messages
    )

    print(model_response)
    messages = model_response.get("output", {}).get("message", {}).get("content", [])
    if not messages:
        raise ValueError("No content returned from Bedrock converse API")

    # Concatenate all text chunks
    content = "".join([m.get("text", "") for m in messages])

    # Clean Markdown code fences
    content = content.strip()
    if content.startswith("```json"):
        content = content[len("```json"):].strip()
    if content.endswith("```"):
        content = content[:-3].strip()

    try:
        quiz_json = json.loads(content)
    except json.JSONDecodeError as e:
        raise ValueError(f"Failed to parse JSON from LLM: {e}\nRaw content:\n{content}")

    print("=================quiz json===============")
    print(quiz_json)

    return quiz_json
