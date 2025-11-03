import sys
import os
from get_channel_videos import get_channel_videos_csv
from process_channel_videos import process_channel_videos

def main(channel_url: str, channel_name: str):
    """
    Main function to orchestrate the fetching of YouTube channel videos
    and the processing of their transcripts.

    Args:
        channel_url: The URL of the YouTube channel.
        channel_name: The name of the channel, used for the CSV file and output folder.
    """
    # Define the output CSV file path
    csv_file_name = f"{channel_name}_videos.csv"
    csv_file_path = os.path.join(os.getcwd(), csv_file_name)

    print(f"Step 1: Fetching video list for '{channel_name}'...")
    get_channel_videos_csv(channel_url, csv_file_path)

    if os.path.exists(csv_file_path):
        print(f"\nStep 2: Processing transcripts for '{channel_name}'...")
        process_channel_videos(csv_file_path, channel_name)
        print("\nProcessing complete.")
    else:
        print(f"Could not find the CSV file: {csv_file_path}. Aborting transcript processing.")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python main.py <youtube_channel_url> <channel_name>")
        sys.exit(1)

    url = sys.argv[1]
    name = sys.argv[2]
    main(url, name)
