from ai_troubleshooter.knowledge.issues import ISSUES

# Map issue -> solution, derived from the single config
knowledge_base = {name: data["solution"] for name, data in ISSUES.items()}

def get_solution(issue: str | None) -> str:
    if not issue:
        return "No solution found for this issue."
    return knowledge_base.get(issue, "No solution found for this issue.")
