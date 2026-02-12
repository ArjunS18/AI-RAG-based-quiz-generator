def retrieve_context(vector_store, embedder, query, top_k=5):
    query_embedding = embedder.embed(query)
    return vector_store.search(query_embedding, top_k)
