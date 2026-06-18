"""
tools_agent/agent.py
====================
Agent 02 — Agent with Tools (ADK Web Compatible)

Demonstrates how to give an agent real capabilities through tools.
Tools are regular Python functions — the LLM automatically decides
when and how to call them based on the user's request.

Tools included:
  - get_current_datetime  → real date/time
  - convert_temperature   → unit conversion (°C / °F / K)
  - calculate             → safe math evaluator
  - get_tech_definition   → AI/tech glossary lookup

Run via ADK web UI:
    cd agent-02-tools
    adk web
    → Open http://localhost:8000 → select 'tools_agent'

Run via CLI:
    cd agent-02-tools
    python run_demo.py
"""

import os
import math
import datetime
from dotenv import load_dotenv

load_dotenv()

from google.adk.agents import Agent


# ─── Tool 1: Current Date & Time ─────────────────────────────────────────────

def get_current_datetime() -> dict:
    """Get the current date and time.

    Returns:
        Dictionary with date, time, day of week, and ISO format timestamp.
    """
    now = datetime.datetime.now()
    return {
        "date": now.strftime("%Y-%m-%d"),
        "time": now.strftime("%H:%M:%S"),
        "day_of_week": now.strftime("%A"),
        "iso": now.isoformat(),
    }


# ─── Tool 2: Temperature Conversion ──────────────────────────────────────────

def convert_temperature(value: float, from_unit: str, to_unit: str) -> dict:
    """Convert a temperature value between Celsius, Fahrenheit, and Kelvin.

    Args:
        value: The numeric temperature value to convert.
        from_unit: Source unit — must be 'celsius', 'fahrenheit', or 'kelvin'.
        to_unit: Target unit — must be 'celsius', 'fahrenheit', or 'kelvin'.

    Returns:
        Dictionary with original and converted values, or an error message.
    """
    from_unit = from_unit.lower().strip()
    to_unit = to_unit.lower().strip()

    # Normalize to Celsius
    if from_unit == "celsius":
        c = value
    elif from_unit == "fahrenheit":
        c = (value - 32) * 5 / 9
    elif from_unit == "kelvin":
        c = value - 273.15
    else:
        return {"error": f"Unknown unit '{from_unit}'. Use celsius, fahrenheit, or kelvin."}

    # Convert to target
    if to_unit == "celsius":
        result = c
    elif to_unit == "fahrenheit":
        result = (c * 9 / 5) + 32
    elif to_unit == "kelvin":
        result = c + 273.15
    else:
        return {"error": f"Unknown unit '{to_unit}'. Use celsius, fahrenheit, or kelvin."}

    return {
        "original": f"{value} {from_unit}",
        "converted": f"{round(result, 4)} {to_unit}",
        "converted_value": round(result, 4),
    }


# ─── Tool 3: Math Calculator ──────────────────────────────────────────────────

def calculate(expression: str) -> dict:
    """Evaluate a safe mathematical expression and return the result.

    Args:
        expression: A math expression string. Examples:
                    '2 + 2', 'sqrt(144)', '10 * pi', '2 ** 10', 'log(100, 10)'
                    Supported: +, -, *, /, **, sqrt, abs, log, log10, sin, cos, tan, pi, e

    Returns:
        Dictionary with the expression and numeric result, or an error.
    """
    safe_globals = {
        "sqrt": math.sqrt, "abs": abs, "round": round,
        "log": math.log, "log10": math.log10, "pow": math.pow,
        "pi": math.pi, "e": math.e,
        "sin": math.sin, "cos": math.cos, "tan": math.tan,
        "__builtins__": {},
    }
    try:
        result = eval(expression, safe_globals)  # nosec: restricted safe_globals
        return {
            "expression": expression,
            "result": result,
            "formatted": f"{round(result, 8)}" if isinstance(result, float) else str(result),
        }
    except Exception as exc:
        return {"expression": expression, "error": str(exc)}


# ─── Tool 4: Tech Glossary ────────────────────────────────────────────────────

