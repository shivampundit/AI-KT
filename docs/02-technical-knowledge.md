# Technical Knowledge — Agentic AI Concepts
## KT-01 · LLM · Agentic AI · MCP · Google ADK · Vertex AI · Service Account

> **This is your concepts reference.** Use this during and after the session.
> No commands here — pure technical understanding.

---

## 1. Large Language Models (LLMs)

### What Is an LLM?

A **Large Language Model** is a type of AI model trained on billions of text documents. It learns statistical patterns of language so well that it can understand questions and generate coherent, contextually appropriate text.

The "large" refers to both the training data (trillions of tokens) and the model size (billions of parameters — learned weights in the neural network).

### How Does It Work? (Simplified)

```
Input Tokens        Transformer Network        Output
─────────────       ──────────────────         ──────
"The quick"     →   Self-Attention             P("brown") = 0.72
"brown"         →   Feed-Forward Layers   →    P("slow")  = 0.12
"fox"           →   Repeat × 96 layers         P("lazy")  = 0.09
"jumps"         →                              ... sample → "brown"
```

1. Text is split into **tokens** (roughly words or sub-words)
2. Tokens become **embeddings** (high-dimensional number vectors)
3. **Transformer layers** with self-attention process the full sequence simultaneously
4. The model outputs a **probability distribution** over the next possible token
5. One token is **sampled** from that distribution
6. Repeat until done (called **autoregressive generation**)

### Self-Attention — The Key Innovation

Self-attention allows every token to "look at" every other token in the context simultaneously. This is how the model understands relationships like pronouns, long-range dependencies, and context.

```
"The animal didn't cross the road because it was too tired"
                                           ↑
              Self-attention tells the model "it" → "animal"
```

### Key LLM Terminology

| Term | Explanation |
|------|-------------|
| **Token** | Basic processing unit. ~¾ of a word on average. "tokenization" → ["token", "ization"]. |
| **Context Window** | Max tokens the model sees at once. Gemini 2.5 Flash: **1 million tokens** (~750,000 words). |
| **Temperature** | Sampling randomness. `0` = deterministic/focused. `1` = creative/varied. `>1` = unpredictable. |
| **Top-P / Top-K** | Additional sampling controls limiting which tokens can be chosen. |
| **System Prompt** | Hidden instructions prepended to every conversation — defines the AI's persona/rules. |
| **Prompt** | The full input to the LLM = system prompt + conversation history + user message. |
| **Completion** | The generated output text. |
| **Hallucination** | When the model generates plausible-sounding but factually incorrect content. |
| **Grounding** | Connecting model responses to real data sources to reduce hallucinations. |
| **RAG** | Retrieval Augmented Generation — retrieve relevant docs first, include them in the prompt. |
| **Fine-tuning** | Additional training on domain-specific data to specialize the model. |
| **RLHF** | Reinforcement Learning from Human Feedback — how models learn to be helpful and safe. |
| **Embedding** | Vector representation of text capturing semantic meaning — used for similarity search. |

### Gemini Models (What We Use)

| Model | Speed | Context | Key Strength |
|-------|-------|---------|--------------|
| `gemini-2.5-flash` | ⚡ Very fast | 1M tokens | **Our choice** — latest, thinking mode, speed + capability |
| `gemini-2.5-pro` | Fast | 2M tokens | Most capable reasoning |
| `gemini-2.0-flash` | ⚡ Very fast | 1M tokens | Stable production option |
| `gemini-2.0-flash-lite` | ⚡⚡ Fastest | 1M tokens | High-volume, low-cost |

---

## 2. Agentic AI

### The Evolution: Chat → Agents

```
Gen 1 — LLM Chat (2022):
  User → "What is Python?" → LLM → "Python is a language..."
  Single turn. No memory. No actions. No tools.

Gen 2 — Agents (2024+):
  User → "Research Python best practices, write a summary, and save to file"
  Agent → Plans → Searches web → Reads pages → Writes → Saves → Reports
  Multi-step. Memory. Real-world actions. Tool use.
```

