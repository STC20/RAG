from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import OllamaEmbeddings
from app.ingestion.wcag_parser import extract_sections
from app.config import WCAG_DB_PATH, EMBED_MODEL

def build_index():

    sections = extract_sections()

    texts = []
    metas = []

    for s in sections:
        texts.append(f"{s['wcag_id']} {s['title']} {s['text']}")

        metas.append({
            "wcag_id": s["wcag_id"],
            "title": s["title"],
            "url": s["url"]
        })

    embeddings = OllamaEmbeddings(model=EMBED_MODEL)

    db = Chroma.from_texts(
        texts=texts,
        embedding=embeddings,
        metadatas=metas,
        persist_directory=WCAG_DB_PATH
    )

    db.persist()

    print("Index built successfully")