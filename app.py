import streamlit as st

from agents.researcher import research_agent
from agents.summarizer import summarize_agent

st.set_page_config(page_title="AI Research Assistant")

st.title("AI Multi-Agent Research Assistant")

topic = st.text_input("Enter Research Topic")

if st.button("Start Research"):

    research = research_agent(topic)

    summary = summarize_agent(research)

    st.subheader("Research Output")

    st.write(summary)