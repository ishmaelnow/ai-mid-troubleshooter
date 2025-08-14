from transformers import pipeline
from transformers.utils import logging
logging.set_verbosity_error()


# Load once: 3-class (NEGATIVE / NEUTRAL / POSITIVE)
_SENTIMENT = pipeline(
    "sentiment-analysis",
    model="cardiffnlp/twitter-roberta-base-sentiment-latest",
    tokenizer="cardiffnlp/twitter-roberta-base-sentiment-latest"
)

def analyze_sentiment(text: str) -> dict:
    """
    Returns: {'label': 'NEGATIVE'|'NEUTRAL'|'POSITIVE', 'score': float}
    """
    result = _SENTIMENT(text)[0]
    return {"label": result["label"].upper(), "score": float(result["score"])}
