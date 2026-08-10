# sentiment.py
import os
os.environ["TRANSFORMERS_NO_TF"] = "1"
os.environ["TRANSFORMERS_NO_JAX"] = "1"

from transformers import pipeline

def analyze_sentiment(text: str, model_name="distilbert-base-uncased-finetuned-sst-2-english"):
    """
    Analyze sentiment of input text using a pre-trained model.
    Parameters:
        text (str): The text to analyze.
        model_name (str): The sentiment model to use.
    Returns:
        str: Sentiment label and confidence score.
    """
    sentiment_analyzer = pipeline("sentiment-analysis", model=model_name)
    result = sentiment_analyzer(text)[0]
    label = result["label"]
    score = round(result["score"] * 100, 2)
    return f"{label} ({score}%)"
