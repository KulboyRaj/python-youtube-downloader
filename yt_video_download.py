import subprocess


def download_media(url, extension):
    if extension == ".mp3":
        command = [
            "yt-dlp",
            "-f", "bestaudio",
            "--extract-audio",
            "--audio-format", "mp3",
            "--audio-quality", "0",  # best quality
            "-o", "%(title)s.%(ext)s",
            url
        ]
    elif extension == ".mp4":
        command = [
            "yt-dlp",
            "-f", "bestvideo[ext=mp4]+bestaudio[ext=m4a]/mp4",
            "-o", "%(title)s.%(ext)s",
            url
        ]
    else:
        print("Use .mp3 or .mp4 only")
        return

    subprocess.run(command)


# Example:
download_media("https://www.youtube.com/watch?v=Pgvh0OnP3FQ", ".mp4")
