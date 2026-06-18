# KT Session 01 — Getting Started with Agentic AI Development
## Google ADK + Vertex AI (Service Account Authentication)

---

## Session Overview

| Detail | Info |
|--------|------|
| **Title** | Getting Started with Agentic AI Development with Google ADK and Vertex AI |
| **Duration** | 2.5 hours (including breaks) |
| **Format** | Practical demonstration-led KT with live coding |
| **Audience** | Development team members |
| **Prerequisites** | Basic Python knowledge |
| **Series** | KT Series — Session 01 of N |

---

## Session Objectives

By the end of this session, participants will be able to:

1. Understand what LLMs, Agentic AI, and MCP are at a conceptual level
2. Set up a Python environment with Google ADK on their local machine
3. Configure Vertex AI authentication using a Service Account
4. Build and run a basic AI agent using Google ADK
5. Understand the Agent → Tool → LLM execution flow
6. Walk through a working real-world demo application

---

## Agenda (2.5 Hours)

```
Time         | Segment                                    | Type
-------------|---------------------------------------------|-------------
00:00–00:15  | Welcome, Objectives & Session Overview      | Intro
00:15–00:45  | Theory: LLMs, Agentic AI, MCP, ADK, Vertex  | Concept
00:45–01:00  | BREAK                                        | –
01:00–01:30  | Setup: Python, venv, ADK, Service Account   | Hands-on
01:30–02:00  | Demo: Build & Run Basic Agent (Live Coding)  | Demo
02:00–02:20  | Code Walkthrough of Demo Application        | Walkthrough
02:20–02:30  | Q&A, Next Steps, Resources                  | Wrap-up
```

---

## Materials Included in This Package

```
AI-KT/
├── prj-mm-genai-qa-001_sa-notebook-*.json  ← Service Account key (root)
│
└── KT-01-Getting-Started/
    ├── README.md                      ← This file (KT session outline)
    ├── 01-getting-started-guide.md    ← Complete setup guide (Python → venv → ADK → SA)
    ├── 02-technical-knowledge.md      ← All concepts (LLM, Agent, MCP, ADK, Vertex AI)
    ├── requirements.txt               ← Shared dependencies for all agents
    ├── presentation/
    │   └── index.html                 ← Visual slide deck (open in browser)
    │
    ├── agent-01-hello/                ← DEMO 1: Simplest agent
    │   ├── .env                       ← Credentials (pre-configured)
    │   ├── .gitignore
    │   ├── requirements.txt
    │   ├── run_demo.py                ← CLI runner with explanations
    │   └── hello_agent/               ← ADK web package
    │       ├── __init__.py
    │       └── agent.py               ← root_agent (adk web uses this)
    │
    ├── agent-02-tools/                ← DEMO 2: Agent with 4 tools
    │   ├── .env
    │   ├── .gitignore
    │   ├── requirements.txt
    │   ├── run_demo.py
    │   └── tools_agent/
    │       ├── __init__.py
    │       └── agent.py               ← root_agent + tool functions
    │
    └── agent-03-multi/                ← DEMO 3: Orchestrator + 3 specialists
        ├── .env
        ├── .gitignore
        ├── requirements.txt
        ├── run_demo.py
        └── multi_agent/
            ├── __init__.py
            └── agent.py               ← root_agent (orchestrator) + sub-agents
```

### Service Account Details

| Field | Value |
|-------|-------|
| **Project ID** | `prj-mm-genai-qa-001` |
| **SA Email** | `sa-notebook@prj-mm-genai-qa-001.iam.gserviceaccount.com` |
| **Role** | `roles/aiplatform.user` (Vertex AI access) |
| **Key file** | In root `AI-KT/` folder |

All `.env` files are pre-configured with the correct project and SA path.

---

## Segment 1 — Theory (30 min)

### What to Cover

Open `presentation/index.html` in a browser and walk through each section:

1. **Large Language Models (LLMs)**
   - What they are, how they work (high level)
   - Token prediction, transformer architecture (simplified)
   - Gemini as the LLM for our work

2. **Agentic AI**
   - The shift from chat → agents
   - Agents = LLM + Memory + Tools + Planning
   - ReAct loop (Reason → Act → Observe → Repeat)
   - Why agents over simple LLM calls

3. **Model Context Protocol (MCP)**
   - Standard protocol for agents to talk to tools/services
   - MCP Servers and Clients
   - How ADK integrates with MCP

4. **Google ADK (Agent Development Kit)**
   - What it is and why Google built it
   - Core components: Agent, Tool, Runner, Session
   - Supported patterns: Single agent, Multi-agent, Sequential, Parallel

5. **Vertex AI + Service Account**
   - GCP Project, Vertex AI service
   - Service Account: what it is, why we use it (no personal creds)
   - How credentials flow to ADK → Vertex AI → Gemini

