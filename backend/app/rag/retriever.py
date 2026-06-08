# backend/app/rag/retriever.py

from app.config import EMBED_MODEL, CHROMA_SETTINGS
from langchain_ollama import OllamaEmbeddings          # embeddings from langchain-ollama
from langchain_chroma import Chroma                     # vector store from langchain-chroma

# Create Ollama embeddings using the Nomic model
embeddings = OllamaEmbeddings(model=EMBED_MODEL)  # "nomic-embed-text"

# Load or initialize Chroma vector store
db = Chroma(
    persist_directory=CHROMA_SETTINGS["persist_directory"],
    embedding_function=embeddings,
    collection_name=CHROMA_SETTINGS.get("collection_name", "default_collection"),
)

# Create a retriever from the vector store
retriever = db.as_retriever()