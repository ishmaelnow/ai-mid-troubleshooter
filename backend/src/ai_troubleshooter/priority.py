from ai_troubleshooter.nlp.sentiment import analyze_sentiment

def map_priority(label: str, score: float) -> str:
    """
    Rules:
      - NEGATIVE → HIGH if score ≥ 0.75, else MEDIUM
      - NEUTRAL  → MEDIUM if score ≥ 0.85, else LOW
      - POSITIVE (or anything else) → LOW
    """
    if label == "NEGATIVE":
        return "HIGH" if score >= 0.75 else "MEDIUM"
    if label == "NEUTRAL":
        return "MEDIUM" if score >= 0.85 else "LOW"
    return "LOW"

def prioritize(text: str) -> dict:
    s = analyze_sentiment(text)  # {'label': ..., 'score': ...}
    return {"sentiment": s, "priority": map_priority(s["label"], s["score"])}
