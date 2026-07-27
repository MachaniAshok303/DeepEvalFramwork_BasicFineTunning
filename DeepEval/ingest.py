import os
import shutil
import git
import chromadb
from chromadb.utils import embedding_functions
import tiktoken
from config import (
    REPO_URL, REPO_CLONE_DIR, CHROMA_DB_DIR, COLLECTION_NAME,
    EMBED_MODEL, OLLAMA_HOST, INCLUDE_EXTENSIONS, EXCLUDE_DIRS
)

def clone_or_update_repo():
    if os.path.exists(REPO_CLONE_DIR):
        print(f"[*] Repository directory exists: {REPO_CLONE_DIR}")
        return
    
    print(f"[*] Cloning repository from {REPO_URL}...")
    git.Repo.clone_from(REPO_URL, REPO_CLONE_DIR)
    print(f"[+] Repository successfully cloned to {REPO_CLONE_DIR}")

def chunk_text(text, chunk_size=500, overlap=50):
    """Chunk text using tiktoken or simple line splitting."""
    try:
        enc = tiktoken.get_encoding("cl100k_base")
        tokens = enc.encode(text)
        chunks = []
        for i in range(0, len(tokens), chunk_size - overlap):
            chunk_tokens = tokens[i : i + chunk_size]
            chunks.append(enc.decode(chunk_tokens))
        return chunks
    except Exception:
        lines = text.splitlines()
        chunks = []
        current_chunk = []
        current_len = 0
        for line in lines:
            current_chunk.append(line)
            current_len += len(line)
            if current_len >= 1500:
                chunks.append("\n".join(current_chunk))
                current_chunk = []
                current_len = 0
        if current_chunk:
            chunks.append("\n".join(current_chunk))
        return chunks

class OllamaEmbeddingFunction(chromadb.EmbeddingFunction):
    def __init__(self, model_name=EMBED_MODEL, url=OLLAMA_HOST):
        self.model_name = model_name
        self.url = url
        import ollama
        self.client = ollama.Client(host=url)

    def __call__(self, input: chromadb.Documents) -> chromadb.Embeddings:
        embeddings = []
        for doc in input:
            res = self.client.embeddings(model=self.model_name, prompt=doc)
            embeddings.append(res["embedding"])
        return embeddings

def get_embedding_function():
    """Test if Ollama is running, else return ChromaDB default ONNX embedding."""
    try:
        import ollama
        client = ollama.Client(host=OLLAMA_HOST)
        # Test ping / list
        client.list()
        print(f"[*] Connected to Ollama at {OLLAMA_HOST}. Using '{EMBED_MODEL}' embedding.")
        return OllamaEmbeddingFunction(model_name=EMBED_MODEL, url=OLLAMA_HOST)
    except Exception:
        print("[!] Ollama is not running. Using default local ONNX embedding (all-MiniLM-L6-v2)...")
        return embedding_functions.DefaultEmbeddingFunction()

def build_knowledge_base():
    clone_or_update_repo()

    print("[*] Initializing ChromaDB Persistent Client...")
    client = chromadb.PersistentClient(path=CHROMA_DB_DIR)
    
    embedding_fn = get_embedding_function()

    try:
        client.delete_collection(COLLECTION_NAME)
    except Exception:
        pass

    collection = client.create_collection(
        name=COLLECTION_NAME,
        embedding_function=embedding_fn
    )

    documents = []
    metadatas = []
    ids = []
    chunk_counter = 0

    print("[*] Scanning repository files...")
    for root, dirs, files in os.walk(REPO_CLONE_DIR):
        dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]

        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in INCLUDE_EXTENSIONS:
                file_path = os.path.join(root, file)
                rel_path = os.path.relpath(file_path, REPO_CLONE_DIR)

                try:
                    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                        content = f.read()

                    if not content.strip():
                        continue

                    chunks = chunk_text(content)
                    for idx, chunk in enumerate(chunks):
                        chunk_id = f"{rel_path}_chunk_{idx}"
                        documents.append(chunk)
                        metadatas.append({
                            "source": rel_path,
                            "chunk_index": idx,
                            "filename": file
                        })
                        ids.append(chunk_id)
                        chunk_counter += 1

                except Exception as e:
                    print(f"  [!] Skipped {rel_path}: {e}")

    if documents:
        print(f"[*] Adding {len(documents)} document chunks into ChromaDB persistent database...")
        batch_size = 100
        for i in range(0, len(documents), batch_size):
            collection.add(
                documents=documents[i:i+batch_size],
                metadatas=metadatas[i:i+batch_size],
                ids=ids[i:i+batch_size]
            )

    print(f"\n[+] Successfully indexed {chunk_counter} chunks from '{REPO_URL}' into '{COLLECTION_NAME}'.")

if __name__ == "__main__":
    build_knowledge_base()
