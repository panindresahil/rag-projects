from dotenv import load_dotenv
import trafilatura
from uuid import uuid4
from pathlib import Path
import streamlit as st
from prompt import PROMPT

# LLM
from langchain_groq import ChatGroq
# Splitter, Chunkers
from langchain_text_splitters import RecursiveCharacterTextSplitter
# Vector Store
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from chromadb.utils.embedding_functions import DefaultEmbeddingFunction
# O/P Parser
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

CHUNK_SIZE = 1500
CHUNK_OVERLAP = 200
MIN_CHUNK_LEN = 100
COLLECTION_NAME = "real_estate"
VECTORSTORE_DIR = Path(__file__).parent / "resources/vectorstore"
GENERATIVE_MODEL = "openai/gpt-oss-20b"

class ChromaONNXEmbeddings(Embeddings):
    """all-MiniLM-L6-v2 via onnxruntime. No torch, no pyarrow."""

    def __init__(self):
        self._ef = DefaultEmbeddingFunction()

    def embed_documents(self, texts):
        return [[float(x) for x in v] for v in self._ef(texts)]

    def embed_query(self, text):
        return self.embed_documents([text])[0]


@st.cache_resource(show_spinner="Loading models...")
def get_components():
    llm = ChatGroq(model=GENERATIVE_MODEL, temperature=0.2, max_tokens=500)
    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        persist_directory=str(VECTORSTORE_DIR),
        embedding_function=ChromaONNXEmbeddings(),
    )
    return llm, vector_store


def load_clean_urls(urls):
    docs = []
    for url in urls:
        html = trafilatura.fetch_url(url)
        if not html:
            print(f"[warn] could not fetch: {url}")
            continue
        text = trafilatura.extract(html, include_comments=False)
        if not text:
            print(f"[warn] no article text extracted: {url}")
            continue
        docs.append(Document(page_content=text, metadata={"source": url}))
    return docs


def process_urls(urls):
    
    yield "Initializing Components..."
    
    _, vector_store = get_components()
    vector_store.reset_collection()
    
    yield "Components Inialized"

    yield "Loading Data...."
    
    data = load_clean_urls(urls)
    if not data:
        raise ValueError("No content could be loaded from the given URLs.")

    yield "Data Loaded..."
    
    
    yield "Split Content into chunks..."
    
    splitter = RecursiveCharacterTextSplitter(
        separators=["\n\n", "\n", ". ", " ", ""],
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
    )
    
    docs = [d for d in splitter.split_documents(data) if len(d.page_content) >= MIN_CHUNK_LEN]

    yield "Adding Chunks to Vector Database..."

    vector_store.add_documents(documents=docs, ids=[str(uuid4()) for _ in docs])
    yield f"Stored {len(docs)} chunks."

def generate_answer(query):
    llm, vector_store = get_components()

    docs = vector_store.as_retriever(search_kwargs={"k": 4}).invoke(query)
    print(docs)
    context = "\n\n".join(
        f"[Source: {d.metadata.get('source', '')}]\n{d.page_content}" for d in docs
    )

    chain = PROMPT | llm | StrOutputParser()
    answer = chain.invoke({"context": context, "question": query})

    sources = "\n".join(sorted({d.metadata.get("source", "") for d in docs}))
    return answer, sources
    
     
if __name__ == "__main__":
    urls = ["https://www.cnbc.com/2026/11/04/gold-silver-platinum-dollar-midterms.html","https://www.cnbc.com/2026/12/05/jensen-huang-dc-hearings-china-open-weight-ai-models.html"]
    
    for status in process_urls(urls):
        print(status)
    
    answer, sources = generate_answer("What are the recent scenarios in Gold and Silver ?")
    print(f"Answer: {answer}")
    print(f"Sources: {sources}")
    
    