### What Makes an Agent an Agent?

An AI Agent = **LLM** + **Memory** + **Tools** + **Instructions** + **Planning Loop**

```
┌───────────────────────────────────────────┐
│                AI Agent                    │
│                                            │
│  ┌─────────┐   ┌────────┐   ┌──────────┐  │
│  │   LLM   │ ← │ Memory │   │  Tools   │  │
│  │(Gemini) │   │Session │   │ API Calls│  │
│  └────┬────┘   └────────┘   │ DB Query │  │
│       │                     │ Code Run │  │
│       └─────────────────────┤ Search   │  │
│             ReAct Loop      └──────────┘  │
│                                            │
└───────────────────────────────────────────┘
```

### The ReAct Loop (Reason → Act → Observe)

This is the execution pattern inside every agent:

```
User Input: "What is the square root of the current temperature in London in Kelvin?"

┌─ REASON ────────────────────────────────────────────────────────┐
│ "I need to: 1) get London temperature, 2) convert to Kelvin,   │
│  3) take sqrt. I'll call get_weather first."                    │
└──────────────────────────────────┬──────────────────────────────┘
                                   ↓
┌─ ACT ──────────────────────────────────────────────────────────┐
│ Calls: get_weather(city="London")                               │
└──────────────────────────────────┬──────────────────────────────┘
                                   ↓
┌─ OBSERVE ──────────────────────────────────────────────────────┐
│ Result: {"temp_celsius": 15, "city": "London"}                  │
└──────────────────────────────────┬──────────────────────────────┘
                                   ↓
┌─ REASON ───────────────────────────────────────────────────────┐
│ "15°C = 288.15K. sqrt(288.15) ≈ 16.975. I can answer now."    │
└──────────────────────────────────┬──────────────────────────────┘
                                   ↓
┌─ RESPOND ──────────────────────────────────────────────────────┐
│ "London is 15°C (288.15 Kelvin). The square root is ~16.97."   │
└────────────────────────────────────────────────────────────────┘
```

### Agent Memory Types

| Type | Scope | Storage | Example |
|------|-------|---------|---------|
| **In-session** | Current conversation | RAM | Today's chat history |
| **Cross-session** | Persistent user data | Database | User preferences |
| **Semantic** | Knowledge retrieval | Vector DB | Company docs RAG |
| **State** | Agent working context | Session store | Task progress |

### Multi-Agent Systems

For complex tasks, multiple specialized agents collaborate:

```
User Request: "Analyze Q3 sales data and write an executive summary"

         ┌───────────────────────────────┐
         │       Orchestrator Agent       │
         │  "Route to right specialists"  │
         └──────┬────────────┬───────────┘
                ↓            ↓
   ┌────────────────┐  ┌────────────────┐
   │  Data Agent    │  │  Writing Agent  │
   │  Queries DB    │  │  Drafts summary │
   │  Runs stats    │  │  Formats output │
   └────────┬───────┘  └────────┬───────┘
            └─────────┬─────────┘
                      ↓
              Combined Response
```

**ADK Multi-Agent Patterns:**

| Pattern | Class | When to Use |
|---------|-------|-------------|
| Sequential | `SequentialAgent` | Steps depend on previous output |
| Parallel | `ParallelAgent` | Independent tasks, combine results |
| Loop | `LoopAgent` | Repeat until condition met |
| Hierarchical | `LlmAgent` + `AgentTool` | Orchestrator routes to specialists |

---

## 3. Model Context Protocol (MCP)

### The Problem MCP Solves

Before MCP, every AI framework had its own proprietary way to connect tools. Integrations were one-off, hard to maintain, and couldn't be reused across frameworks.

**MCP is the USB standard for AI tools.** Any MCP client (agent) can talk to any MCP server (tool host) using the same protocol — regardless of which AI framework powers the agent.

### MCP Architecture

