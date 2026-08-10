import streamlit as st
from swarm import Swarm
from openai import OpenAI

from agents import (
    research_agent,
    analysis_agent,
    summary_agent
)

# Page configuration
st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🔎",
    layout="wide"
)

st.title("🔎 AI Research Assistant")
st.write("Research, analyze, and summarize a topic using Swarm AI and Ollama.")

# Connect to local Ollama
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

# Create Swarm client
swarm_client = Swarm(client=client)

topic = st.text_input(
    "Enter Research Topic",
    placeholder="e.g. Swarm AI"
)

if st.button("Generate Research Report", type="primary"):
    if not topic.strip():
        st.warning("Please enter a research topic.")
    else:
        try:
            with st.spinner("Research Agent is working..."):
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

            with st.spinner("Analysis Agent is working..."):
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

            with st.spinner("Summary Agent is working..."):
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

            st.success("Research report generated successfully!")

            st.subheader("📚 Research")
            st.write(research)

            st.subheader("📊 Analysis")
            st.write(analysis)

            st.subheader("📝 Summary")
            st.write(summary)

        except Exception as e:
            st.error("An error occurred while generating the report.")
            st.code(str(e))
            st.info(
                "Make sure Ollama is running and the llama3.2 model is available."
            )
