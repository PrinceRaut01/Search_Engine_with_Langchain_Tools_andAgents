import streamlit as st
import requests

st.set_page_config(page_title="AI Search Engine", layout="centered")
st.title("AI Search Engine by Prince Raut")
st.caption("Backend: FastAPI | AI: OpenAI")

query = st.text_input("Ask your question")

if st.button("Search"):
    if query:
        with st.spinner("Iam Giving you one of the best answer for your Question....."):
            response = requests.post(
                "http://127.0.0.1:8000/search",
                json={"query": query}
            )
            result = response.json()
        st.subheader("Answer")
        st.write(result["answer"])
    else:
        st.warning("Please enter a question")
