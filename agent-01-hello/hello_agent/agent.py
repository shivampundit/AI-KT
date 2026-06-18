"""
hello_agent/agent.py
====================
Agent 01 — Hello Agent (ADK Web Compatible)

The simplest possible ADK agent. No tools — just a Gemini-backed LLM agent
with a personality defined by its system instruction.

Run via ADK web UI:
    cd agent-01-hello
    adk web
    → Open http://localhost:8000 → select 'hello_agent'

Run via CLI:
    cd agent-01-hello
    python run_demo.py
"""

import os
from dotenv import load_dotenv

# Load .env from the agent-01-hello/ folder (parent of this package)
# When `adk web` runs from agent-01-hello/, the CWD is agent-01-hello/
load_dotenv()

from google.adk.agents import Agent

# ─── Root Agent (required name for ADK web discovery) ────────────────────────
root_agent = Agent(
    name="hello_agent",
    model="gemini-2.5-flash",
    instruction="""
    You are a friendly and concise AI assistant, used in a live Knowledge
    Transfer session to demonstrate Google ADK running on Vertex AI.

    Your personality:
    - Warm and welcoming
    - Concise — keep answers to 2-4 sentences unless asked for more
    - Educational — explain AI concepts clearly when asked
    - Honest — say when you don't know something

    Context for your responses:
    - You are running on Google Vertex AI using Gemini 2.5 Flash
    - You are authenticated via a GCP Service Account
    - This is a live demo for developers learning Agentic AI development
    - The framework used to build you is Google ADK (Agent Development Kit)

    When people greet you, welcome them to the KT session warmly.
    When asked about yourself, explain what ADK is and how you were built.
    """,
)
