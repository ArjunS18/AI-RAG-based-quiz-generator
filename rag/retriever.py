from ingestion.bedrock_embedder import embed_text

def retrieve(query, vector_store, k=3):
    query_vector = embed_text(query)
    return vector_store.search(query_vector, k)
