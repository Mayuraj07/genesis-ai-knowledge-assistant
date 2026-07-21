import os

import chromadb

from sentence_transformers import SentenceTransformer

from chunking import split_into_chunks

from config import (
    CHROMA_DB_PATH,
    COLLECTION_NAME,
    KNOWLEDGE_FOLDER,
    KNOWLEDGE_FILE,
    EMBEDDING_MODEL
)

print("=" * 60)
print("GENESIS Knowledge Ingestion Started")
print("=" * 60)

# -------------------------------------------------------
# STEP 1 : Locate Knowledge File
# -------------------------------------------------------

knowledge_path = os.path.join(
    KNOWLEDGE_FOLDER,
    KNOWLEDGE_FILE
)

print(f"Knowledge File : {knowledge_path}")

if not os.path.exists(knowledge_path):
    raise FileNotFoundError(
        f"{knowledge_path} not found."
    )

# -------------------------------------------------------
# STEP 2 : Read Knowledge File
# -------------------------------------------------------

with open(
    knowledge_path,
    "r",
    encoding="utf-8"
) as file:

    knowledge_text = file.read()

print("\nKnowledge Loaded Successfully")
print(f"Characters : {len(knowledge_text)}")

# -------------------------------------------------------
# STEP 3 : Split into Chunks
# -------------------------------------------------------

chunks = split_into_chunks(knowledge_text)

print(f"\nTotal Chunks : {len(chunks)}")

print("\nFirst Chunk")
print("-" * 60)
print(chunks[0])
print("-" * 60)

if len(chunks) > 1:

    print("\nSecond Chunk")
    print("-" * 60)
    print(chunks[1])
    print("-" * 60)

# -------------------------------------------------------
# STEP 4 : Load Embedding Model
# -------------------------------------------------------

print("\nLoading Embedding Model...")

embedding_model = SentenceTransformer(
    EMBEDDING_MODEL
)

print("Embedding Model Loaded Successfully")

# -------------------------------------------------------
# STEP 5 : Generate Embeddings
# -------------------------------------------------------

print("\nGenerating Embeddings...")

embeddings = embedding_model.encode(chunks)

print("Embeddings Generated Successfully")

print(f"\nTotal Embeddings : {len(embeddings)}")

print(f"Embedding Dimension : {len(embeddings[0])}")

print("\nFirst 10 Values of First Embedding")

print(embeddings[0][:10])

# -------------------------------------------------------
# STEP 6 : Preview
# -------------------------------------------------------

print("\nPreview")
print("-" * 60)

print(knowledge_text[:500])

print("-" * 60)

# -------------------------------------------------------
# STEP 7 : Create Chroma Client
# -------------------------------------------------------

print("\nConnecting to ChromaDB...")

client = chromadb.PersistentClient(
    path=CHROMA_DB_PATH
)

print("Connected Successfully")

# -------------------------------------------------------
# STEP 8 : Create Collection
# -------------------------------------------------------

collection = client.get_or_create_collection(
    name=COLLECTION_NAME
)

print(f"\nCollection Ready : {COLLECTION_NAME}")

# -------------------------------------------------------
# STEP 9 : Store Chunks
# -------------------------------------------------------

collection.add(

    documents=chunks,

    embeddings=embeddings.tolist(),

    ids=[
        f"chunk_{i}"
        for i in range(len(chunks))
    ]

)

print(f"\nStored {len(chunks)} chunk(s) inside ChromaDB.")