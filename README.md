# Video Duration Automation Bot

> [!NOTE]
> This project is a simple example for a daily automation task.

This Python bot reads a list of video links from a text file, calculates the duration of each video in minutes, and outputs the results as a formatted JSON array.

## Features
- Reads multiple video URLs from `links.txt`.
- Fetches video titles and durations using `yt_dlp`.
- Outputs results in JSON format with auto-incrementing IDs.
- Calculates and rounds duration to minutes.

## Setup

### 1. Prerequisites
Ensure you have Python 3.x installed.

### 2. Installation
Create a virtual environment and install the dependencies:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Usage
1.  Add your video links to `links.txt` (one per line).
2.  Run the bot:
    ```bash
    python3 bot.py
    ```

## Example Output
```json
[
    {
        "id": 1,
        "name": "Video Title",
        "link": "https://www.youtube.com/watch?v=...",
        "minutes": 3.45
    }
]
```

## Project Structure
- `bot.py`: The main automation script.
- `links.txt`: Input file for video URLs.
- `requirements.txt`: Python package dependencies.
- `venv/`: Local Python environment.
