from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled

def load_youtube_transcript(video_id: str, language: str = "en") -> str:
    """
    Fetches the transcript for a given YouTube video ID.
    """
    try:
        text=""
        ytt_api = YouTubeTranscriptApi()
        transcript = ytt_api.fetch(video_id, languages=[language])
        for snippet in transcript:
            # print(snippet.text)
            text+=snippet.text
        print(text)
        return text
    except TranscriptsDisabled:
        print("No captions available for this video.")
        return ""
    except Exception as e:
        print(f"Error fetching transcript: {e}")
        return ""
