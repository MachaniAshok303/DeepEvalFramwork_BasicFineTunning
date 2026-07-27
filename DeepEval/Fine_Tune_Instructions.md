# Setup Guide — Local AI Assistant for Advance-Playwright-Framework

Follow these steps in order. Total time: ~15–20 minutes (mostly download time).

---

## Step 1: Check prerequisites

You need:
- **Python 3.9+**
- **Git**
- **~8GB free disk space** (for models)
- **8GB+ RAM** minimum (16GB recommended if using a 12B model)

Check what you have:

```bash
python3 --version
git --version
```

If either is missing:
- Python: https://www.python.org/downloads/
- Git: https://git-scm.com/downloads

---

## Step 2: Install Ollama

Ollama runs the LLM locally on your machine.

**Windows / Mac:** download the installer from https://ollama.com/download and run it.

**Linux:**
```bash
curl -fsSL https://ollama.com/install.sh | sh
```

Verify it installed:
```bash
ollama --version
```

---

## Step 3: Pull the models

Open a terminal and run:

```bash
# The LLM that answers questions
ollama pull ministral

# The embedding model (required — used to search the repo)
ollama pull nomic-embed-text
```

Optional — if your machine has 16GB+ RAM/VRAM and you want better answers:
```bash
ollama pull mistral-nemo:12b
# or
ollama pull gemma2:12b
```

Wait for both downloads to finish (`ministral` is ~2GB, `nomic-embed-text` is ~270MB).

Test Ollama is working:
```bash
ollama run ministral "Say hello in one sentence"
```
You should get a text response. Type `/bye` to exit.

---

## Step 4: Get the project files

Create a folder and add the three files from your instructor (`config.py`, `ingest.py`, `ask.py`) — or clone the companion repo if one was provided:

```bash
mkdir repo-assistant
cd repo-assistant
# place config.py, ingest.py, ask.py in this folder
```

---

## Step 5: Create a virtual environment and install dependencies

```bash
python3 -m venv venv
```

Activate it:
```bash
# Mac/Linux:
source venv/bin/activate

# Windows (PowerShell):
venv\Scripts\Activate.ps1

# Windows (cmd):
venv\Scripts\activate.bat
```

You should see `(venv)` at the start of your terminal prompt. Then install packages:

```bash
pip install chromadb ollama gitpython tiktoken
```

---

## Step 6: Build the knowledge base

This clones the repo and indexes it — run it once (and again any time the repo updates):

```bash
python ingest.py
```

You should see it clone the repo, then print a line per file it indexes, ending with something like:

```
Done. Indexed 340 chunks into 'playwright_framework_repo'.
```

If this fails with a `git clone` error, check your internet connection and that `git` is installed.

---

## Step 7: Ask questions

```bash
python ask.py
```

Try:
```
You: What does LoginModule do?
You: How do I add a new Page Object?
You: exit
```

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `ollama: command not found` | Reinstall Ollama (Step 2), restart your terminal |
| `ConnectionError` when running `ingest.py`/`ask.py` | Ollama isn't running — open the Ollama app, or run `ollama serve` in a separate terminal |
| `ModuleNotFoundError: chromadb` | Your venv isn't activated — repeat Step 5's activation command |
| Answers are vague or wrong | Expected with a 3B model on complex questions — try `mistral-nemo:12b` (Step 3) and update `LLM_MODEL` in `config.py` |
| `git clone` fails / repo already exists error | Delete the `_repo_clone` folder and re-run `python ingest.py` |
| Very slow responses | Normal on CPU-only machines with 12B models; stick with `ministral` or `gemma2:9b` |

---

## Daily use after setup

Once set up, you (or students) only need:

```bash
cd repo-assistant
source venv/bin/activate      # Windows: venv\Scripts\activate
python ask.py
```

Re-run `python ingest.py` only when the repo has been updated.
