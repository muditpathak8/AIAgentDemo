from langchain_openai import ChatOpenAI
import streamlit as st

st.title("Ask anything to ChatOpenAI")

with st.sidebar:
    st.title("Provide your OpenAI API Key")
    OPEN_API_KEY = st.text_input("OpenAI API Key", type="password")

if not OPEN_API_KEY:
    st.info("Please provide your OpenAI API Key to proceed.")
    st.stop()

llm = ChatOpenAI(model="gpt-4o", api_key=OPEN_API_KEY)

question = st.text_input("Enter your question for the AI model:")

if question:
    response = llm.invoke(question)
    st.write(response.content)
