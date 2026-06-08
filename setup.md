# 1. Create project folder

mkdir wcag-ai-assistant
cd wcag-ai-assistant

# Create virtual environment

python -m venv venv

# Activate it (CMD)

venv\Scripts\activate.bat

# Run

cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1

# If PowerShell blocks it, run this once:

Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Install dependency

pip install fastapi uvicorn chromadb langchain langchain-community ollama requests beautifulsoup4 pydantic

# Rag

pip install fastapi uvicorn pydantic python-dotenv

# Run backend

python -m uvicorn app.main:app --reload

## Frontend setup

mkdir frontend
cd frontend

npx create-next-app@latest wcag-ui

✅ Step 1 — Start Ollama
ollama serve
✅ Step 2 — Build knowledge base
cd backend
python ../scripts/build_index.py
✅ Step 3 — Start backend
uvicorn app.main:app --reload
✅ Step 4 — Start frontend
cd frontend/wcag-ui
npm run dev

# LangChain latest version installation

pip install -U langchain langchain-community langchain-core
pip install ollama
pip install -r requirements.txt
pip install langchain-ollama langchain-chroma

# Pull required Ollama models

# Windows PowerShell

.\scripts\pull_ollama_models.ps1 // from root directory
.\scripts\pull_ollama_models.ps1

# Run backend

cd backend
.\venv\Scripts\Activate.ps1
python -m uvicorn app.main:app --reload
