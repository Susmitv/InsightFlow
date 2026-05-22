from youtube_transcript_api import YouTubeTranscriptApi


def ytlink(url):

    try:
        videoid = ""
        if "v=" in url:
            videoid = url.split("v=")[1].split("&")[0]
        elif "youtu.be/" in url:
            videoid = url.split("youtu.be/")[1]
        else:
            return {
                "text": "",
                "error": "Invalid youtube link"
            }
        api = YouTubeTranscriptApi()
        try:
            transcript = api.fetch(videoid, languages=['en'])
        except:
            transcript = api.fetch(videoid)
        lines = []
        for item in transcript:
            txt = item.text
            if txt:
                lines.append(txt)
        finaltext = " ".join(lines)
        return {
            "text": finaltext
        }

    except Exception as error:
        return {
            "text": "",
            "error": str(error)
        }