# DeepEval Framework — Local RAG AI Assistant for QA & Test Automation

[![Python 3.11](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Ollama](https://img.shields.io/badge/Ollama-Local_LLM-black?style=for-the-badge&logo=ollama)](https://ollama.com/)
[![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector_Database-FF6F00?style=for-the-badge)](https://docs.trychroma.com/)
[![DeepEval](https://img.shields.io/badge/DeepEval-4.1.3-4B0082?style=for-the-badge)](https://github.com/confident-ai/deepeval)
[![Playwright](https://img.shields.io/badge/Playwright-Automation-2EAD33?style=for-the-badge&logo=playwright)](https://playwright.dev/)

An enterprise-grade, 100% local **Retrieval-Augmented Generation (RAG)** AI assistant framework designed for software testing and QA automation teams. This framework indexes private test automation codebases (such as [Advance-Playwright-Framework](https://github.com/MachaniAshok303/Advance-Playwright-Framework.git)) into a vector database and uses local LLMs (**Ollama `gemma4:12b`**) to answer architectural, module, and test creation questions without sending data to external cloud APIs.

---

## 📁 Repository Directory & File Breakdown

Below is a detailed overview explaining the exact purpose and function of every file and directory in this project:

```
DeepEval_Framework/
│
├── README.md                                         # Primary project documentation & file breakdown
├── SKILL.md                                          # Tiered Model Orchestration instructions & model routing rules
│
└── DeepEval/                                         # Core Local RAG Engine Directory
    ├── config.py                                     # Global settings, model names, target repo URL, & file filters
    ├── ingest.py                                     # Repository cloning, text chunking, embedding, & ChromaDB indexing
    ├── ask.py                                        # Interactive & CLI RAG Query Assistant
    ├── Fine_Tune_Instructions.md                     # Markdown setup guide for RAG assistant setup
    ├── SETUP_GUIDE_FINETUNE_QWEN2.5.pdf              # Graphical PDF reference setup guide
    ├── DeepEval_Local_RAG_Setup_and_Architecture_Guide.md   # Architectural documentation & STLC QA guide (Markdown)
    ├── DeepEval_Local_RAG_Setup_and_Architecture_Guide.docx # Styled Microsoft Word document of the architecture guide
    ├── Today_Chat_History_DeepEval_Session.docx             # Complete session chat history exported to Microsoft Word
    │
    ├── chroma_db/                                    # Persistent ChromaDB vector database (stores 399 code embeddings)
    ├── _repo_clone/                                  # Local clone of target repository (Advance-Playwright-Framework)
    └── venv/                                         # Isolated Python 3.11 virtual environment
```

### File-by-File Detailed Explanation

#### 1. Root Level Files
* **[`README.md`](file:///c:/Users/amachani/DeepEval_Framework/README.md):** The main entry-point documentation explaining project architecture, tech stack, file breakdown, quick start instructions, and GitHub push steps.
* **[`SKILL.md`](file:///c:/Users/amachani/DeepEval_Framework/SKILL.md):** Defines **Tiered Model Orchestration** guidelines. It specifies routing rules to balance token usage across different LLM tiers (Orchestrator, Hard Reasoning, Workhorse, Grunt work) for maximum performance and cost efficiency.

#### 2. RAG Engine Executable Files (`DeepEval/`)
* **[`DeepEval/config.py`](file:///c:/Users/amachani/DeepEval_Framework/DeepEval/config.py):** Centralized configuration module. Holds the target GitHub repository URL (`https://github.com/MachaniAshok303/Advance-Playwright-Framework.git`), ChromaDB persistent folder path, target LLM model (`gemma4:12b`), embedding model (`nomic-embed-text`), and file extension filter rules (`.ts`, `.py`, `.json`, `.md`, `.yml`).
* **[`DeepEval/ingest.py`](file:///c:/Users/amachani/DeepEval_Framework/DeepEval/ingest.py):** Automated repository ingestion engine. It clones the target Playwright repository, splits source files into ~500-token chunks using `tiktoken`, computes vector embeddings, and persists them into ChromaDB. Includes automatic fallback to local ONNX embeddings (`all-MiniLM-L6-v2`) if the local Ollama server is offline during indexing.
* **[`DeepEval/ask.py`](file:///c:/Users/amachani/DeepEval_Framework/DeepEval/ask.py):** The primary AI Query CLI. Supports both single-command arguments (`python ask.py "How does LoginModule work"`) and interactive shell prompts (`python ask.py`). Retrieves relevant code context from ChromaDB, constructs a system prompt, and streams precise answers from local Ollama LLMs (`gemma4:12b`). Configured with UTF-8 encoding support for Windows terminal compatibility.

#### 3. Documentation & Deliverables (`DeepEval/`)
* **[`DeepEval/Fine_Tune_Instructions.md`](file:///c:/Users/amachani/DeepEval_Framework/DeepEval/Fine_Tune_Instructions.md):** Setup guide detailing environment prerequisites, package installations, and script execution steps.
* **[`DeepEval/SETUP_GUIDE_FINETUNE_QWEN2.5.pdf`](file:///c:/Users/amachani/DeepEval_Framework/DeepEval/SETUP_GUIDE_FINETUNE_QWEN2.5.pdf):** Visual PDF setup document providing screenshot references for setting up local models.
* **[`DeepEval/DeepEval_Local_RAG_Setup_and_Architecture_Guide.md`](file:///c:/Users/amachani/DeepEval_Framework/DeepEval/DeepEval_Local_RAG_Setup_and_Architecture_Guide.md):** Comprehensive technical specification containing RAG architecture explanations, Mermaid flowcharts, system prompt templates, Software Testing Life Cycle (STLC) QA optimization analysis, limitations, and a step-by-step recreation guide for functional testers.
* **[`DeepEval/DeepEval_Local_RAG_Setup_and_Architecture_Guide.docx`](file:///c:/Users/amachani/DeepEval_Framework/DeepEval/DeepEval_Local_RAG_Setup_and_Architecture_Guide.docx):** Formatted Microsoft Word Document (`.docx`) edition of the architecture guide with executive styling, custom tables, and formatted code blocks.
* **[`DeepEval/Today_Chat_History_DeepEval_Session.docx`](file:///c:/Users/amachani/DeepEval_Framework/DeepEval/Today_Chat_History_DeepEval_Session.docx):** Exported Word Document containing the full, unedited chat session transcript (31 conversation turns), detailing all commands executed, code setup, and generated answers.

#### 4. Storage & Environments (`DeepEval/`)
* **`DeepEval/chroma_db/`:** Persistent local vector store containing vector index data for all 399 repository chunks.
* **`DeepEval/_repo_clone/`:** Local working directory containing cloned source code files of `Advance-Playwright-Framework`.
* **`DeepEval/venv/`:** Python 3.11 virtual environment containing installed packages (`deepeval`, `requests`, `chromadb`, `ollama`, `gitpython`, `tiktoken`, `python-docx`).

---

## 🏗️ System Architecture & Workflow

The framework operates in two distinct phases:

```mermaid
flowchart TD
    subgraph INGESTION["1. Ingestion Phase (ingest.py)"]
        A["GitHub Target Repo<br/>(Advance-Playwright-Framework)"] -->|Git Clone| B["Source Code Files<br/>(.ts, .json, .md, .yml)"]
        B -->|Tiktoken Tokenization| C["399 Text Chunks<br/>(~500 tokens each)"]
        C -->|Vector Embedding| D[("ChromaDB Vector Store<br/>(playwright_framework_repo)")]
    end

    subgraph QUERY["2. RAG Query Phase (ask.py)"]
        E["QA Tester Query<br/>'How do I write a new test?'"] -->|Vector Similarity Search| D
        D -->|Top 4 Code Context Chunks| F["System Prompt Assembly<br/>(Context + Strict Boundaries)"]
        F -->|Ollama API Request| G["Local Ollama Server<br/>(gemma4:12b)"]
        G -->|Streamed Explanation| H["Terminal / QA Output"]
    end
```

---

## 🚀 Quick Start & Installation Guide

### Prerequisites
- **Python 3.11+**
- **Git**
- **Ollama** ([Download Ollama](https://ollama.com/download))

### Step 1: Clone & Navigate
```powershell
git clone <YOUR_GITHUB_REPO_URL>
cd DeepEval_Framework/DeepEval
```

### Step 2: Set Up Virtual Environment & Install Dependencies
```powershell
# Create venv
py -3.11 -m venv venv

# Activate venv
.\venv\Scripts\Activate.ps1   # PowerShell
# or: venv\Scripts\activate.bat # CMD

# Install required packages
pip install deepeval requests chromadb ollama gitpython tiktoken "click<8.4.0" python-docx
```

### Step 3: Pull Local LLM Model via Ollama
```powershell
ollama pull gemma4:12b
ollama pull nomic-embed-text
```

### Step 4: Index the Target Repository
```powershell
python ingest.py
```
*Output:* `[+] Successfully indexed 399 chunks from 'https://github.com/MachaniAshok303/Advance-Playwright-Framework.git' into 'playwright_framework_repo'.`

### Step 5: Query Your Local AI Assistant
- **Single Command Query:**
  ```powershell
  python ask.py "How does the loginmodule work"
  ```
- **Interactive Shell Mode:**
  ```powershell
  python ask.py
  ```

---

## 💡 QA & STLC Process Optimization

| STLC Phase | Optimization via Local RAG Assistant |
| :--- | :--- |
| **Requirement Analysis** | Instantly search repository test coverage and architectural rules without reading raw code. |
| **Test Case Design** | Generate Playwright test skeletons that strictly follow existing Page Object Model (POM) patterns. |
| **Test Execution** | Query specific module setups (`LoginModule`, `CheckoutModule`) before running test specs. |
| **Defect & Maintenance** | Trace broken selectors or helper methods across all 399 repository chunks in seconds. |
| **Data Privacy** | 100% local execution via Ollama ensures no private code or credentials leak to external APIs. |

---

## 📤 Pushing to Your GitHub Repository

To push this complete framework to your remote GitHub repository, run the following commands in your terminal:

```powershell
# 1. Navigate to repository root
cd c:\Users\amachani\DeepEval_Framework

# 2. Check git status
git status

# 3. Add all files to staging
git add .

# 4. Commit changes
git commit -m "Initial commit: DeepEval Framework with Local RAG AI Assistant and Documentation"

# 5. Push to GitHub
git push origin main
```

---

## 📜 License & Acknowledgments
- Built using [DeepEval](https://github.com/confident-ai/deepeval), [ChromaDB](https://docs.trychroma.com/), and [Ollama](https://ollama.com/).
- Target automation codebase: [Advance-Playwright-Framework](https://github.com/MachaniAshok303/Advance-Playwright-Framework.git).