```
┌──────────────────────────────────────────────────────┐
│                    MCP Client                         │
│              (Agent — Google ADK)                     │
└──────────────────────────┬───────────────────────────┘
                           │ JSON-RPC over stdio/HTTP
              ┌────────────▼──────────┐
              │      MCP Server       │
              │   (Tool Host Process) │
              └────────────┬──────────┘
              ┌────────────▼──────────┐
              │   Real Resources      │
              │  File System, DB, API │
              └───────────────────────┘
```

### MCP Message Flow

```
Agent → Server: { "method": "tools/list" }
Server → Agent: { "tools": [{ "name": "read_file", "description": "..." }] }

Agent → Server: { "method": "tools/call", "params": { "name": "read_file", "arguments": {...} } }
Server → Agent: { "content": [{ "type": "text", "text": "file contents..." }] }
```

### MCP vs Direct Tools

| Aspect | Python Function Tool | MCP Server Tool |
|--------|---------------------|----------------|
| Setup | Write a Python function | Run a separate server process |
| Reuse | Per-agent, per-project | Any MCP client connects to it |
| Language | Must be Python | Any language (Node, Go, Rust...) |
| Location | Same process | Separate process / remote host |
| Best for | Project-specific logic | Shared services, existing tools |

### ADK MCP Integration

```python
from google.adk.tools.mcp_tool.mcp_toolset import MCPToolset, StdioServerParameters

# Connect to any MCP server (e.g., filesystem)
mcp_toolset = MCPToolset(
    connection_params=StdioServerParameters(
        command="uvx",
        args=["mcp-server-filesystem", "/allowed/path"]
    )
)

agent = Agent(
    name="file_agent",
    model="gemini-2.5-flash",
    tools=[mcp_toolset],   # MCP tools work exactly like Python function tools
    instruction="Help users manage files."
)
```

> **Session 02** will go deeper into MCP — building custom MCP servers and connecting them to ADK agents.

---

## 4. Google Agent Development Kit (ADK)

### What Is ADK?

**Google ADK** (`google-adk`) is Google's open-source Python framework for building, testing, and deploying production-grade AI agents. It is Google's official recommended approach for agent development with Gemini.

- **GitHub:** https://github.com/google/adk-python
- **Docs:** https://google.github.io/adk-docs/
- **PyPI:** https://pypi.org/project/google-adk/

### ADK Architecture

```
┌────────────────────────────────────────────────────────────────┐
│                        Your Application                         │
│              (FastAPI / CLI / Cloud Run / adk web)             │
└───────────────────────────┬────────────────────────────────────┘
                            │
┌───────────────────────────▼────────────────────────────────────┐
│                          Runner                                  │
│            Orchestrates the agent execution loop                │
│         Manages events, streaming, session, callbacks           │
└───────────────────────────┬────────────────────────────────────┘
                            │
┌─────────────┬─────────────▼──────────┬──────────────┐
│  LlmAgent   │  SequentialAgent        │ ParallelAgent │
│  (main)     │  (pipeline)             │ (concurrent)  │
└──────┬──────┴──────────────┬──────────┴──────────────┘
       │                     │
┌──────▼──────┐    ┌─────────▼─────────┐
│    Tools    │    │   Sub-Agents       │
│  (Python    │    │  (AgentTool)       │
│   functions)│    └───────────────────┘
│  MCP Tools  │
└──────┬──────┘
       │
┌──────▼──────────────────────────────┐
│            Vertex AI (Gemini)        │
│      gemini-2.5-flash model          │
└──────────────────────────────────────┘
```

### Core ADK Classes

```python
from google.adk.agents import Agent           # Defines the agent
from google.adk.runners import Runner          # Runs the agent loop
from google.adk.sessions import InMemorySessionService  # Stores conversation
from google.adk.tools import agent_tool        # Wrap agents as tools
from google.genai.types import Content, Part  # Message format
```

| Class | Role |
|-------|------|
| `Agent` | Combines model + instruction + tools into a callable AI |
| `Runner` | Executes the agent loop, streams events, manages lifecycle |
| `InMemorySessionService` | Stores conversation history in RAM (dev/demo) |
| `DatabaseSessionService` | Stores conversation history in a database (production) |
| `AgentTool` | Wraps an agent so another agent can delegate to it |
| `Content` / `Part` | ADK message format (wraps text, images, function calls) |

