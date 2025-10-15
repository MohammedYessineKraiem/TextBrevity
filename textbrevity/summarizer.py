# summarizer.py
import os
os.environ["TRANSFORMERS_NO_TF"] = "1"
os.environ["TRANSFORMERS_NO_JAX"] = "1"

from transformers import pipeline

def summarize_text(text: str, model_name="facebook/bart-large-cnn", max_len=130, min_len=30):
    """
    Summarize long input text using a pre-trained Hugging Face model.
    Parameters:
        text (str): The text to summarize.
        model_name (str): The summarization model to use.
        max_len (int): Maximum tokens in summary.
        min_len (int): Minimum tokens in summary.
    Returns:
        str: Generated summary text.
    """
    summarizer = pipeline("summarization", model=model_name)
    summary = summarizer(text, max_length=max_len, min_length=min_len, do_sample=False)
    return summary[0]['summary_text']
