from swarm import Swarm
from openai import OpenAI

from agents import (
    research_agent,
    analysis_agent,
    summary_agent
)

# Connect to Ollama
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

# Create Swarm client
swarm_client = Swarm(client=client)

print("=" * 50)
print("        AI RESEARCH ASSISTANT")
print("=" * 50)

topic = input("\nEnter Research Topic: ")

# -----------------------------
# Research Agent
# -----------------------------
research_response = swarm_client.run(
    agent=research_agent,
    messages=[
        {
            "role": "user",
            "content": topic
        }
    ],
    model_override="llama3.2"
)
research = research_response.messages[-1]["content"]

# -----------------------------
# Analysis Agent
# -----------------------------
analysis_response = swarm_client.run(
    agent=analysis_agent,
    messages=[
        {
            "role": "user",
            "content": research
        }
    ],
    model_override="llama3.2"
)

analysis = analysis_response.messages[-1]["content"]

# -----------------------------
# Summary Agent
# -----------------------------
summary_response = swarm_client.run(
    agent=summary_agent,
    messages=[
        {
            "role": "user",
            "content": research + "\n\n" + analysis
        }
    ],
    model_override="llama3.2"
)

summary = summary_response.messages[-1]["content"]

print("\n")
print("=" * 50)
print("RESEARCH REPORT")
print("=" * 50)

print("\nRESEARCH\n")
print(research)

print("\nANALYSIS\n")
print(analysis)

print("\nSUMMARY\n")
print(summary)