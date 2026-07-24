
<p align="center">
<br>
    <img src="https://img.shields.io/badge/Author-NAZiha-magenta?style=flat-square">
    <img src="https://img.shields.io/badge/Written%20In-Python-blue?style=flat-square">
</p>


⋆ YouTube Downloader ⋆

A simple desktop app built with Python and Tkinter for downloading YouTube videos as MP4 or extracting their audio as MP3, using pytubefix.

Features
🎬 Video download — grabs the highest available resolution stream and saves it as MP4
🎵 Audio-only download — extracts just the audio track for MP3-style downloads
📂 Folder picker — choose exactly where each download is saved via a native directory dialog
📊 Progress feedback — shows the video title and a success message once the download completes
⚠️ Error handling — friendly popups for invalid URLs or unexpected download errors
How It Works
Paste a YouTube video URL into the input field.
Click Download video to save the highest-resolution MP4, or Download Audio to save just the audio stream.
Choose a destination folder in the picker that appears.
The app fetches the video's title and shows a confirmation once the download finishes.
Requirements
Python 3.x
pytubefix — YouTube stream downloading

Install dependencies with:

bash
pip install pytubefix

Note: tkinter usually ships with Python by default. On Linux, you may need to install it separately (e.g. sudo apt install python3-tk).

Usage
Clone the repository:
bash
   git clone https://github.com/httpsnaziha/youtube-mp4-mp3-downloader.git
   cd youtube-mp4-mp3-downloader
Make sure icone.ico is present in the same directory as yt_downloader.py (used as the window icon).
Run the app:
bash
   python yt_downloader.py
Project Structure
youtube-mp4-mp3-downloader/
├── yt_downloader.py     # Main application (GUI + download logic)
├── icone.ico            # Window icon
└── Untitled design.png  # App banner/preview image
Notes
The "Download Audio" button currently saves the audio-only stream in its original container format rather than converting it to a true .mp3 file — for an actual MP3 conversion step, you'd need to pipe the output through a tool like ffmpeg.
Downloads depend on YouTube's site structure; if YouTube changes its internals, pytubefix may need an update to keep working.
Only use this tool to download videos you have the right to download (e.g. your own content, Creative Commons–licensed videos, or content whose creator has given permission) — downloading copyrighted content without authorization may violate YouTube's Terms of Service and copyright law.
<img width="600" height="324" alt="Capture d’écran" src="https://github.com/user-attachments/assets/3f4a4098-71db-4bcf-ae7d-5c9d93915535" />

