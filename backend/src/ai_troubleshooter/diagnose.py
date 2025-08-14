from ai_troubleshooter.knowledge.kb import get_solution
from ai_troubleshooter.priority import prioritize
from ai_troubleshooter.knowledge.issues import ISSUES
from ai_troubleshooter.ml.similarity import IssueSimilarity

# Derive both “views” from the single config
ISSUE_KEYWORDS = {k: set(v["keywords"]) for k, v in ISSUES.items()}
issue_docs = {k: v["doc"] for k, v in ISSUES.items()}

# Build similarity model once
_SIM = IssueSimilarity(issue_docs)
SIM_THRESHOLD = 0.15  # tune as needed

def _keyword_detect(text: str) -> tuple[str | None, int]:
    t = text.lower()
    best_issue, best_score = None, 0
    for issue, keywords in ISSUE_KEYWORDS.items():
        score = sum(1 for kw in keywords if kw in t)
        if score > best_score:
            best_issue, best_score = issue, score
    return best_issue, best_score

def detect_issue(text: str) -> str | None:
    label, score = _SIM.best_match(text)
    if score >= SIM_THRESHOLD:
        return label
    issue, _ = _keyword_detect(text)
    return issue

def diagnose(text: str) -> dict:
    issue = detect_issue(text)
    solution = get_solution(issue)
    pr = prioritize(text)
    return {
        "issue": issue,
        "solution": solution,
        "sentiment": pr["sentiment"]["label"],
        "sentiment_confidence": pr["sentiment"]["score"],
        "priority": pr["priority"],
    }

if __name__ == "__main__":
    samples = [
        "My laptop gets very hot and the fan is loud.",
        "Apps take forever to open and it freezes a lot.",
        "It randomly shuts down when it feels hot.",
        "Everything is smooth today!",
    ]
    for s in samples:
        r = diagnose(s)
        print(
            f"> {s}\n"
            f"Issue: {r['issue']}\n"
            f"Priority: {r['priority']} | Sentiment: {r['sentiment']} ({r['sentiment_confidence']:.2f})\n"
            f"Solution: {r['solution']}\n"
        )
