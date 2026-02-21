def bloom(q):
    q=q.lower()
    if "define" in q or "list" in q:
        return "Easy"
    if "explain" in q or "describe" in q or "compare" in q:
        return "Medium"
    if "analyze" in q or "evaluate" in q or "design" in q:
        return "Hard"
    return "Medium"