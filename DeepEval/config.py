import os

# Repository Settings
REPO_URL = "https://github.com/MachaniAshok303/Advance-Playwright-Framework.git"
REPO_CLONE_DIR = "./_repo_clone"
CHROMA_DB_DIR = "./chroma_db"
COLLECTION_NAME = "playwright_framework_repo"

# Ollama Models
LLM_MODEL = "gemma4:12b"         # Available model in Ollama (or "ministral", "qwen2.5", etc.)
EMBED_MODEL = "nomic-embed-text" # Embedding model for repository code chunks
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")

# File filtering for indexing
INCLUDE_EXTENSIONS = {
    ".py", ".js", ".ts", ".jsx", ".tsx", ".json", ".md", ".yml", ".yaml", 
    ".txt", ".sh", ".ps1", ".html", ".css", ".xml", ".ini", ".cfg", ".env.example"
}
EXCLUDE_DIRS = {
    ".git", "__pycache__", "venv", ".venv", "node_modules", "chroma_db", 
    "_repo_clone", "dist", "build", ".pytest_cache"
}
