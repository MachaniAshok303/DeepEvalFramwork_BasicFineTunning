import os
import sys
import chromadb
import ollama
from config import (
    CHROMA_DB_DIR, COLLECTION_NAME, LLM_MODEL, EMBED_MODEL, OLLAMA_HOST
)

# Ensure UTF-8 output on Windows terminal
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

def get_active_model(ollama_client):
    """Return configured model or first available model in Ollama."""
    try:
        models = ollama_client.list().get("models", [])
        model_names = [m.model for m in models if hasattr(m, "model")]
        if LLM_MODEL in model_names:
            return LLM_MODEL
        if model_names:
            print(f"[*] Configured model '{LLM_MODEL}' not found. Auto-selecting installed model '{model_names[0]}'.")
            return model_names[0]
    except Exception:
        pass
    return LLM_MODEL

def ask_question(query, collection, ollama_client):
    model_name = get_active_model(ollama_client)
    print(f"\nQuestion: {query}")
    print("\n[*] Searching repository knowledge base...")
    try:
        results = collection.query(query_texts=[query], n_results=4)
        docs = results.get("documents", [[]])[0]
        metas = results.get("metadatas", [[]])[0]

        if not docs:
            print("No relevant code snippets found in repository.\n")
            return

        context_str = ""
        sources = set()
        for doc, meta in zip(docs, metas):
            src = meta.get("source", "unknown")
            sources.add(src)
            context_str += f"\n--- File: {src} ---\n{doc}\n"

        system_prompt = (
            "You are an expert AI assistant for the Advance-Playwright-Framework repository.\n"
            "Answer the user's question accurately and concisely using ONLY the provided code context from the repository.\n"
            "Explain how the requested module or component works step-by-step.\n\n"
            f"Context from Repository:\n{context_str}"
        )

        print(f"[*] Generating answer using Ollama model ({model_name})...\n")
        
        try:
            response = ollama_client.chat(
                model=model_name,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": query}
                ],
                stream=False
            )

            answer = response.get("message", {}).get("content", "")
            print("Assistant:\n")
            print(answer)
            print("\n")
            print(f"[Sources: {', '.join(sources)}]\n")
        
        except Exception as ollama_err:
            print(f"\n[!] Could not connect to Ollama model ({model_name}): {ollama_err}\n")
            print("Retrieved Relevant Code Snippets from Repository:")
            print(context_str.encode('ascii', errors='replace').decode('ascii'))

    except Exception as e:
        print(f"\n[!] Error querying assistant: {e}\n")

def main():
    if not os.path.exists(CHROMA_DB_DIR):
        print("[!] Knowledge base not found. Please run 'python ingest.py' first.")
        return

    print(f"[*] Connecting to ChromaDB database at {CHROMA_DB_DIR}...")
    client = chromadb.PersistentClient(path=CHROMA_DB_DIR)

    try:
        collection = client.get_collection(name=COLLECTION_NAME)
    except Exception as e:
        print(f"[!] Error loading collection: {e}")
        return

    ollama_client = ollama.Client(host=OLLAMA_HOST)

    # Check if a question was passed via command line arguments
    if len(sys.argv) > 1:
        query = " ".join(sys.argv[1:]).strip()
        ask_question(query, collection, ollama_client)
        return

    model_name = get_active_model(ollama_client)
    print("\n" + "="*60)
    print(f" Local AI Assistant for Advance-Playwright-Framework")
    print(f" Model: {model_name}")
    print(" Type your questions below. Type 'exit' or 'quit' to stop.")
    print("="*60 + "\n")

    while True:
        try:
            query = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break

        if not query:
            continue
        if query.lower() in ("exit", "quit"):
            print("Goodbye!")
            break

        ask_question(query, collection, ollama_client)

if __name__ == "__main__":
    main()
