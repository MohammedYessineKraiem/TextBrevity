# TextBrevity

![TextBrevity logo](assets/textbrevity-logo.png)

AI-powered text summarization with optional sentiment analysis.

## Features

- Multiple Hugging Face summarization models
- Adjustable summary length
- Optional sentiment analysis
- Downloadable plain-text summaries

## Project layout

```text
.
├── app.py                  # Streamlit entry point
├── summarizer.py           # Text summarization
├── sentiment.py            # Sentiment analysis
├── requirements.txt        # Python dependencies
└── assets/
    └── textbrevity-logo.png
```

## Run Locally

```bash
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Models are downloaded by Hugging Face the first time each feature is used.

## Models

The app supports BART, T5, DistilBART, and PEGASUS summarization models. Sentiment analysis uses DistilBERT.

