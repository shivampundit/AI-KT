# Getting Started Guide — Google ADK + Vertex AI
## KT-01 · Complete Setup from Zero to Running Agent

> **This is your step-by-step setup guide.** Follow sections 1–6 in order.
> Everything in this file is hands-on — commands you actually run.

---

## Prerequisites Checklist

Before starting, confirm with the presenter:
- [ ] You have been given the service account JSON key file
- [ ] You have VS Code installed
- [ ] You have Windows PowerShell available
- [ ] Internet access is available

---

## Section 1 — Install Python

### Why Python 3.11+?
Google ADK requires Python 3.9+. We recommend **3.11 or 3.12** — stable, well-supported, best performance.

### Download & Install

1. Go to **https://www.python.org/downloads/windows/**
2. Click the latest **Python 3.11.x or 3.12.x — Windows installer (64-bit)**
3. Run the installer — **CRITICAL: tick "Add Python to PATH"** at the bottom
4. Click **Install Now** → wait → Close

### Verify

Open PowerShell and run:

```powershell
python --version        # Expected: Python 3.11.x or 3.12.x
pip --version           # Expected: pip 24.x.x
where python            # Expected: C:\...\Python3xx\python.exe
```

### Troubleshooting: `python not recognized`

```powershell
# Fix: allow local scripts
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```
Then reinstall Python with the PATH checkbox checked.

---

## Section 2 — Open the KT Folder

All material is pre-organized. Open VS Code at the project root:

```powershell
code "C:\path\to\AI-KT\KT-01-Getting-Started"
```

**Folder structure:**

```
KT-01-Getting-Started/
├── docs/
│   ├── 01-getting-started-guide.md   ← This file
│   └── 02-technical-knowledge.md     ← Concepts reference
├── presentation/index.html            ← Visual slide deck
├── requirements.txt                   ← Shared dependencies
├── agent-01-hello/                   ← Demo 1: Simple agent
├── agent-02-tools/                   ← Demo 2: Agent with tools
└── agent-03-multi/                   ← Demo 3: Multi-agent system
```

---

## Section 3 — Create the Shared Virtual Environment

A **virtual environment (venv)** isolates this project's Python packages from your system Python and other projects. One venv is shared across all 3 demo agents.

### Why venv?

```
Without venv:                    With venv:
System Python                    System Python (clean)
├── project-A: requests 2.28    ├── KT-01/.venv/
└── project-B: requests 2.31        └── All ADK packages here
      ↑ CONFLICT                 Each project is independent
```

### Create It (run from `KT-01-Getting-Started/`)

```powershell
# Navigate to the KT folder
cd "C:\path\to\AI-KT\KT-01-Getting-Started"

# Create the virtual environment
python -m venv .venv

# Activate it (PowerShell)
.venv\Scripts\Activate.ps1
```

After activation you'll see `(.venv)` in your prompt — that means it's active.

### Install All Requirements

```powershell
# With venv active, install everything
pip install -r requirements.txt
```

### Verify

```powershell
pip show google-adk        # Check ADK installed
adk --version              # Check ADK CLI is available
```

### .gitignore — Protect Your Credentials

The `.gitignore` in this folder ensures `.env` files and service account JSON files **never** get committed to Git.

---

## Section 4 — Service Account & Credentials

### What Is a Service Account?

A **Service Account** is a GCP identity for applications (not humans). Instead of using your personal Google credentials, the app authenticates using a JSON key file tied to a specific service account with scoped permissions.

```
Your App Code
    ↓ loads
service-account-key.json       ← "here are my app's credentials"
    ↓ sent to
Google Auth Library            ← creates OAuth2 token
    ↓
Vertex AI API                  ← validates token, allows call
    ↓
Gemini Response                ← returned to your agent
```

### The .env File

Each agent folder contains a `.env.example` template. Copy it to `.env` and fill in your values:

```ini
GOOGLE_GENAI_USE_VERTEXAI=True
GOOGLE_CLOUD_PROJECT=your-gcp-project-id
GOOGLE_CLOUD_LOCATION=us-central1
GOOGLE_APPLICATION_CREDENTIALS=C:/path/to/your/service-account-key.json
```

```powershell
# Windows
copy agent-01-hello\.env.example agent-01-hello\.env
# Then edit with your actual values
```

> **Security Rule:** Never commit `.env` files or `.json` key files to Git.
> Both are listed in `.gitignore` and will be excluded automatically.

---

## Section 5 — ADK Project Structure (for `adk web`)

For the ADK web UI to discover your agent automatically, each agent folder follows this pattern:

```
agent-01-hello/                ← Run `adk web` from HERE
├── .env                       ← Credentials (gitignored)
├── .env.example               ← Safe template (committed)
├── requirements.txt
├── run_demo.py                ← CLI runner with explanations
└── hello_agent/               ← Python package = agent name in UI
    ├── __init__.py
    └── agent.py               ← Must contain `root_agent` variable
```

```python
# agent.py — the only required pattern for adk web
from google.adk.agents import Agent

root_agent = Agent(            # ← Must be named exactly 'root_agent'
    name="hello_agent",
    model="gemini-2.5-flash",
    instruction="...",
)
```

### Running Each Agent

**Option A — ADK Web UI (browser chat, recommended for demo):**
```powershell
cd agent-01-hello
adk web
# Opens http://localhost:8000 — select 'hello_agent' from dropdown
```

**Option B — CLI demo script:**
```powershell
cd agent-01-hello
python run_demo.py
```

---

## Section 6 — Verify Everything Works

Run each agent's CLI demo to confirm end-to-end connectivity before the session:

```powershell
# From KT-01-Getting-Started/ with .venv active

cd agent-01-hello ; python run_demo.py ; cd ..
cd agent-02-tools ; python run_demo.py ; cd ..
cd agent-03-multi ; python run_demo.py ; cd ..
```

If all three return responses from Gemini — you're ready!

---

## Quick Command Reference

```powershell
# Activate venv (run from KT-01-Getting-Started/)
.venv\Scripts\Activate.ps1

# Deactivate venv
deactivate

# Install / update packages
pip install -r requirements.txt
pip install --upgrade google-adk

# Run ADK web UI (from inside an agent folder)
cd agent-01-hello ; adk web    # opens http://localhost:8000

# Check environment
python --version
pip show google-adk
adk --version
echo $env:GOOGLE_APPLICATION_CREDENTIALS
```

---

## Common Errors & Fixes

| Error | Fix |
|-------|-----|
| `adk: command not found` | Activate venv first: `.venv\Scripts\Activate.ps1` |
| `DefaultCredentialsError` | Check `.env` file exists in the agent folder with correct SA path |
| `Permission denied (403)` | SA doesn't have `roles/aiplatform.user` — contact GCP admin |
| `ModuleNotFoundError: google.adk` | Venv not active or `pip install -r requirements.txt` not run |
| `Vertex AI API not enabled` | GCP Console → APIs → Enable "Vertex AI API" for project |
| `.ps1 is not digitally signed` | Run: `Set-ExecutionPolicy RemoteSigned -Scope CurrentUser` |
| Path error with spaces in SA path | Use forward slashes `/` in the `.env` file path |
| `model not found` | Confirm `gemini-2.5-flash` is available in your region (`us-central1`) |
