import os
import sys
import csv
import re
from datetime import datetime
from youtube_transcript import get_youtube_transcript

def sanitize_filename(title: str) -> str:
    """
    Sanitizes a string to be used as a valid filename.
    Removes or replaces characters that are not allowed in filenames.
    """
    # Remove invalid characters
    sanitized = re.sub(r'[\\/*?:\"<>|]', "", title)
    # Replace spaces with underscores
    sanitized = sanitized.replace(" ", "_")
    # Truncate to a reasonable length
    return sanitized[:150]

def process_channel_videos(csv_file_path: str, channel_name: str):
    """
    Processes a CSV file of YouTube videos, creates a subdirectory for the channel,
    and saves the transcript of each video to a Markdown file.

    Args:
        csv_file_path: The path to the CSV file containing video data.
        channel_name: The name of the YouTube channel, used for the subfolder.
    """
    if not os.path.exists(csv_file_path):
        print(f"Error: CSV file not found at {csv_file_path}")
        return

    # Create a subfolder for the channel
    output_dir = os.path.join(os.getcwd(), channel_name)
    os.makedirs(output_dir, exist_ok=True)
    print(f"Created output directory: {output_dir}")

    with open(csv_file_path, 'r', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            title = row.get("Title", "No Title")
            date_str = row.get("Date", "")
            url = row.get("URL", "")

            if not url:
                print(f"Skipping video with no URL: {title}")
                continue

            try:
                # Format the date to YYYYMMDD
                date_obj = datetime.strptime(date_str, '%Y-%m-%d')
                formatted_date = date_obj.strftime('%Y%m%d')
            except ValueError:
                print(f"Skipping video with invalid date format: {title} ({date_str})")
                continue

            sanitized_title = sanitize_filename(title)
            filename = f"{formatted_date}-{sanitized_title}.md"
            file_path = os.path.join(output_dir, filename)

            print(f"Processing video: {title}")
            transcript = get_youtube_transcript(url)

            if transcript.startswith("Error"):
                print(f"  - Could not fetch transcript: {transcript}")
            else:
                with open(file_path, 'w', encoding='utf-8') as md_file:
                    md_file.write(f"# {title}\n\n")
                    md_file.write(f"**Date:** {date_str}\n")
                    md_file.write(f"**URL:** {url}\n\n")
                    md_file.write("---\n\n")
                    md_file.write(transcript)
                print(f"  - Saved transcript to: {file_path}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python process_channel_videos.py <csv_file_path> <channel_name>")
        sys.exit(1)

    csv_path = sys.argv[1]
    channel = sys.argv[2]
    process_channel_videos(csv_path, channel)
