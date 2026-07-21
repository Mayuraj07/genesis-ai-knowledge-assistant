import chromadb

from sentence_transformers import SentenceTransformer

from config import (
    CHROMA_DB_PATH,
    COLLECTION_NAME,
    EMBEDDING_MODEL
)

# Load embedding model once
embedding_model = SentenceTransformer(
    EMBEDDING_MODEL
)

# Connect to Chroma
client = chromadb.PersistentClient(
    path=CHROMA_DB_PATH
)

collection = client.get_collection(
    COLLECTION_NAME
)


def retrieve_documents(
    question,
    top_k=5
):

    question_embedding = embedding_model.encode(
        question
    )

    results = collection.query(

        query_embeddings=[
            question_embedding.tolist()
        ],

        n_results=top_k

    )

    return results