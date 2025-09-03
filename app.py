import streamlit as st
from transformers import pipeline

# Load summarization model
summarizer = pipeline("summarization", device=-1)

# App UI
st.title("AI Text Summarizer ✨")
st.write("Paste any text below and get a short summary.")

# Text input
text = st.text_area("Enter your text here:")

# Button
if st.button("Summarize"):
    if text.strip() != "":
        summary = summarizer(text, max_length=50, min_length=25, do_sample=False)
        st.subheader("Summary:")
        st.write(summary[0]['summary_text'])
    else:
        st.warning("Please enter some text to summarize.")