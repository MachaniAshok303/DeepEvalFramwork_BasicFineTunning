# DeepEval RAG Engine Subdirectory

This directory contains the executable core files for the **DeepEval Local RAG AI Assistant Framework**.

For full project documentation, architecture diagrams, and STLC optimization analysis, please refer to the root [README.md](../README.md).

---

## 📁 Files in this Subdirectory

- **[`config.py`](file:///c:/Users/amachani/DeepEval_Framework/DeepEval/config.py):** Central configuration file (Repo URL, Ollama LLM `gemma4:12b`, embedding model `nomic-embed-text`, ChromaDB settings).
- **[`ingest.py`](file:///c:/Users/amachani/DeepEval_Framework/DeepEval/ingest.py):** Ingestion script to clone, chunk with `tiktoken`, and index the repository into ChromaDB vectors.
- **[`ask.py`](file:///c:/Users/amachani/DeepEval_Framework/DeepEval/ask.py):** Command-line RAG assistant to query the codebase interactively or via CLI arguments.
- **[`Fine_Tune_Instructions.md`](file:///c:/Users/amachani/DeepEval_Framework/DeepEval/Fine_Tune_Instructions.md):** Step-by-step setup guide for local model setup.
- **[`SETUP_GUIDE_FINETUNE_QWEN2.5.pdf`](file:///c:/Users/amachani/DeepEval_Framework/DeepEval/SETUP_GUIDE_FINETUNE_QWEN2.5.pdf):** Visual setup guide reference document.
- **[`DeepEval_Local_RAG_Setup_and_Architecture_Guide.md`](file:///c:/Users/amachani/DeepEval_Framework/DeepEval/DeepEval_Local_RAG_Setup_and_Architecture_Guide.md):** In-depth technical architecture and STLC QA optimization guide.
- **[`DeepEval_Local_RAG_Setup_and_Architecture_Guide.docx`](file:///c:/Users/amachani/DeepEval_Framework/DeepEval/DeepEval_Local_RAG_Setup_and_Architecture_Guide.docx):** Formatted Word document edition of the architecture guide.
- **[`Today_Chat_History_DeepEval_Session.docx`](file:///c:/Users/amachani/DeepEval_Framework/DeepEval/Today_Chat_History_DeepEval_Session.docx):** Exported Word document containing full conversation transcript logs.

---

## 💻 Quick Commands

```powershell
# Activate Virtual Environment
.\venv\Scripts\Activate.ps1

# Index target repository
python ingest.py

# Query AI Assistant
python ask.py "How does LoginModule work"
```
