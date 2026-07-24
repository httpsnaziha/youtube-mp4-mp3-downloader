
<br>
    <img src="https://img.shields.io/badge/Author-NAZiha-magenta?style=flat-square">
    <img src="https://img.shields.io/badge/Written%20In-Python-blue?style=flat-square">
</p>
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>YouTube Downloader - README</title>
<style>
  body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
    max-width: 820px;
    margin: 40px auto;
    padding: 0 20px;
    line-height: 1.6;
    color: #24292f;
  }
  h1 { border-bottom: 1px solid #d0d7de; padding-bottom: 0.3em; }
  h2 { border-bottom: 1px solid #d0d7de; padding-bottom: 0.3em; margin-top: 2em; }
  code {
    background: #f6f8fa;
    padding: 0.2em 0.4em;
    border-radius: 6px;
    font-family: SFMono-Regular, Consolas, "Liberation Mono", Menlo, monospace;
    font-size: 85%;
  }
  pre {
    background: #f6f8fa;
    padding: 16px;
    border-radius: 6px;
    overflow-x: auto;
  }
  pre code { background: none; padding: 0; }
  blockquote {
    border-left: 4px solid #d0d7de;
    margin: 0;
    padding: 0 1em;
    color: #57606a;
  }
  img { max-width: 100%; border-radius: 6px; }
  .warning {
    background: #fff8c5;
    border: 1px solid #d4a72c;
    border-radius: 6px;
    padding: 12px 16px;
    margin: 1em 0;
  }
</style>
</head>
<body>

<h1>⋆ YouTube Downloader ⋆</h1>

<p>A simple desktop app built with <strong>Python</strong> and <strong>Tkinter</strong> for downloading YouTube videos as MP4 or extracting their audio as MP3, using <a href="https://github.com/JuanBindez/pytubefix">pytubefix</a>.</p>

<h2>Features</h2>
<ul>
  <li>🎬 <strong>Video download</strong> — grabs the highest available resolution stream and saves it as MP4</li>
  <li>🎵 <strong>Audio-only download</strong> — extracts just the audio track for MP3-style downloads</li>
  <li>📂 <strong>Folder picker</strong> — choose exactly where each download is saved via a native directory dialog</li>
  <li>📊 <strong>Progress feedback</strong> — shows the video title and a success message once the download completes</li>
  <li>⚠️ <strong>Error handling</strong> — friendly popups for invalid URLs or unexpected download errors</li>
</ul>

<h2>How It Works</h2>
<ol>
  <li>Paste a YouTube video URL into the input field.</li>
  <li>Click <strong>Download video</strong> to save the highest-resolution MP4, or <strong>Download Audio</strong> to save just the audio stream.</li>
  <li>Choose a destination folder in the picker that appears.</li>
  <li>The app fetches the video's title and shows a confirmation once the download finishes.</li>
</ol>

<h2>Requirements</h2>
<ul>
  <li>Python 3.x</li>
  <li><a href="https://pypi.org/project/pytubefix/">pytubefix</a> — YouTube stream downloading</li>
</ul>

<p>Install dependencies with:</p>
<pre><code>pip install pytubefix</code></pre>

<blockquote>Note: <code>tkinter</code> usually ships with Python by default. On Linux, you may need to install it separately (e.g. <code>sudo apt install python3-tk</code>).</blockquote>

<h2>Usage</h2>
<ol>
  <li>Clone the repository:
    <pre><code>git clone https://github.com/httpsnaziha/youtube-mp4-mp3-downloader.git
cd youtube-mp4-mp3-downloader</code></pre>
  </li>
  <li>Make sure <code>icone.ico</code> is present in the same directory as <code>yt_downloader.py</code> (used as the window icon).</li>
  <li>Run the app:
    <pre><code>python yt_downloader.py</code></pre>
  </li>
</ol>

<h2>Project Structure</h2>
<pre><code>youtube-mp4-mp3-downloader/
├── yt_downloader.py     # Main application (GUI + download logic)
├── icone.ico            # Window icon
└── Untitled design.png  # App banner/preview image</code></pre>

<h2>Notes</h2>
<div class="warning">
  <ul>
    <li>The "Download Audio" button currently saves the audio-only stream in its original container format rather than converting it to a true <code>.mp3</code> file — for an actual MP3 conversion step, you'd need to pipe the output through a tool like <code>ffmpeg</code>.</li>
    <li>Downloads depend on YouTube's site structure; if YouTube changes its internals, <code>pytubefix</code> may need an update to keep working.</li>
    <li>Only use this tool to download videos you have the right to download (e.g. your own content, Creative Commons–licensed videos, or content whose creator has given permission) — downloading copyrighted content without authorization may violate YouTube's Terms of Service and copyright law.</li>
  </ul>
</div>

</body>
</html>
