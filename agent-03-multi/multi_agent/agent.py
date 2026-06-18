"""
multi_agent/agent.py
====================
Agent 03 — Multi-Agent System (ADK Web Compatible)

Demonstrates a hierarchical multi-agent pattern:
  Orchestrator Agent
      ├── research_agent  → AI/tech knowledge + time
      ├── math_agent      → calculations
      └── writing_agent   → formatting and summarization

The orchestrator delegates to specialists using AgentTool.
Each specialist is itself a full ADK Agent — with its own
model, instruction, and tools.

Run via ADK web UI:
    cd agent-03-multi
    adk web
    → Open http://localhost:8000 → select 'multi_agent'

Run via CLI:
    cd agent-03-multi
    python run_demo.py
"""

import os
import math
import datetime
from dotenv import load_dotenv

load_dotenv()

from google.adk.agents import Agent
from google.adk.tools import agent_tool


# ─── Shared Tool Functions ────────────────────────────────────────────────────

def calculate(expression: str) -> dict:
    """Evaluate a mathematical expression safely.

    Args:
        expression: Math expression. Examples: '2+2', 'sqrt(144)', '10*pi', '2**10'.
                   Supports: +,-,*,/,**, sqrt, abs, log, log10, sin, cos, tan, pi, e

    Returns:
        Dictionary with expression and result, or error.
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
        return {"expression": expression, "result": result}
    except Exception as exc:
        return {"expression": expression, "error": str(exc)}


def get_current_time() -> dict:
    """Get the current date and time.

    Returns:
        Dictionary with date, time, and day of week.
    """
    now = datetime.datetime.now()
    return {
        "date": now.strftime("%Y-%m-%d"),
        "time": now.strftime("%H:%M:%S"),
        "day": now.strftime("%A"),
    }


def get_ai_knowledge(topic: str) -> dict:
    """Look up information about an AI or technology topic.

    Args:
        topic: Topic to research. Examples: transformer, attention, gemini,
               vertex ai, RAG, embedding, fine-tuning, agent, MCP, ADK.

    Returns:
        Dictionary with topic explanation.
    """
    knowledge = {
        "transformer": "The neural architecture behind all modern LLMs. Uses self-attention so every token can relate to every other token simultaneously — enabling understanding of complex language patterns and long-range dependencies.",
        "attention": "Self-attention lets each token 'attend to' all other tokens, learning which parts of the context are relevant. This is the breakthrough that enabled LLMs to understand language at scale.",
        "gemini": "Google's flagship multimodal AI model family (text, images, audio, video). Gemini 2.0 Flash is fast and cost-effective with a 1M token context window — ideal for agentic applications.",
        "vertex ai": "Google Cloud's managed AI platform hosting Gemini models with enterprise-grade security (SOC2, HIPAA, ISO), audit logging, VPC-SC support, SLA, and per-project data isolation.",
        "rag": "Retrieval Augmented Generation: retrieve semantically similar documents from a vector database and inject them into the LLM prompt. Grounds the model in real data, reducing hallucinations.",
        "embedding": "Dense numerical vectors representing semantic meaning. Texts with similar meaning have similar embeddings (close in vector space). Powers semantic search and RAG retrieval.",
        "fine-tuning": "Additional supervised training of a pre-trained model on domain-specific examples. Specializes the model's knowledge or style while preserving its general capabilities.",
        "agent": "An AI agent combines an LLM with memory, tools, and a planning loop (ReAct: Reason→Act→Observe). It autonomously breaks down goals and executes multi-step tasks.",
        "mcp": "Model Context Protocol: an open standard enabling any MCP-compatible AI agent to connect to any MCP-compatible tool server. Like USB — standardized plug regardless of vendor.",
        "adk": "Google Agent Development Kit: open-source Python framework for production AI agents. Supports single agents, multi-agent orchestration, MCP, streaming, and Vertex AI natively.",
        "multi-agent": "A pattern where multiple specialized agents collaborate under an orchestrator. Each agent excels in its domain; the orchestrator routes tasks and synthesizes results.",
        "llm": "Large Language Model: transformer-based neural network trained on trillions of text tokens. Learns statistical language patterns to generate coherent, contextual text via token prediction.",
        "neural network": "Computing systems loosely inspired by biological brains. Composed of layers of parameterized mathematical functions. LLMs use transformers — a specific neural network architecture.",
        "prompt engineering": "The craft of designing effective inputs (prompts) to guide LLM behavior. Includes system prompts, few-shot examples, chain-of-thought instructions, and structured output formats.",
    }

    topic_lower = topic.lower().strip()
    for key, val in knowledge.items():
        if topic_lower == key or topic_lower in key or key in topic_lower:
            return {"topic": topic, "information": val, "found": True}

    return {
        "topic": topic,
        "found": False,
        "message": f"No specific entry for '{topic}'. Available: transformer, attention, Gemini, Vertex AI, RAG, embedding, fine-tuning, agent, MCP, ADK, multi-agent, LLM, neural network, prompt engineering.",
    }


# ─── Specialist Agent 1: Research Agent ──────────────────────────────────────

research_agent = Agent(
    name="research_agent",
    model="gemini-2.5-flash",
    instruction="""
    You are a technical AI research specialist.

    Your role: Answer factual and conceptual questions about AI, ML, and technology.

    Guidelines:
    - Use get_ai_knowledge to look up technical topics before answering
    - Use get_current_time when time/date context is relevant
    - Provide accurate, educational responses (2-4 sentences per concept)
    - Reference the tool result in your answer
    - If a topic isn't in the knowledge base, say so and answer from your training

    Tone: Professional, educational, precise. This is a KT session.
    """,
    tools=[get_ai_knowledge, get_current_time],
)


# ─── Specialist Agent 2: Math Agent ──────────────────────────────────────────

math_agent = Agent(
    name="math_agent",
    model="gemini-2.5-flash",
    instruction="""
    You are a mathematical computation specialist.

    Your role: Handle all calculation and quantitative analysis requests.

    Guidelines:
    - ALWAYS use the calculate tool — never compute in your head
    - Show the expression used before showing the result
    - Explain the mathematical meaning of the result
    - Handle conversions and formula applications (area, volume, statistics)
    - If the expression fails, simplify and retry with the tool

    Format: Expression → Calculation → Result → Interpretation
    """,
    tools=[calculate],
)


# ─── Specialist Agent 3: Writing Agent ───────────────────────────────────────

writing_agent = Agent(
    name="writing_agent",
    model="gemini-2.5-flash",
    instruction="""
    You are a technical writing and communication specialist.

    Your role: Format, summarize, and structure technical content for clarity.

    Guidelines:
    - Structure responses with clear headers, bullet points, or numbered lists
    - Translate technical jargon into plain language when asked
    - Create concise summaries that preserve the key information
    - Use comparison tables when comparing multiple concepts
    - Keep the target audience (developers in a KT session) in mind

    Style: Clear, well-organized, scannable. Use markdown formatting.
    """,
    tools=[],  # Writing agent focuses on formatting, not data retrieval
)


# ─── Orchestrator Agent (root_agent) ─────────────────────────────────────────
#
# The orchestrator uses other agents as tools via AgentTool.
# It analyzes requests and routes them to the most suitable specialist.
# It can also call multiple specialists and combine their outputs.
#

root_agent = Agent(
    name="multi_agent",
    model="gemini-2.5-flash",
    instruction="""
    You are an intelligent orchestrator managing a team of AI specialists.

    Your team:
    - research_agent : AI/technology knowledge, factual questions, time/date
    - math_agent     : calculations, formulas, numeric conversions, math expressions
    - writing_agent  : formatting, summarization, structuring, plain-language rewrites

    Your workflow:
    1. Analyze the user's request carefully
    2. Identify which specialist(s) can best handle each part
    3. Delegate to specialist(s) by calling them as tools
    4. Synthesize their responses into one unified, helpful answer

    Delegation rules:
    - Delegate ALL math/calculation tasks to math_agent — never compute yourself
    - Delegate ALL AI/tech knowledge questions to research_agent
    - Delegate formatting/summarization tasks to writing_agent
    - For multi-part questions, use multiple specialists in sequence
    - Be transparent: briefly note which specialist helped with what

    Context: This is a KT demo showing multi-agent coordination via Google ADK.
    """,
    tools=[
        agent_tool.AgentTool(agent=research_agent),
        agent_tool.AgentTool(agent=math_agent),
        agent_tool.AgentTool(agent=writing_agent),
    ],
)
