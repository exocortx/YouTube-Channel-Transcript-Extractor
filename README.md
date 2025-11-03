# YouTube Channel Transcript Extractor

This project provides a set of Python scripts to extract video lists and transcripts from YouTube channels. It automates the process of fetching video data, retrieving transcripts, and organizing them into Markdown files.

## Features

- **Fetch Video Lists:** Scrapes video data (title, date, URL) from a YouTube channel using `scriptbarrel.com`.
- **Transcript Extraction:** Retrieves video transcripts using the `youtube-transcript-api` library.
- **Organized Output:** Creates a dedicated folder for each channel and saves transcripts as individual Markdown files.
- **Customizable Naming:** Files are named with a `YYYYMMDD-Title.md` format for easy sorting and identification.
- **Modular Scripts:** The project is divided into modular scripts for fetching data and processing transcripts, which can be run individually or through a main orchestration script.

## Prerequisites

- Python 3.x
- pip (Python package installer)

## Installation

1.  **Clone the repository:**
    ```bash
    git clone <your-repository-url>
    cd <your-repository-name>
    ```

2.  **Install the required Python libraries:**
    ```bash
    pip3 install -r requirements.txt
    ```

## Usage

### Main Script (Recommended)

The `ytchannel_transcript_extractor.py` script is the main entry point for the entire process. It takes a YouTube channel URL and a channel name as input, fetches the video list, and generates the transcript files.

```bash
python3 ytchannel_transcript_extractor.py <youtube_channel_url> <channel_name>
```

**Example:**

```bash
python3 ytchannel_transcript_extractor.py https://www.youtube.com/@NetworkChuck NetworkChuck
```

This command will:
1.  Create a `NetworkChuck_videos.csv` file with the list of videos.
2.  Create a `NetworkChuck` folder.
3.  Save the transcript of each video as a `.md` file inside the `NetworkChuck` folder.

### Individual Scripts

You can also use the individual scripts for more granular control over the process.

#### 1. Fetch Video List (`get_channel_videos.py`)

This script fetches the video list from a YouTube channel and saves it to a CSV file.

```bash
python3 get_channel_videos.py <youtube_channel_url> [output_csv_file]
```

**Example:**

```bash
python3 get_channel_videos.py https://www.youtube.com/@nicksaraev nicksaraev_videos.csv
```

#### 2. Process Transcripts (`process_channel_videos.py`)

This script takes a CSV file of video data, creates a subfolder for the channel, and saves the transcript of each video to a Markdown file.

```bash
python3 process_channel_videos.py <csv_file_path> <channel_name>
```

**Example:**

```bash
python3 process_channel_videos.py nicksaraev_videos.csv nicksaraev
```

#### 3. Fetch Single Transcript (`youtube_transcript.py`)

This script fetches the transcript for a single YouTube video URL.

```bash
python3 youtube_transcript.py <youtube_url>
```

**Example:**

```bash
python3 youtube_transcript.py https://www.youtube.com/watch?v=eLqveVYFWc4
```

## API Limitations and Error Handling

### YouTube IP Blocking

When fetching a large number of transcripts, you may encounter an error similar to:

```
Error extracting transcript: Could not retrieve a transcript for the video... YouTube is blocking requests from your IP.
```

This is a common issue caused by YouTube's rate-limiting or IP blocking policies. It often occurs when:

-   Too many requests are made from the same IP address in a short period.
-   Requests are made from an IP address belonging to a cloud provider (e.g., AWS, Google Cloud, Azure).

**Workarounds:**

1.  **Wait:** YouTube may automatically unblock your IP after a certain period.
2.  **Use a VPN or Proxy:** Changing your IP address can resolve the issue.
3.  **Consult the `youtube-transcript-api` Documentation:** The library's official documentation provides more advanced solutions, such as using proxies. For more details, please refer to the ["Working around IP bans" section of the `youtube-transcript-api` README](https://github.com/jdepoix/youtube-transcript-api?tab=readme-ov-file#working-around-ip-bans-requestblocked-or-ipblocked-exception).

## Project Structure

-   **`ytchannel_transcript_extractor.py`**: The main orchestration script.
-   **`get_channel_videos.py`**: Fetches video data from a YouTube channel.
-   **`process_channel_videos.py`**: Processes a CSV file to generate transcript Markdown files.
-   **`youtube_transcript.py`**: A utility to fetch the transcript of a single YouTube video.
-   **`requirements.txt`**: A list of the Python libraries required for the project.
-   **`README.md`**: This documentation file.

## Contributing

Contributions are welcome! If you have any suggestions, bug reports, or feature requests, please open an issue or submit a pull request.
