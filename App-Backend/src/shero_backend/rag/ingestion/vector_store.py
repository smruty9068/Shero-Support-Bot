import chromadb
from collections import defaultdict

from shero_backend.config.paths import CHROMA_DIR
from shero_backend.config.rag_config import COLLECTION_NAME


def upsert_chunks(chunks, embeddings):
    """Insert or update FAQ chunks in ChromaDB."""

    if len(chunks) != len(embeddings):
        raise ValueError("Chunks and embeddings count must match.")

    client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=None,
        configuration={"hnsw": {"space": "cosine"}}
    )

    counts = defaultdict(int)
    ids, documents, metadatas = [], [], []

    for chunk in chunks:
        faq_id = str(chunk["faq_id"])
        chunk_id = f"{faq_id}_chunk_{counts[faq_id]}"
        counts[faq_id] += 1

        ids.append(chunk_id)
        documents.append(chunk["text"])
        metadatas.append({
            "faq_id": faq_id,
            "question": chunk["question"],
            "answer": chunk["answer"]
        })

    if ids:
        collection.upsert(
            ids=ids,
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas
        )

    return {
        "collection": collection.name,
        "indexed": len(ids),
        "total": collection.count()
    }