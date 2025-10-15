# app.py
import streamlit as st
from summarizer import summarize_text
from sentiment import analyze_sentiment

# Streamlit app configuration
st.set_page_config(page_title="TextBrevity", layout="wide")
st.title("🧠 TextBrevity — Free AI Text Summarizer")

# User input section
st.write("Paste your text below and get a concise summary instantly.")
text_input = st.text_area("Enter text to summarize:", height=200)

# Optional controls
model_choice = st.selectbox(
    "Choose summarization model:",
    ["facebook/bart-large-cnn", "t5-small", "sshleifer/distilbart-cnn-12-6", "google/pegasus-xsum"]
)

max_len = st.slider("Maximum summary length", 50, 10000, 130)
min_len = st.slider("Minimum summary length", 20, 200, 30)

analyze = st.checkbox("Also analyze sentiment")

# Generate summary button
if st.button("Generate Summary"):
    if text_input.strip():
        with st.spinner("Summarizing..."):
            summary = summarize_text(text_input, model_choice, max_len, min_len)
            st.subheader("📝 Summary:")
            st.write(summary)

            if analyze:
                st.subheader("💬 Sentiment:")
                sentiment = analyze_sentiment(text_input)
                st.write(sentiment)

            # Option to download summary
            st.download_button(
                label="📥 Download Summary",
                data=summary,
                file_name="summary.txt",
                mime="text/plain"
            )
    else:
        st.warning("Please enter some text first.")
