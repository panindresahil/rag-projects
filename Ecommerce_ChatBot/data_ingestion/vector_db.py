from pathlib import Path
import uuid
import pandas as pd

# Vector DB
import chromadb
# from chromadb.utils import embedding_functions

BASE_DIR = Path(__file__).parent.parent
RESOURCES_DIR = BASE_DIR / "resources"
DB_DIR = BASE_DIR / "chroma_db"
COLLECTION_NAME = "faqs"

chroma_client = chromadb.PersistentClient(path=str(DB_DIR))

# ef = embedding_functions.SentenceTransformerEmbeddingFunction(
#     model_name="sentence-transformers/all-MiniLM-L6-v2"
# )

def get_collection(name):
    return chroma_client.get_or_create_collection(name=name)


def ingest_faq_data(file_path):
    yield "Ingesting FAQ Data into VectorDB..."
    
    df = pd.read_csv(file_path).dropna(subset=["question", "answer"]).drop_duplicates(subset="question", keep="last")

    get_collection(COLLECTION_NAME).upsert(
        documents=df["question"].tolist(),
        metadatas=[{"answer": a} for a in df["answer"]],
        ids=[str(uuid.uuid5(uuid.NAMESPACE_URL, q)) for q in df["question"]],
    )
    
    yield "FAQ Data Ingested..."