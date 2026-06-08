# from langchain_ollama import ChatOllama
from langchain_ollama import ChatOllama, OllamaEmbeddings
from app.config import LLM_MODEL
from app.rag.retriever import retriever

llm = ChatOllama(model=LLM_MODEL, temperature=0)
embeddings = OllamaEmbeddings(model=LLM_MODEL)

def ask(question: str):

    print("\n==============================")
    print("🔵 USER QUESTION:", question)

    # 1. Retrieve docs
    docs = retriever.invoke(question)

    print(f"🟡 Retrieved {len(docs)} documents")

    for i, d in enumerate(docs):
        print(f"\n--- DOC {i+1} ---")
        print("WCAG ID:", d.metadata.get("wcag_id"))
        print("TITLE:", d.metadata.get("title"))
        print("CONTENT PREVIEW:", d.page_content[:200])

    # 2. Build context
    context = "\n\n".join([
        f"{d.metadata.get('wcag_id','')} {d.metadata.get('title','')}\n{d.page_content}"
        for d in docs
    ])

    # 3. Prompt
    prompt = f"""
You are a WCAG 2.2 expert.

Rules:
- Use only the information in the provided context.
- If the question asks about a specific WCAG success criterion, return only the exact criterion number, title, and requirement text from the context.
- Do not paraphrase, summarize, or infer anything beyond the context.
- If the exact criterion is not present in the context, reply exactly: Not specified in WCAG 2.2.
- Do not add any explanation, commentary, or filler.
- Do not include any statements about what the user should do next.

Context:
{context}

Question:
{question}
"""

    print("\n🟣 FINAL PROMPT SENT TO LLM:\n")
    print(prompt[:1000])  # prevent terminal overflow

    # 4. Call LLM
    response = llm.invoke(prompt)

    print("\n🟢 LLM RAW RESPONSE:\n")
    print(response.content)

    sources = [d.metadata for d in docs]

    print("\n==============================\n")

    return response.content, sources