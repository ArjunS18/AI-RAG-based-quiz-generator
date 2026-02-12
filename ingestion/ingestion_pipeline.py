from ingestion.s3_loader import download_file
from ingestion.parser.parser_factory import get_parser
from ingestion.chunker import chunk_text
from ingestion.bedrock_embedder import embed_text

def ingest_file(bucket, key, vector_store):
    file_bytes = download_file(bucket, key)
    parser = get_parser(key)

    text = parser.parse(file_bytes)
    chunks = chunk_text(text)

    for chunk in chunks:
        vector = embed_text(chunk)
        vector_store.add(vector, chunk, key)
