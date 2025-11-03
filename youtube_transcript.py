from youtube_transcript_api import YouTubeTranscriptApi
from urllib.parse import urlparse, parse_qs

def get_youtube_transcript(youtube_url: str) -> str:
    """
    Extracts the transcript of a YouTube video given its URL.

    Args:
        youtube_url: The URL of the YouTube video.

    Returns:
        A string containing the concatenated transcript, or an error message if extraction fails.
    """
    try:
        parsed_url = urlparse(youtube_url)
        if parsed_url.hostname == 'youtu.be':
            video_id = parsed_url.path[1:]
        else:
            video_id = parse_qs(parsed_url.query).get('v', [None])[0]

        if not video_id:
            return "Error: Could not extract video ID from the URL."

        api = YouTubeTranscriptApi()
        transcript_data = api.fetch(video_id)
        
        # Debugging output removed as it's no longer needed for the final solution
        # print(f"Type of transcript_data: {type(transcript_data)}")
        # if transcript_data:
        #     print(f"Type of first element: {type(transcript_data[0])}")
        #     print(f"First element: {transcript_data[0]}")

        # Accessing text using attribute access (entry.text) instead of dictionary access (entry['text'])
        transcript_text = " ".join([entry.text for entry in transcript_data])
        return transcript_text

    except Exception as e:
        return f"Error extracting transcript: {e}"

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        video_url = sys.argv[1]
        transcript = get_youtube_transcript(video_url)
        print(transcript)
    else:
        print("Please provide a YouTube video URL as an argument.")
