import json
import yt_dlp
import sys
import os

def get_video_info(url):
    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
        'extract_flat': True,
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            info = ydl.extract_info(url, download=False)
            return {
                'name': info.get('title', 'Unknown Title'),
                'duration': info.get('duration', 0)
            }
        except Exception as e:
            print(f"Error fetching {url}: {e}", file=sys.stderr)
            return None

def main():
    input_file = 'links.txt'
    if not os.path.exists(input_file):
        print(f"Error: {input_file} not found. Please create it and add video links (one per line).")
        return

    with open(input_file, 'r') as f:
        links = [line.strip() for line in f if line.strip()]

    results = []
    for i, link in enumerate(links, 1):
        print(f"Processing ({i}/{len(links)}): {link}...", file=sys.stderr)
        info = get_video_info(link)
        if info:
            results.append({
                'id': i,
                'name': info['name'],
                'link': link,
                'minutes': round(info['duration'] / 60, 2)
            })

    print(json.dumps(results, indent=4))

if __name__ == "__main__":
    main()
