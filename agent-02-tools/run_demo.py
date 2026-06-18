"""
Agent 02 — Tools Agent: CLI Demo Runner
=========================================
Demonstrates how ADK agents use tools (Python functions):
  - LLM receives tool schema (name, params, description) via function docstrings
  - LLM autonomously decides WHEN to call which tool
  - Tool results are fed back into the LLM context
  - LLM synthesizes the final answer using tool output

Tools in this demo:
  1. get_current_datetime  — returns real date/time
  2. convert_temperature   — converts between °C, °F, K
  3. calculate             — safe math evaluator (sqrt, pi, log...)
  4. get_tech_definition   — AI/tech glossary lookup

Run from agent-02-tools/:
    python run_demo.py
"""

import os
from dotenv import load_dotenv

load_dotenv()

print("=" * 60)
print("AGENT 02 — Agent with Tools Demo")
print("=" * 60)
print(f"Project  : {os.getenv('GOOGLE_CLOUD_PROJECT')}")
print(f"Location : {os.getenv('GOOGLE_CLOUD_LOCATION')}")
print(f"Model    : gemini-2.5-flash  (via Vertex AI)")
print("=" * 60)

# Import after load_dotenv()
from google.adk.agents import Agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai.types import Content, Part

# Import tools and agent from the package
from tools_agent.agent import (
    root_agent,
    get_current_datetime,
    convert_temperature,
    calculate,
    get_tech_definition,
)

print(f"\nTools registered with agent:")
for tool in [get_current_datetime, convert_temperature, calculate, get_tech_definition]:
    print(f"  • {tool.__name__}")

# ─── Runner & Session ─────────────────────────────────────────────────────────
session_service = InMemorySessionService()
runner = Runner(
    agent=root_agent,
    app_name="tools_app",
    session_service=session_service,
)
session = session_service.create_session(app_name="tools_app", user_id="kt_user")


# ─── Chat with Tool Call Visibility ──────────────────────────────────────────
def chat(user_message: str) -> str:
    """
    Send a message and display tool call / tool result events.

    The event stream from runner.run() shows the agent's full reasoning:
      [text]              → LLM generating text
      [function_call]     → LLM decided to call a tool
      [function_response] → tool returned a result to the LLM
      [final_response]    → LLM's complete answer
    """
    print(f"\n{'─' * 55}")
    print(f"  You: {user_message}")
    print(f"{'─' * 55}")

    final_response = ""
    for event in runner.run(
        user_id="kt_user",
        session_id=session.id,
        new_message=Content(role="user", parts=[Part(text=user_message)]),
    ):
        # Inspect each event's content parts
        if hasattr(event, "content") and event.content:
            for part in event.content.parts:
                # LLM called a tool
                if hasattr(part, "function_call") and part.function_call:
                    fc = part.function_call
                    args = dict(fc.args) if fc.args else {}
                    print(f"  → [TOOL CALL] {fc.name}({args})")
                # Tool returned a result
                if hasattr(part, "function_response") and part.function_response:
                    fr = part.function_response
                    resp = dict(fr.response) if fr.response else {}
                    print(f"  ← [TOOL RESULT] {fr.name} → {resp}")

        if event.is_final_response():
            if event.content and event.content.parts:
                final_response = event.content.parts[0].text

    print(f"\nAgent: {final_response}")
    return final_response


# ─── Demo Conversations ───────────────────────────────────────────────────────
print("\n" + "=" * 60)
print("DEMO — Tools in Action")
print("Watch the [TOOL CALL] and [TOOL RESULT] trace lines")
print("=" * 60)

print("\n--- Demo 1: DateTime Tool ---")
print("(Agent uses get_current_datetime to answer)")
chat("What is today's date and what day of the week is it?")

print("\n--- Demo 2: Temperature Conversion Tool ---")
print("(Agent uses convert_temperature with calculated values)")
chat("Convert body temperature 98.6°F to Celsius and Kelvin.")

print("\n--- Demo 3: Math Calculator Tool ---")
print("(Agent uses calculate — never guesses math)")
chat("What is the square root of 256, multiplied by pi? Round to 4 decimal places.")

print("\n--- Demo 4: Tech Glossary Tool ---")
print("(Agent uses get_tech_definition for each term)")
chat("Can you look up and explain: MCP, ADK, and Service Account?")

print("\n--- Demo 5: Multi-Tool in One Turn ---")
print("(Agent chains multiple tool calls autonomously)")
chat("What time is it right now? Also, what is log base 10 of 1000? And what does RAG mean?")

print("\n" + "=" * 60)
print("DEMO COMPLETE")
print()
print("Key ADK tool concepts shown:")
print("  Tool     = Python function with type hints + docstring")
print("  Schema   = ADK auto-generates from function signature")
print("  Decision = LLM decides when/how to call tools autonomously")
print("  Chaining = Multiple tools can be called in one conversation turn")
print("  Events   = function_call and function_response in the event stream")
print()
print("Next demo: agent-03-multi/  →  Multi-Agent System")
print("=" * 60)
