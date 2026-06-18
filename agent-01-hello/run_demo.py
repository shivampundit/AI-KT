"""
Agent 01 — Hello Agent: CLI Demo Runner
========================================
Demonstrates the core ADK workflow:
  Agent → Runner → Session → Message → Response

Run from agent-01-hello/:
    python run_demo.py

What this shows:
  1. How to load credentials from .env
  2. How to define an Agent (model + instruction)
  3. How to set up Runner and InMemorySessionService
  4. How to send messages and read streamed events
  5. How conversation history is maintained across turns
"""

import os
from dotenv import load_dotenv

# ─── Step 1: Load credentials ────────────────────────────────────────────────
# load_dotenv() reads the .env file in the current directory
# and sets the 4 environment variables ADK needs to connect to Vertex AI
load_dotenv()

print("=" * 60)
print("AGENT 01 — Hello Agent Demo")
print("=" * 60)
print(f"Project  : {os.getenv('GOOGLE_CLOUD_PROJECT')}")
print(f"Location : {os.getenv('GOOGLE_CLOUD_LOCATION')}")
print(f"Model    : gemini-2.5-flash  (via Vertex AI)")
print("=" * 60)

# ─── Step 2: Import ADK components ───────────────────────────────────────────
# These imports happen after load_dotenv() so credentials are already set
from google.adk.agents import Agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai.types import Content, Part

# ─── Step 3: Define the Agent ────────────────────────────────────────────────
# An Agent is the combination of:
#   - A model (the LLM backend — Gemini 2.0 Flash on Vertex AI)
#   - An instruction (system prompt — tells the LLM who it is and how to behave)
#   - Tools (functions it can call — none in this demo)
print("\n[Step 1] Creating Agent...")
agent = Agent(
    name="hello_agent",
    model="gemini-2.5-flash",
    instruction="""
    You are a friendly and concise AI assistant in a KT session on
    Google ADK + Vertex AI. Keep answers to 2-3 sentences.
    Be warm, educational, and enthusiastic about AI.
    """,
)
print(f"          Agent '{agent.name}' created ✓")

# ─── Step 4: Create Session Service ──────────────────────────────────────────
# InMemorySessionService stores the conversation history in RAM.
# Every message and response is stored here so the agent has memory.
# For production, replace with DatabaseSessionService (Firestore, PostgreSQL, etc.)
print("\n[Step 2] Creating SessionService (InMemory)...")
session_service = InMemorySessionService()
print("          SessionService created ✓")

# ─── Step 5: Create the Runner ───────────────────────────────────────────────
# Runner orchestrates the agent execution loop:
#   - Takes user input
#   - Sends to the LLM with current session history
#   - Handles tool calls (if any)
#   - Streams events back (text chunks, tool calls, final response)
#   - Updates session history
print("\n[Step 3] Creating Runner...")
runner = Runner(
    agent=agent,
    app_name="hello_app",
    session_service=session_service,
)
print("          Runner created ✓")

# ─── Step 6: Create a Session ────────────────────────────────────────────────
# A session represents one user's conversation thread.
# The session_id links all messages in the same conversation.
# Multiple users can have separate sessions simultaneously.
print("\n[Step 4] Creating Session for user 'kt_user'...")
session = session_service.create_session(
    app_name="hello_app",
    user_id="kt_user",
)
print(f"          Session created — ID: {session.id[:16]}... ✓")

# ─── Helper: Send a message and get response ─────────────────────────────────
def chat(user_message: str) -> str:
    """
    Send a message to the agent and return the final response.

    runner.run() returns a generator of Event objects.
    Events can be:
      - Partial text chunks (streaming)
      - Tool call events (when agent calls a function)
      - Tool result events (function return value)
      - Final response event (is_final_response() == True)

    We loop through all events and capture the final response.
    """
    print(f"\n{'─' * 55}")
    print(f"  You: {user_message}")

    final_response = ""
    for event in runner.run(
        user_id="kt_user",
        session_id=session.id,
        new_message=Content(
            role="user",
            parts=[Part(text=user_message)]
        ),
    ):
        if event.is_final_response():
            if event.content and event.content.parts:
                final_response = event.content.parts[0].text

    print(f"Agent: {final_response}")
    return final_response

# ─── Demo Conversations ───────────────────────────────────────────────────────
print("\n" + "=" * 60)
print("DEMO — Multi-Turn Conversation with Memory")
print("=" * 60)

print("\n--- Turn 1: Introduction ---")
chat("Hello! Can you introduce yourself and tell me what you are?")

print("\n--- Turn 2: Follow-up (agent uses conversation history) ---")
chat("What technology powers you? Tell me about Vertex AI in one sentence.")

print("\n--- Turn 3: Test memory / context ---")
chat("Based on what you told me earlier, what framework was used to build you?")

print("\n--- Turn 4: AI concept question ---")
chat("In 2-3 sentences, what is the difference between a simple LLM call and an AI agent?")

print("\n" + "=" * 60)
print("DEMO COMPLETE")
print()
print("Key ADK concepts shown:")
print("  Agent   = model + instruction (no tools here)")
print("  Runner  = orchestrates the LLM call loop")
print("  Session = stores conversation history across turns")
print("  Content = the message format (role + parts)")
print("  Event   = what runner.run() yields (use is_final_response())")
print()
print("Next demo: agent-02-tools/  →  Agent with Tools")
print("=" * 60)
