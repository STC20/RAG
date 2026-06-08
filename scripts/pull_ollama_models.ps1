# Pull required Ollama models for WCAG AI Assistant
Write-Host "Pulling Ollama models..."
ollama pull nomic-embed-text
ollama pull llama3:latest
Write-Host "Ollama model pull complete."
