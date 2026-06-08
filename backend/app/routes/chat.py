from fastapi import APIRouter, HTTPException
from app.models.schemas import ChatRequest
from app.rag.rag_engine import ask

router = APIRouter()

@router.post("/chat")
def chat(req: ChatRequest):
    try:
        answer, sources = ask(req.question)
    except Exception as exc:
        print("Backend error:", exc)
        raise HTTPException(
            status_code=500,
            detail=(
                "Backend error while processing the question. "
                "Check your Ollama models and ensure the embedding and LLM models are installed. "
                f"Error: {exc}"
            ),
        )

    return {"answer": answer, "sources": sources}