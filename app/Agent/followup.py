def followup(prompt):
    if not prompt:
        return True
    text = prompt.lower()

    words = [
        "analyze",
        "check",
        "look at this",
        "help me"
    ]
    for word in words:
        if word in text:
            return True

    return False