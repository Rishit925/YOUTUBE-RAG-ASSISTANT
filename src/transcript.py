from youtube_transcript_api import YouTubeTranscriptApi

def get_transcript(video_id):

    api = YouTubeTranscriptApi()

    transcript_list = api.fetch(video_id, languages=["en"])

    transcript = " ".join(
        snippet.text for snippet in transcript_list
    )

    return transcript