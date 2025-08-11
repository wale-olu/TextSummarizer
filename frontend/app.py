import streamlit as st
import requests

st.title("LLaMA Text Summarizer")

user_input = st.text_area("Enter your text here:")

if st.button("Summarize"):
    response = requests.post(
        "http://localhost:8000/summarize/",
        data={"text": user_input}
    )
    if response.status_code == 200:
        summary = response.json().get("summary", "No summary returned.")
    else:
        summary = f"Error: {response.status_code} - {response.text}"

    st.subheader("Summary:")
    st.write(summary)