### Defining an Agent

```python
agent = Agent(
    name="my_agent",             # Unique identifier (shown in adk web)
    model="gemini-2.5-flash",    # Which LLM to use
    instruction="""              # System prompt — defines behavior
        You are a helpful assistant.
        Always be concise and accurate.
    """,
    tools=[my_tool_function],    # List of callable tools
    sub_agents=[specialist],     # Other agents this can delegate to
)
```

### Tools — The Agent's Hands

Tools are regular Python functions. ADK reads the signature and docstring to build the tool schema the LLM receives.

```python
def get_weather(city: str, unit: str = "celsius") -> dict:
    """Get current weather for a city.               ← LLM reads this

    Args:
        city: The city name to get weather for.      ← Schema auto-generated
        unit: Temperature unit ('celsius'/'fahrenheit').

    Returns:
        Dict with temperature and weather conditions.
    """
    return {"city": city, "temp": 22, "conditions": "Sunny"}

agent = Agent(tools=[get_weather])
# LLM now knows about get_weather, its params, and when to use it
```

### ADK Web UI

ADK includes a development web interface:

```powershell
# From any agent folder (must contain agent package with root_agent)
adk web

# Opens: http://localhost:8000
```

Features:
- Chat interface — test your agent interactively
- **Event stream** — see every step: reasoning, tool calls, tool results
- **Session inspector** — view conversation state
- **Multi-agent trace** — see which sub-agent handled what

---

## 5. Vertex AI

### What Is Vertex AI?

Vertex AI is Google Cloud's fully managed AI/ML platform. For our purposes: it hosts Gemini models and provides the API endpoint that ADK calls when running agents.

### Why Vertex AI Over AI Studio?

| Feature | Gemini API (AI Studio) | Vertex AI |
|---------|----------------------|-----------|
| Auth | API Key | Service Account / IAM |
| Data handling | May use data for training | Your data stays in your project |
| Network | Public internet | Private (VPC-SC supported) |
| Compliance | Limited | SOC2, HIPAA, ISO 27001, FedRAMP |
| Audit logging | None | Full Cloud Audit Logs |
| SLA | No SLA | 99.9% uptime SLA |
| Best for | Personal prototyping | Enterprise / team work |

### How ADK Connects to Vertex AI

```python
# These 4 environment variables tell ADK to use Vertex AI:
os.environ["GOOGLE_GENAI_USE_VERTEXAI"]       = "True"
os.environ["GOOGLE_CLOUD_PROJECT"]             = "your-project-id"
os.environ["GOOGLE_CLOUD_LOCATION"]            = "us-central1"
os.environ["GOOGLE_APPLICATION_CREDENTIALS"]   = "/path/to/sa-key.json"

# After setting these, ADK connects to Vertex AI automatically:
agent = Agent(model="gemini-2.5-flash")   # No extra credentials code needed
```

---

## 6. Service Account Authentication

### What Is a Service Account?

A **Service Account** is a special type of Google account intended to represent a **non-human user** (your application) that needs to authenticate to Google APIs. It has its own email address (e.g., `my-agent@my-project.iam.gserviceaccount.com`).

### Authentication Flow

```
.env file                          Google Cloud
─────────────────────              ────────────────────────
GOOGLE_APPLICATION_CREDENTIALS     IAM validates:
= path/to/sa-key.json              - Is SA known?
                                   - Does SA have aiplatform.user?
Your Python code                   - Is request from valid token?
  └─ load_dotenv()                          ↓
  └─ google.auth.default()         Access Granted
  └─ Reads SA JSON                          ↓
  └─ Creates OAuth2 token           Gemini API response
  └─ Attaches to all API calls      returned to agent
```

### Minimum Required IAM Role

```
roles/aiplatform.user
```

This grants the service account permission to call Vertex AI APIs (including Gemini).

### Creating a Service Account (GCP Console)

