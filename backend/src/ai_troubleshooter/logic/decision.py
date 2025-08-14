from ai_troubleshooter.knowledge.kb import get_solution
from ai_troubleshooter.priority import prioritize
from ai_troubleshooter.knowledge.issues import ISSUES

# Derive follow-ups and keywords from the same source
FOLLOW_UPS = {k: v["followups"] for k, v in ISSUES.items()}
ISSUE_KEYWORDS = {k: set(v["keywords"]) for k, v in ISSUES.items()}

def _detect_with_score(text: str) -> tuple[str | None, int]:
    t = text.lower()
    best_issue, best_score = None, 0
    for issue, keywords in ISSUE_KEYWORDS.items():
        score = sum(1 for kw in keywords if kw in t)
        if score > best_score:
            best_issue, best_score = issue, score
    return best_issue, best_score

def decide(text: str) -> dict:
    issue, score = _detect_with_score(text)
    triage = prioritize(text)

    if not issue:
        return {
            "type": "ask",
            "question": "Can you share a bit more detail? Is it running hot, running slowly, or something else?",
            "priority": triage["priority"],
            "sentiment": triage["sentiment"]["label"],
            "sentiment_confidence": triage["sentiment"]["score"],
        }

    if score == 1:
        q = FOLLOW_UPS.get(issue, ["Can you provide more detail?"])[0]
        return {
            "type": "ask",
            "suspected_issue": issue,
            "question": q,
            "priority": triage["priority"],
            "sentiment": triage["sentiment"]["label"],
            "sentiment_confidence": triage["sentiment"]["score"],
        }

    solution = get_solution(issue)
    return {
        "type": "answer",
        "issue": issue,
        "solution": solution,
        "priority": triage["priority"],
        "sentiment": triage["sentiment"]["label"],
        "sentiment_confidence": triage["sentiment"]["score"],
    }
