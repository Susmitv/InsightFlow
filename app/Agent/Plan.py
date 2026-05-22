def intent(prompt):
    if not prompt:
        return "general"
    text = prompt.lower()
    if "summary" in text or "summarize" in text:
        return "summary"
    if "sentiment" in text or "emotion" in text:
        return "sentiment"
    if "code" in text or "debug" in text:
        return "code"
    if "question" in text or "answer" in text:
        return "qa"
    return "general"