"""
Agent 03 — Multi-Agent System: CLI Demo Runner
================================================
Demonstrates hierarchical multi-agent coordination:
  - Orchestrator analyzes requests and routes to specialists
  - research_agent handles AI/tech knowledge questions
  - math_agent handles all calculations
  - writing_agent handles formatting and summarization
  - Agents are called via AgentTool (agents as tools)

Run from agent-03-multi/:
    python run_demo.py
"""

import os
from dotenv import load_dotenv

load_dotenv()

print("=" * 60)
print("AGENT 03 — Multi-Agent System Demo")
print("=" * 60)
print(f"Project  : {os.getenv('GOOGLE_CLOUD_PROJECT')}")
print(f"Location : {os.getenv('GOOGLE_CLOUD_LOCATION')}")
print(f"Model    : gemini-2.5-flash  (via Vertex AI)")
print("=" * 60)
print()
print("Architecture:")
print("  Orchestrator (multi_agent)")
print("      ├── research_agent  [get_ai_knowledge, get_current_time]")
print("      ├── math_agent      [calculate]")
print("      └── writing_agent   [no tools — formatting only]")

from google.adk.agents import Agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai.types import Content, Part

from multi_agent.agent import root_agent, research_agent, math_agent, writing_agent

# ─── Runner & Session ─────────────────────────────────────────────────────────
session_service = InMemorySessionService()
runner = Runner(
    agent=root_agent,
    app_name="multi_agent_app",
    session_service=session_service,
)
session = session_service.create_session(app_name="multi_agent_app", user_id="kt_user")

# Sub-agent names for delegation tracking
SPECIALIST_NAMES = {research_agent.name, math_agent.name, writing_agent.name}


# ─── Chat with Delegation Visibility ─────────────────────────────────────────
def chat(user_message: str) -> str:
    """
    Send a message to the orchestrator and display delegation events.

    When the orchestrator calls a sub-agent, it shows as a function_call
    event with the sub-agent's name. This makes the routing transparent.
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
        if hasattr(event, "content") and event.content:
            for part in event.content.parts:
                if hasattr(part, "function_call") and part.function_call:
                    fc = part.function_call
                    if fc.name in SPECIALIST_NAMES:
                        print(f"  🤝 Orchestrator → delegates to: [{fc.name}]")
                    else:
                        print(f"  🔧 Tool call: {fc.name}({dict(fc.args) if fc.args else {}})")

        if event.is_final_response():
            if event.content and event.content.parts:
                final_response = event.content.parts[0].text

    print(f"\nOrchestrator: {final_response}")
    return final_response


# ─── Demo Conversations ───────────────────────────────────────────────────────
print("\n" + "=" * 60)
print("DEMO — Multi-Agent Delegation in Action")
print("Watch for '🤝 delegates to' — this is the routing happening")
print("=" * 60)

print("\n--- Demo 1: Routes to research_agent ---")
chat("What is the transformer architecture and why is it fundamental to modern LLMs?")

print("\n--- Demo 2: Routes to math_agent ---")
chat("What is 2 to the power of 32? And what is the square root of that result rounded to 2 decimal places?")

print("\n--- Demo 3: Multi-specialist — research + math ---")
chat("Explain what a neural network is, and calculate how many parameters 175 billion multiplied by 4 bytes equals in gigabytes.")

print("\n--- Demo 4: research + writing ---")
chat("Explain RAG vs fine-tuning, then give me a formatted comparison table of when to use each.")

print("\n--- Demo 5: All three specialists ---")
chat("What is an embedding? Also calculate the cosine of 45 degrees in radians (pi/4). Then format both answers in a clean summary.")

print("\n" + "=" * 60)
print("DEMO COMPLETE")
print()
print("Key multi-agent concepts shown:")
print("  AgentTool    = wraps an Agent so another Agent can call it")
print("  Orchestrator = analyzes requests and routes to specialists")
print("  Delegation   = function_call event with sub-agent name")
print("  Specialization = each agent excels in its domain")
print("  Synthesis    = orchestrator combines specialist outputs")
print()
print("All 3 agent demos complete! Ready for Q&A.")
print("Run 'adk web' from any agent folder to use the browser UI.")
print("=" * 60)
