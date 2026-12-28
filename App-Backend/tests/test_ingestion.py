from dotenv import load_dotenv


from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parents[1]
from shero_backend.rag.ingestion.faq_loader import load_faq
from shero_backend.rag.ingestion.preprocessing import preprocess_faq
from shero_backend.rag.ingestion.chunking import chunk_faq
from shero_backend.rag.ingestion.embeddings import generate_embeddings
from shero_backend.rag.ingestion.vector_store import upsert_chunks


load_dotenv()

FAQ_CSV = BACKEND_DIR / "data" / "knowledge_base" / "faq.csv"


def test_ingestion():

    print("STEP 1: Loading FAQ data...")
    df = load_faq(FAQ_CSV)
    print("Loaded rows:", len(df))

    print("STEP 2: Preprocessing...")
    df = preprocess_faq(df)
    print("Columns after preprocessing:", df.columns.tolist())
    print("Cleaned rows:", len(df))

    print("STEP 3: Chunking...")
    chunks = chunk_faq(df)
    print("Generated chunks:", len(chunks))

    if not chunks:
        raise ValueError("No chunks generated.")

    print("First chunk:", chunks[0])

    print("STEP 4: Generating Gemini embeddings...")
    vectors = generate_embeddings(chunks)
    print("Generated vectors:", len(vectors))

    print("STEP 5: Upserting into ChromaDB...")
    result = upsert_chunks(chunks, vectors)

    print("ChromaDB result:", result)

    print("INGESTION TEST COMPLETED!")


if __name__ == "__main__":
    test_ingestion()