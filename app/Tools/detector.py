def detect(file):
    if not file:
        return "text"

    content_type = file.content_type.lower()

    if content_type.startswith("image/"):
        return "image"

    if content_type == "application/pdf":
        return "pdf"

    if content_type.startswith("audio/"):
        return "audio"
    
    return "unknown"