```
GCP Console
  → IAM & Admin
  → Service Accounts
  → Create Service Account
      Name: adk-agent-sa
      Role: Vertex AI User (roles/aiplatform.user)
      → Keys tab → Add Key → JSON → Download
```

### Security Rules (Non-Negotiable)

1. **Never commit the SA JSON file to Git** — it is a credential
2. **Never commit `.env` files** — they reference the credential
3. **Never log or print credentials** in code
4. **Never share the SA key file** via email, Slack, or Teams
5. Use different service accounts for dev and production environments
6. Rotate keys every 90 days (or use Workload Identity for production)

### ADK Code Pattern (What All 3 Demos Use)

```python
from dotenv import load_dotenv
load_dotenv()   # Reads .env file → sets env vars → ADK picks them up

from google.adk.agents import Agent

agent = Agent(
    name="my_agent",
    model="gemini-2.5-flash",
    instruction="...",
)
# ADK automatically uses GOOGLE_APPLICATION_CREDENTIALS via
# Application Default Credentials (ADC) — no explicit credential code needed
```

---

## 7. Full Picture — How It All Connects

```
┌─────────────────────────────────────────────────────────────────────┐
│                         Your Request                                 │
│                   "What is the weather in London?"                   │
└──────────────────────────────┬──────────────────────────────────────┘
                               ↓
┌──────────────────────────────▼──────────────────────────────────────┐
│                        ADK Runner                                    │
│              Manages session, streams events, loops                  │
└──────────────────────────────┬──────────────────────────────────────┘
                               ↓
┌──────────────────────────────▼──────────────────────────────────────┐
│                    LlmAgent (weather_agent)                          │
│      instruction: "Use tools to answer weather questions"            │
│      tools: [get_weather]                                            │
│                                                                      │
│   ReAct Loop:                                                        │
│   REASON → "Need weather data" → ACT → get_weather("London")        │
│   OBSERVE → {"temp": 15°C, "conditions": "Rainy"}                   │
│   REASON → "Have enough data" → RESPOND → "It's 15°C and rainy..."  │
└──────┬────────────────────────────────────────────┬─────────────────┘
       ↓ (tool call)                                ↓ (LLM call)
┌──────▼──────────┐                    ┌────────────▼────────────────┐
│  get_weather()  │                    │      Vertex AI API           │
│  Python function│                    │    gemini-2.5-flash          │
│  (or MCP tool)  │                    │  Auth: Service Account       │
└─────────────────┘                    └─────────────────────────────┘
```

---

## Glossary

| Term | Definition |
|------|------------|
| **LLM** | Large Language Model — AI trained on text data to understand and generate language |
| **Token** | Basic unit processed by an LLM (~¾ of a word) |
| **Context Window** | Max tokens the model processes at once (Gemini 2.5 Flash: 1M) |
| **Temperature** | Sampling randomness. 0=focused, 1=creative |
| **Prompt** | Full input to LLM = system prompt + history + user message |
| **Hallucination** | Model generating plausible but factually wrong content |
| **Agent** | LLM + memory + tools + planning loop that autonomously completes tasks |
| **Tool** | A function the agent can call to interact with the real world |
| **ReAct** | Reason+Act loop: Reason → Act (tool) → Observe → Repeat |
| **MCP** | Model Context Protocol — open standard for agent-tool communication |
| **ADK** | Google's Python framework for building production AI agents |
| **Vertex AI** | Google Cloud platform hosting Gemini with enterprise security |
| **Service Account** | GCP app identity for authentication (no personal credentials) |
| **IAM** | Identity and Access Management — GCP's permission system |
| **venv** | Python virtual environment — isolated packages per project |
| **RAG** | Retrieval Augmented Generation — retrieve docs + include in prompt |
| **Embedding** | Numerical vector representing semantic meaning of text |
| **Fine-tuning** | Training a model further on domain-specific data |
| **ADC** | Application Default Credentials — how Google auth finds credentials automatically |
| **adk web** | ADK's built-in browser UI for testing agents locally |
