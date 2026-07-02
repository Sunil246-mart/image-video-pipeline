from pathlib import Path

import chromadb
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction

BASE_DIR = Path(__file__).parent

STYLE_DIR = BASE_DIR / "style_guides"
REMOTION_DIR = BASE_DIR / "remotion_docs"
DB_DIR = BASE_DIR / "chroma_db"

embedding_function = SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

client = chromadb.PersistentClient(path=str(DB_DIR))

try:
    client.delete_collection("video_pipeline")
except Exception:
    pass

collection = client.create_collection(
    name="video_pipeline",
    embedding_function=embedding_function,
)


def load_documents(folder: Path):
    docs = []

    for file in sorted(folder.glob("*.txt")):
        docs.append(
            (
                file.stem,
                file.read_text(encoding="utf-8"),
            )
        )

    return docs


documents = []
documents.extend(load_documents(STYLE_DIR))
documents.extend(load_documents(REMOTION_DIR))

for doc_id, text in documents:
    collection.add(
        ids=[doc_id],
        documents=[text],
        metadatas=[{"source": doc_id}],
    )

print(f"\nIndexed {len(documents)} documents successfully.")