---

## Segment 2 — Setup (30 min)

### Live Installation Walkthrough

Refer to docs in order:

1. `docs/01-python-setup.md` — Install Python 3.12 on Windows
2. `docs/02-venv-setup.md` — Create & activate virtual environment
3. `docs/03-adk-installation.md` — Install `google-adk` and dependencies
4. `docs/04-vertex-ai-service-account.md` — Configure service account credentials

### Key Commands (Quick Reference)

```powershell
# 1. Verify Python
python --version

# 2. Create virtual environment
python -m venv .venv

# 3. Activate (Windows PowerShell)
.venv\Scripts\Activate.ps1

# 4. Install dependencies
pip install -r requirements.txt

# 5. Set credentials
$env:GOOGLE_APPLICATION_CREDENTIALS = "C:\path\to\service-account.json"
$env:GOOGLE_CLOUD_PROJECT = "your-gcp-project-id"
$env:GOOGLE_CLOUD_LOCATION = "us-central1"
$env:GOOGLE_GENAI_USE_VERTEXAI = "True"
```

---

## Segment 3 — Live Demo (30 min)

### Demo 1 — Hello Agent (10 min)

File: `demo/01_hello_agent.py`

What it shows:
- Importing ADK components
- Creating a basic agent with name, model, instruction
- Creating a session and running the agent
- Reading the agent's response

### Demo 2 — Agent with Tools (10 min)

File: `demo/02_agent_with_tools.py`

What it shows:
- Defining a Python function as a tool
- Registering tools with the agent
- How the LLM decides when to call a tool
- Tool response feeding back into LLM

### Demo 3 — Multi-Agent (10 min)

File: `demo/03_multi_agent.py`

What it shows:
- Creating specialized sub-agents
- Orchestrator agent routing tasks
- How agents delegate to each other

---

## Segment 4 — Code Walkthrough (20 min)

Walk through the existing demo application code:
- Explain the project structure
- Point out the key ADK patterns used
- Show how service account auth is wired up
- Discuss what can be extended next session

---

## Presenter Notes

### Before the Session
- [ ] Test all demo scripts end-to-end on your machine
- [ ] Verify service account credentials are working
- [ ] Open `presentation/index.html` in Chrome
- [ ] Have VS Code open with the demo folder
- [ ] Check Python 3.12 is installed on presenter laptop
- [ ] Share this folder with team before the session

### During the Session
- Start with the HTML presentation for visuals
- Use the live terminal for all setup steps — don't skip any
- Encourage participants to follow along on their own machines
- Pause after each demo for questions
- Keep `.env` file off-screen — never share actual credentials

### Tips for Engagement
- Ask: "Has anyone used ChatGPT or Gemini in their daily work?"
- Ask: "Who has written any Python before?"
- Show the real GCP Console during service account creation
- Run `adk web` at the end to show the ADK built-in UI

---

## Key Concepts Cheat Sheet

| Term | Simple Definition |
|------|-------------------|
| **LLM** | A large AI model trained on text that can understand and generate language |
| **Token** | The unit an LLM reads/writes — roughly a word or part of a word |
| **Prompt** | The input text you send to an LLM |
| **Agent** | An LLM + tools + memory + instructions that can autonomously complete tasks |
| **Tool** | A function the agent can call (e.g., search web, query DB, call API) |
| **MCP** | Model Context Protocol — standard for agent-tool communication |
| **ADK** | Google's Agent Development Kit — framework to build agents in Python |
| **Vertex AI** | Google Cloud's AI/ML platform, hosts Gemini models |
| **Service Account** | A GCP identity for apps/services (no human login required) |
| **venv** | Python virtual environment — isolated Python + packages per project |
| **ReAct** | Reason + Act — the loop agents use to solve multi-step problems |

---

## Next Sessions (Planned)

| Session | Topic |
|---------|-------|
| KT-02 | Advanced Tools, MCP Servers, and External API Integration |
| KT-03 | Multi-Agent Systems, Orchestration Patterns |
| KT-04 | Deploying Agents to Cloud Run / Agent Engine |
| KT-05 | Evaluation, Monitoring, and Production Best Practices |

---

## Resources

- [Google ADK Documentation](https://google.github.io/adk-docs/)
- [Google ADK GitHub](https://github.com/google/adk-python)
- [Vertex AI Gemini Models](https://cloud.google.com/vertex-ai/generative-ai/docs/learn/models)
- [Service Account Setup](https://cloud.google.com/iam/docs/service-accounts-create)
- [ADK Quickstart](https://google.github.io/adk-docs/get-started/quickstart/)
- [MCP Specification](https://modelcontextprotocol.io/introduction)
