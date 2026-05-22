from faster_whisper import WhisperModel

#base beacuase its faster for small audio files
model = WhisperModel("base")
def audiototext(path):
    try:
        segments, info = model.transcribe(path)
        final = []
        for segment in segments:
            text = segment.text.strip()
            if text:
                final.append(text)

        transcript = " ".join(final)
        return {
            "text": transcript,
            "language": info.language
        }
    except Exception as error:
        return {
            "text": "",
            "language": None,
            "error": str(error)
        }