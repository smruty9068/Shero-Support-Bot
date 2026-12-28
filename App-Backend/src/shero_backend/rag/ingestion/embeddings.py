from google import genai

from shero_backend.config.env_loader import get_google_api_key
from shero_backend.config.rag_config import EMBEDDING_MODEL


client = genai.Client(
    api_key=get_google_api_key()
)


def generate_embeddings(chunks):
    embeddings = []

    for chunk in chunks:
        result = client.models.embed_content(
            model=EMBEDDING_MODEL,
            contents=chunk["text"]
        )

        embeddings.append(result.embeddings[0].values)

    return embeddings