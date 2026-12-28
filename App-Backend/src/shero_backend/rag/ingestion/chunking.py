from langchain_text_splitters import RecursiveCharacterTextSplitter

from shero_backend.config.rag_config import (
    CHUNK_SIZE,
    CHUNK_OVERLAP
)
def chunk_faq(df):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    )

    chunks = []

    for _, row in df.iterrows():
        text = row["question"] + "\n" + row["answer"]

        for chunk in splitter.split_text(text):
            chunks.append({
                "faq_id": str(row["faq_id"]),
                "text": chunk,
                "question": row["question"],
                "answer": row["answer"]
            })


    return chunks
