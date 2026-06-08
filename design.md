wcag-ai-assistant/
│
├── backend/
│ │
│ ├── app/
│ │ │
│ │ ├── main.py # FastAPI entrypoint
│ │ │
│ │ ├── config.py # models + paths config
│ │ │
│ │ ├── models/
│ │ │ └── schemas.py # request/response models
│ │ │
│ │ ├── routes/
│ │ │ └── chat.py # /chat API endpoint
│ │ │
│ │ ├── rag/
│ │ │ ├── rag_engine.py # prompt + LLM orchestration
│ │ │ └── retriever.py # ChromaDB retrieval layer
│ │ │
│ │ ├── ingestion/
│ │ │ ├── wcag_parser.py # WCAG section extractor (1.4.3 etc.)
│ │ │ ├── sitemap_crawler.py # WCAG link discovery crawler
│ │ │ ├── ingest.py # builds vector DB
│ │ │ └── loader.py # HTML/text cleaning utils
│ │ │
│ │ └── db/
│ │ └── chroma_db/ # persisted vector database
│ │
│ ├── requirements.txt # Python dependencies
│ └── Dockerfile # backend container
│
│
├── frontend/
│ │
│ └── wcag-ui/
│ │
│ ├── app/
│ │ └── page.tsx # chat UI (React/Next.js)
│ │
│ ├── components/ # (optional UI components)
│ │ ├── ChatBox.tsx
│ │ ├── MessageBubble.tsx
│ │ └── Sidebar.tsx
│ │
│ ├── lib/
│ │ ├── api.ts # backend API calls
│ │ └── stream.ts # streaming helper (future upgrade)
│ │
│ ├── public/
│ ├── package.json
│ └── next.config.js
│
│
├── scripts/
│ ├── build_index.py # builds WCAG vector DB
│ ├── test_query.py # CLI test for RAG
│ ├── run_crawler.py # optional sitemap crawler runner
│ └── reset_db.py # clears chroma DB (optional)
│
│
├── data/
│ ├── raw_wcag/ # scraped HTML/text
│ ├── processed/ # cleaned chunks
│ └── logs/ # ingestion logs
│
│
├── docker/
│ └── docker-compose.yml # full stack orchestration
│
│
├── .env # env variables (model names etc.)
├── README.md # project documentation
└── .gitignore

---

wcag-ai-assistant/
│
├── backend/ # 🧠 AI + API server (FastAPI + RAG system)
│ │
│ ├── app/
│ │ │
│ │ ├── main.py # 🚀 Entry point of backend API
│ │ │ # Starts FastAPI server and connects all routes
│ │ │
│ │ ├── config.py # ⚙️ Central configuration file
│ │ │ # Stores model names (Ollama), DB paths, WCAG URL
│ │ │
│ │ ├── models/
│ │ │ └── schemas.py # 📦 Defines request/response data structures
│ │ │ # Example: ChatRequest (user question format)
│ │ │
│ │ ├── routes/
│ │ │ └── chat.py # 🌐 API endpoint (/chat)
│ │ │ # Receives user questions and returns AI answers
│ │ │
│ │ ├── rag/
│ │ │ ├── rag_engine.py # 🧠 Core AI brain
│ │ │ │ # Combines retrieval + prompt + LLM (Ollama)
│ │ │ │ # Produces final WCAG answer
│ │ │ │
│ │ │ └── retriever.py # 🔎 Vector search layer (ChromaDB)
│ │ │ # Finds most relevant WCAG chunks for a question
│ │ │
│ │ ├── ingestion/
│ │ │ │
│ │ │ ├── wcag_parser.py # 📄 Extracts WCAG 2.2 sections (e.g., 1.4.3)
│ │ │ │ # Breaks official spec into structured chunks
│ │ │ │
│ │ │ ├── sitemap_crawler.py # 🕷️ Crawls WCAG website links
│ │ │ │ # Used to discover all documentation pages
│ │ │ │
│ │ │ ├── ingest.py # 🧩 Builds vector database
│ │ │ │ # Converts WCAG text → embeddings → ChromaDB
│ │ │ │
│ │ │ └── loader.py # 🧹 Cleans raw HTML/text
│ │ │ # Removes scripts/styles and extracts readable text
│ │ │
│ │ └── db/
│ │ └── chroma_db/ # 🗄️ Persistent vector database storage
│ │ # Stores embeddings for semantic search
│ │
│ ├── requirements.txt # 📦 Python dependencies (FastAPI, LangChain, etc.)
│ └── Dockerfile # 🐳 Backend container definition (deployment ready)
│
│
├── frontend/
│ │
│ └── wcag-ui/ # 🌐 Web UI (Next.js React app)
│ │
│ ├── app/
│ │ └── page.tsx # 💬 Main chat UI page
│ │ # User types question → sees AI response
│ │
│ ├── components/ # 🧩 Reusable UI components (optional but scalable)
│ │ ├── ChatBox.tsx # Chat input + message container
│ │ ├── MessageBubble.tsx # UI for user/assistant messages
│ │ └── Sidebar.tsx # Side panel (future: WCAG sections nav)
│ │
│ ├── lib/
│ │ ├── api.ts # 🔌 Handles API calls to FastAPI backend
│ │ │ # Sends user question → receives answer
│ │ │
│ │ └── stream.ts # ⚡ Streaming helper (future upgrade)
│ │ # Enables ChatGPT-like token streaming
│ │
│ ├── public/ # 📁 Static assets (icons, images, etc.)
│ ├── package.json # 📦 Frontend dependencies (React/Next.js)
│ └── next.config.js # ⚙️ Next.js configuration
│
│
├── scripts/ # 🛠️ Developer utilities (manual tools)
│ │
│ ├── build_index.py # 🧠 Builds WCAG vector database from scratch
│ │ # Runs ingestion pipeline
│ │
│ ├── test_query.py # 🧪 CLI testing for RAG system
│ │ # Lets you test questions without UI
│ │
│ ├── run_crawler.py # 🕷️ Runs WCAG sitemap crawler manually
│ │ # Useful for updating knowledge base
│ │
│ └── reset_db.py # 🧹 Deletes ChromaDB (fresh rebuild tool)
│
│
├── data/ # 📊 Data storage layer
│ │
│ ├── raw_wcag/ # 🌐 Raw scraped WCAG HTML/text
│ ├── processed/ # ✂️ Cleaned + chunked text before embeddings
│ └── logs/ # 🪵 Logs from ingestion/crawling/debugging
│
│
├── docker/
│ └── docker-compose.yml # 🐳 Runs full system (backend + future services)
│
│
├── .env # 🔐 Environment variables (model names, paths)
├── README.md # 📘 Project documentation
└── .gitignore # 🚫 Files ignored by git (venv, db, logs)

---

        🌐 FRONTEND (React UI)
                ↓
        🌐 API CALL (FastAPI)
                ↓
        🧠 RAG ENGINE (retrieval + prompt)
                ↓
        🔎 VECTOR DB (Chroma embeddings)
                ↓
        📄 WCAG DOCUMENTS (ingested knowledge)
                ↓
        🤖 OLLAMA LLM (llama3.1)
                ↓
        💬 ANSWER WITH WCAG SECTIONS
