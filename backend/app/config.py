# backend/app/config.py

import os

# Path where the Chroma vector database will be persisted
WCAG_DB_PATH = "app/db/chroma_db"

# Embeddings model (Ollama / Nomic)
EMBED_MODEL = os.getenv("OLLAMA_EMBED_MODEL", "nomic-embed-text")

# LLM model for generating answers
LLM_MODEL = os.getenv("OLLAMA_LLM_MODEL", "llama3:latest")

# WCAG reference URL for crawling / ingestion
WCAG_URL = "https://www.w3.org/TR/WCAG22/"

# Optional ChromaDB settings
CHROMA_SETTINGS = {
    "collection_name": "wcag_sections",
    "persist_directory": WCAG_DB_PATH,
}