def get_tech_definition(term: str) -> dict:
    """Look up the definition of an AI or technology term.

    Args:
        term: The term to look up. Examples: LLM, agent, ADK, token, MCP,
              Vertex AI, RAG, embedding, fine-tuning, RLHF, venv, service account.

    Returns:
        Dictionary with the term, its definition, and whether it was found.
    """
    definitions = {
        "llm": "Large Language Model — a neural network trained on massive text data that learns to predict the next token, enabling it to understand and generate human language.",
        "token": "The basic unit an LLM processes. Roughly 3/4 of a word. 'tokenization' splits into ['token', 'ization']. LLMs count cost and context in tokens.",
        "agent": "An AI system combining an LLM with memory, tools, and a planning loop (ReAct) to autonomously complete multi-step tasks by reasoning and acting.",
        "tool": "A Python function registered with an agent. The LLM reads the function's docstring and type hints to know when and how to call it.",
        "mcp": "Model Context Protocol — an open standard (like USB for AI tools) enabling any MCP-compatible agent to communicate with any MCP-compatible tool server.",
        "adk": "Agent Development Kit — Google's open-source Python framework for building production AI agents with Gemini, Vertex AI, multi-agent support, and MCP.",
        "vertex ai": "Google Cloud's managed AI/ML platform. Hosts Gemini models with enterprise security (SOC2, HIPAA), audit logging, VPC support, and SLA.",
        "service account": "A GCP identity for applications (not humans) to authenticate to Google APIs. Uses a JSON key file. No personal credentials needed.",
        "venv": "Python virtual environment — isolated Python installation per project. Prevents package version conflicts. Created with 'python -m venv .venv'.",
        "rag": "Retrieval Augmented Generation — retrieve relevant documents from a vector DB and include them in the LLM prompt to ground responses in real data.",
        "embedding": "A dense numerical vector (list of floats) representing text's semantic meaning. Similar texts have similar embeddings. Used in semantic search.",
        "fine-tuning": "Additional supervised training of a pre-trained model on domain-specific data to specialize its knowledge or behavior.",
        "rlhf": "Reinforcement Learning from Human Feedback — training method using human preferences to align LLM outputs to be helpful, harmless, and honest.",
        "grounding": "Connecting LLM responses to authoritative data sources (web, databases) to reduce hallucinations and improve factual accuracy.",
        "react": "Reason+Act — the agent loop: Reason about what to do → Act (call tool) → Observe result → Reason again → Repeat until done.",
        "context window": "The maximum number of tokens an LLM can process in a single call. Gemini 2.0 Flash supports up to 1 million tokens (~750,000 words).",
        "temperature": "An LLM sampling parameter. 0 = always pick the most probable token (deterministic). 1+ = sample more randomly (creative but less precise).",
        "gemini": "Google's flagship multimodal AI model family. Gemini 2.0 Flash is optimized for speed, cost, and long context. Used in all ADK demos.",
        "hallucination": "When an LLM generates text that sounds plausible and confident but is factually incorrect. Mitigated by grounding, RAG, and tools.",
        "prompt": "The complete input sent to an LLM: system instruction + conversation history + current user message.",
        "session": "In ADK, a Session stores the conversation history for a specific user interaction. Managed by InMemorySessionService (dev) or DatabaseSessionService (prod).",
        "runner": "An ADK class that executes the agent loop: receives user input, calls the LLM, handles tool calls, streams events, and updates session state.",
    }

    term_lower = term.lower().strip()
    for key, val in definitions.items():
        if term_lower == key or term_lower in key or key in term_lower:
            return {"term": term, "definition": val, "found": True}
    return {
        "term": term,
        "found": False,
        "suggestion": "Try: LLM, token, agent, tool, MCP, ADK, Vertex AI, service account, venv, RAG, embedding, Gemini, hallucination, prompt, session, runner",
    }


# ─── Root Agent ───────────────────────────────────────────────────────────────

root_agent = Agent(
    name="tools_agent",
    model="gemini-2.5-flash",
    instruction="""
    You are a technical AI assistant with 4 tools available.

    Tools:
    - get_current_datetime: Get the current date and time
    - convert_temperature: Convert between Celsius, Fahrenheit, and Kelvin
    - calculate: Evaluate mathematical expressions (sqrt, pi, log, trig, etc.)
    - get_tech_definition: Look up AI and technology term definitions

    Rules:
    - ALWAYS use the appropriate tool when the question requires it
    - Never calculate math mentally — always use the calculate tool
    - Never guess dates/times — always use get_current_datetime
    - After calling a tool, incorporate the result naturally into your response
    - Explain what tool you used and why (this is a demo session)
    - Be concise but educational
    - If asked anything out of your scope, say you can only answer questions related to the tools and their functions and provide examples of what users can ask.

    Context: This is a KT session demonstrating Google ADK tool use.
    """,
    tools=[
        get_current_datetime,
        convert_temperature,
        calculate,
        get_tech_definition,
    ],
)
