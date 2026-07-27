# DeepEval & Local RAG AI Assistant: Setup, Architecture & STLC Optimization Guide

---

## 1. Executive Summary & Journey Overview

This document provides a complete, step-by-step guide detailing everything accomplished in this session. It is designed so that anyone—including **Functional Testers, QA Engineers, and Automation Leads**—can understand, replicate, and utilize a **Local RAG (Retrieval-Augmented Generation) AI Assistant** trained on a software repository ([Advance-Playwright-Framework](https://github.com/MachaniAshok303/Advance-Playwright-Framework.git)).

### What Was Accomplished Today:
1. **Environment Setup:** Initialized an isolated Python 3.11 Virtual Environment (`venv`) in `DeepEval`.
2. **Framework & Dependencies:** Installed `deepeval`, `requests`, `chromadb`, `ollama`, `gitpython`, and `tiktoken`.
3. **Knowledge Base Ingestion:** Built an automated ingestion engine (`ingest.py`) that cloned the target Playwright repository, parsed 399 code/documentation files into chunks, and indexed them into a local vector database (`ChromaDB`).
4. **Local LLM Integration:** Connected ChromaDB to a local **Ollama** LLM instance running `gemma4:12b` (and `ministral`).
5. **Interactive Assistant CLI:** Created `ask.py` to allow querying the repository either interactively or via single command-line execution.
6. **Validation:** Successfully answered complex architectural questions like *"How does the loginmodule work"* and *"How do I write a new test in this framework"*.

---

## 2. Tech Stack Requirements

To recreate this setup, your machine requires the following software components:

| Tool / Technology | Purpose | Minimum Version | Download Link / Reference |
| :--- | :--- | :--- | :--- |
| **Python** | Runtime environment for RAG scripts | 3.11+ | [Python Download](https://www.python.org/downloads/) |
| **Git** | Repository cloning & version control | 2.x+ | [Git Download](https://git-scm.com/downloads) |
| **Ollama** | Local LLM server engine | 0.3+ | [Ollama Download](https://ollama.com/download) |
| **ChromaDB** | Local persistent vector database | 1.5+ | [ChromaDB Docs](https://docs.trychroma.com/) |
| **DeepEval** | LLM evaluation framework | 4.1+ | [DeepEval Docs](https://docs.confident-ai.com/) |
| **Tiktoken** | OpenAI token counting & chunking | 0.13+ | [Tiktoken GitHub](https://github.com/openai/tiktoken) |
| **GitPython** | Python interface to Git repositories | 3.1+ | [GitPython Docs](https://gitpython.readthedocs.io/) |

---

## 3. Step-by-Step Recreation Guide (For Functional Testers)

Follow these steps in order to recreate the entire framework from scratch.

### Step 1: Open PowerShell / Terminal
Open Windows PowerShell or CMD and navigate to your working folder:
```powershell
cd c:\Users\amachani\DeepEval_Framework\DeepEval
```

### Step 2: Create Python Virtual Environment
Create a dedicated virtual environment named `venv`:
```powershell
py -3.11 -m venv venv
```

### Step 3: Activate the Virtual Environment
Activate the environment so that all installed tools are isolated:
```powershell
# PowerShell:
.\venv\Scripts\Activate.ps1

# Command Prompt (cmd):
.\venv\Scripts\activate.bat
```
*(You will see `(venv)` at the beginning of your command prompt).*

### Step 4: Install Required Packages
Install the DeepEval framework, vector database, and helper libraries:
```powershell
pip install deepeval requests chromadb ollama gitpython tiktoken "click<8.4.0"
```

### Step 5: Install & Start Ollama
1. Download and run the installer from [https://ollama.com/download](https://ollama.com/download).
2. Open a new terminal window and pull the desired LLM model:
   ```powershell
   ollama pull gemma4:12b
   # Optional smaller model:
   ollama pull ministral
   # Embedding model:
   ollama pull nomic-embed-text
   ```

### Step 6: Verify Configuration File (`config.py`)
Ensure `config.py` exists in your folder with the following settings:
```python
import os

REPO_URL = "https://github.com/MachaniAshok303/Advance-Playwright-Framework.git"
REPO_CLONE_DIR = "./_repo_clone"
CHROMA_DB_DIR = "./chroma_db"
COLLECTION_NAME = "playwright_framework_repo"

LLM_MODEL = "gemma4:12b"
EMBED_MODEL = "nomic-embed-text"
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")

INCLUDE_EXTENSIONS = {
    ".py", ".js", ".ts", ".jsx", ".tsx", ".json", ".md", ".yml", ".yaml", 
    ".txt", ".sh", ".ps1", ".html", ".css", ".xml", ".ini", ".cfg", ".env.example"
}
EXCLUDE_DIRS = {
    ".git", "__pycache__", "venv", ".venv", "node_modules", "chroma_db", 
    "_repo_clone", "dist", "build", ".pytest_cache"
}
```

### Step 7: Build the Repository Knowledge Base (`ingest.py`)
Run `ingest.py` to clone the target repository, divide files into token-based chunks, and store them in ChromaDB:
```powershell
python ingest.py
```
*Expected Output:* `[+] Successfully indexed 399 chunks from 'https://github.com/MachaniAshok303/Advance-Playwright-Framework.git' into 'playwright_framework_repo'.`

### Step 8: Ask Questions via Local AI (`ask.py`)
You can now query the assistant in two ways:

1. **Direct Single Command:**
   ```powershell
   python ask.py "How does the loginmodule work"
   ```
2. **Interactive Terminal Mode:**
   ```powershell
   python ask.py
   ```
   *(Type your questions at `You: `, and type `exit` to quit).*

---

## 4. System Architecture & Workflow Explanation

### What is Retrieval-Augmented Generation (RAG)?
Standard LLMs do not know about your private or custom codebase. **RAG** solves this without expensive model re-training by:
1. Converting your codebase into numerical vectors (Embeddings).
2. Storing them in a Vector Database (ChromaDB).
3. Searching for relevant code snippets whenever a user asks a question.
4. Feeding the retrieved snippets as context to a local LLM (Ollama `gemma4:12b`).

```mermaid
flowchart TD
    subgraph PHASE1["1. Ingestion Phase (ingest.py)"]
        A["GitHub Repository<br/>(Advance-Playwright-Framework)"] -->|Git Clone| B["Local Code Files<br/>(.ts, .json, .md, .yml)"]
        B -->|Tiktoken Splitting| C["399 Text Chunks<br/>(~500 tokens each)"]
        C -->|Vector Embedding| D[("ChromaDB Persistent Store<br/>(playwright_framework_repo)")]
    end

    subgraph PHASE2["2. Query Phase (ask.py)"]
        E["Tester / User Query<br/>'How does LoginModule work?'"] -->|Search Vector Match| D
        D -->|Top 4 Code Snippets| F["System Prompt Assembly<br/>(Context + Question)"]
        F -->|HTTP API Request| G["Local Ollama LLM<br/>(gemma4:12b)"]
        G -->|Streamed Answer| H["Terminal / QA Output"]
    end
```

---

## 5. Prompts Used in the Architecture

The assistant relies on a structured **System Prompt Template** inside `ask.py` to prevent hallucination and ensure answers rely strictly on actual repository code:

### System Prompt Template:
```text
You are an expert AI assistant for the Advance-Playwright-Framework repository.
Answer the user's question accurately and concisely using ONLY the provided code context from the repository.
Explain how the requested module or component works step-by-step.

Context from Repository:
{retrieved_code_chunks_from_chromadb}

User Question:
{user_query}
```

### Sample Queries Tested:
1. `python ask.py "How does the loginmodule work"`
   - **Result:** Retrieved `src/modules/LoginModule.ts`, `src/fixtures/auth.fixture.ts`, and explained Page Objects vs Module logic.
2. `python ask.py "how do i write a new test in this framework"`
   - **Result:** Retrieved `.github/instructions/planner.instructions.md` and `src/tests/login.spec.ts`, returning step-by-step test creation rules.

---

## 6. QA Value Proposition & STLC Process Optimization

Integrating a Local RAG AI Assistant into the **Software Testing Life Cycle (STLC)** provides major efficiency gains for QA teams:

```mermaid
flowchart LR
    STLC1["1. Requirement Analysis"] --> STLC2["2. Test Planning"]
    STLC2 --> STLC3["3. Test Case Design"]
    STLC3 --> STLC4["4. Test Execution"]
    STLC4 --> STLC5["5. Defect & Maintenance"]

    AI["Local RAG AI Assistant"] -.->|Instant Code Lookup| STLC1
    AI -.->|Architecture Guidance| STLC2
    AI -.->|Auto Code Templates| STLC3
    AI -.->|Failure Root Cause Analysis| STLC5
```

### Key STLC Optimizations:

1. **Faster Onboarding for Functional Testers:**
   - Functional testers who do not know TypeScript or Playwright architecture can ask natural language questions (e.g., *"Where are test data files stored?"*) and get immediate answers with exact file paths.
2. **Standardized Test Creation:**
   - The assistant enforces repository conventions (e.g., using `test.step()`, Page Object Model, externalized JSON test data) before code is written.
3. **Zero Data Leakage & Total Privacy:**
   - Because Ollama runs 100% locally on your machine, no proprietary company test scripts or credentials are sent to external cloud APIs.
4. **Maintenance & Refactoring Efficiency:**
   - When a locator breaks, testers can query the assistant to locate all test specs referencing a specific Page Object or API Helper module.

---

## 7. Limitations of DeepEval & Local RAG Setup

While highly effective, testers should be aware of the following technical limitations:

| Limitation | Impact | Mitigation / Solution |
| :--- | :--- | :--- |
| **Hardware Dependency** | Running 12B parameter models (`gemma4:12b`) requires 12GB+ RAM or GPU VRAM. | Use smaller models like `ministral` (3B) or `qwen2.5` on low-spec machines. |
| **Static Knowledge Base** | New code changes added to Git are not known to the AI until re-indexed. | Re-run `python ingest.py` whenever the repository is updated. |
| **Context Window Size** | Long repositories retrieve top 4 chunks (~2000 tokens) per prompt. | Keep chunk size optimal (~500 tokens) and query specifically. |
| **Terminal Encoding Limits** | Windows CMD handles emojis poorly (`charmap` error). | `ask.py` includes UTF-8 output re-configuration to prevent crashes. |

---

## 8. Glossary & Hyperlinks

- [RAG (Retrieval-Augmented Generation)](https://en.wikipedia.org/wiki/Retrieval-augmented_generation): Architecture that combines vector search with generative AI.
- [ChromaDB](https://docs.trychroma.com/): An open-source embedding database designed for AI applications.
- [Ollama](https://ollama.com/): A lightweight tool to run open-source large language models locally.
- [DeepEval](https://github.com/confident-ai/deepeval): An open-source LLM evaluation framework for testing accuracy and safety.
- [Playwright](https://playwright.dev/): Node.js/Python library for end-to-end web browser automation.
- [Page Object Model (POM)](https://playwright.dev/docs/pom): Design pattern that creates an object repository for web UI elements.
- [Software Testing Life Cycle (STLC)](https://www.geeksforgeeks.org/software-testing-life-cycle-stlc/): Sequence of specific activities conducted during the testing process.

---
*Guide generated for `DeepEval_Framework\DeepEval` workspace.*
