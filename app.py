from pathlib import Path

import streamlit as st

from sentiment import analyze_sentiment
from summarizer import summarize_text

LOGO_PATH = Path(__file__).parent / "assets" / "textbrevity-logo.png"

st.set_page_config(
    page_title="TextBrevity",
    page_icon=str(LOGO_PATH),
    layout="wide",
)

brand, intro = st.columns([1, 6], vertical_alignment="center")
with brand:
    st.image(str(LOGO_PATH), width=96)
with intro:
    st.title("TextBrevity")
    st.caption("Turn long text into clear, useful summaries.")

st.write("Paste your text below and get a concise summary instantly.")
text_input = st.text_area("Enter text to summarize:", height=200)

model_choice = st.selectbox(
    "Choose summarization model:",
    [
        "facebook/bart-large-cnn",
        "t5-small",
        "sshleifer/distilbart-cnn-12-6",
        "google/pegasus-xsum",
    ],
)

max_len = st.slider("Maximum summary length", 50, 10000, 130)
min_len = st.slider("Minimum summary length", 20, 200, 30)
analyze = st.checkbox("Also analyze sentiment")

if st.button("Generate Summary"):
    if text_input.strip():
        with st.spinner("Summarizing..."):
            summary = summarize_text(text_input, model_choice, max_len, min_len)
            st.subheader("Summary")
            st.write(summary)

            if analyze:
                st.subheader("Sentiment")
                st.write(analyze_sentiment(text_input))

            st.download_button(
                label="Download Summary",
                data=summary,
                file_name="summary.txt",
                mime="text/plain",
            )
    else:
        st.warning("Please enter some text first.")
