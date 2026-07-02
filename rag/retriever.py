from pathlib import Path

import chromadb
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction

BASE_DIR = Path(__file__).parent
DB_DIR = BASE_DIR / "chroma_db"

embedding_function = SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

client = chromadb.PersistentClient(path=str(DB_DIR))

collection = client.get_collection(
    name="video_pipeline",
    embedding_function=embedding_function,
)


class Retriever:

    def search(
        self,
        query: str,
        top_k: int = 3,
    ):

        results = collection.query(
            query_texts=[query],
            n_results=top_k,
        )

        return results["documents"][0]