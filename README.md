# Python YouTube Video & Audio Downloader

A simple, fast, and reliable Python script to smoothly download YouTube content as high-quality Video (MP4) or Audio (MP3) using `yt-dlp`. 

## 🚀 Features
- **Video Download (MP4)**: Fetches the best video and audio streams and merges them into a high-quality `.mp4` file.
- **Audio Extraction (MP3)**: Extracts and converts youtube media perfectly into the highest quality `.mp3` format.
- **Simple Execution**: Just call a single function with the target URL and desired format.
- **Powered by `yt-dlp`**: Relies on the industry standard for YouTube downloads to bypass throttling and restrictions.

## 🛠 Prerequisites

Make sure you have the following installed on your machine:

1. **Python 3.x**
2. **yt-dlp** (Python package)
   ```bash
   pip install yt-dlp
   ```
3. **FFmpeg** (Required by `yt-dlp` for media merging and audio extraction)
   - **macOS**: `brew install ffmpeg`
   - **Windows**: Install using Winget (`winget install ffmpeg`) or download from [gyan.dev](https://www.gyan.dev/ffmpeg/builds/).
   - **Linux**: `sudo apt install ffmpeg`

## 📖 How to Use

The script exports a highly straightforward `download_media(url, extension)` function. You can effortlessly switch between downloading an MP3 (audio) or an MP4 (video) simply by changing the `extension` argument.

### 1. Downloading Video (.mp4)
Open `yt_video_download.py`, scroll to the bottom, and use `".mp4"` as the second argument:
```python
# Example: Download High-Quality Video
download_media("https://www.youtube.com/watch?v=Pgvh0OnP3FQ", ".mp4")
```

### 2. Downloading Audio (.mp3)
To extract just the audio, pass `".mp3"` as the second argument:
```python
# Example: Download High-Quality Audio
download_media("https://www.youtube.com/watch?v=Pgvh0OnP3FQ", ".mp3")
```

### 3. Run the script
Open your terminal, navigate to the folder containing the script, and execute:
```bash
python yt_video_download.py
```
The downloaded file will be automatically saved in the same directory as the script with the video's actual title.

## 🤝 Contributing
Contributions, issues, and feature requests are always welcome! Feel free to check the issues page.
