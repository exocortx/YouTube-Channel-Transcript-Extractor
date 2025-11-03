
import requests
import csv
import sys
from urllib.parse import quote, urlparse
from bs4 import BeautifulSoup

def get_channel_videos_csv(channel_url: str, output_csv_file: str = "channel_videos.csv"):
    """
    Fetches video data from a YouTube channel by scraping scriptbarrel.com and saves it to a CSV file.

    Args:
        channel_url: The URL of the YouTube channel (e.g., "https://www.youtube.com/@NetworkChuck").
        output_csv_file: The name of the CSV file to save the results to.
    """
    base_scriptbarrel_url = "https://www.scriptbarrel.com/getvids?goods="
    
    # URL-encode the channel URL to be used as a parameter
    encoded_channel_url = quote(channel_url, safe='')

    full_scriptbarrel_url = f"{base_scriptbarrel_url}{encoded_channel_url}"

    print(f"Fetching data from: {full_scriptbarrel_url}")

    try:
        response = requests.get(full_scriptbarrel_url)
        response.raise_for_status() # Raise an exception for bad status codes (4xx or 5xx)
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Find all list items that contain video information
        # Based on the structure observed in process_web_fetch_output.py,
        # video entries are typically within <li> tags or similar list structures.
        # We'll look for lines that start with '*' or '[1]*' as seen in the example.
        
        # A more robust way would be to inspect the actual HTML from scriptbarrel.com
        # For now, let's assume a simple parsing based on the text format.
        
        # The content from scriptbarrel.com is not a well-structured HTML page for direct parsing
        # with typical BeautifulSoup selectors. It appears to be a pre-formatted text output
        # that mimics a list. I will parse the text content directly using regex, similar
        # to how process_web_fetch_output.py does it, but within this script.

        video_data = []
        import re
        video_entry_pattern = re.compile(
            r'<b>Title:</b>\s*(.*?)\s*<br>'
            r'<b>Date:</b>\s*(\d{4}-\d{2}-\d{2})\s*<br>'
            r'<b>URL:</b>\s*<a[^>]*href="([^"]+)"'
            , re.DOTALL
        )

        for match in video_entry_pattern.finditer(response.text):
            title = match.group(1).strip()
            date = match.group(2).strip()
            url = match.group(3).strip()

            video_data.append({"Title": title, "Date": date, "URL": url})

        if not video_data:
            print("No video data found to write to CSV.")
            return

        with open(output_csv_file, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ["Title", "Date", "URL"]
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

            writer.writeheader()
            writer.writerows(video_data)
        
        print(f"Successfully saved video list to {output_csv_file}")

    except requests.exceptions.RequestException as e:
        print(f"Error fetching data from scriptbarrel.com: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python get_channel_videos.py <youtube_channel_url> [output_csv_file]")
        sys.exit(1)

    channel_url_arg = sys.argv[1]
    output_file_arg = sys.argv[2] if len(sys.argv) > 2 else "channel_videos.csv"

    # Basic validation for YouTube URL format
    parsed_url = urlparse(channel_url_arg)
    if not parsed_url.scheme or not parsed_url.netloc or "youtube.com" not in parsed_url.netloc:
        print(f"Error: Invalid YouTube channel URL provided: {channel_url_arg}")
        sys.exit(1)

    get_channel_videos_csv(channel_url_arg, output_file_arg)
