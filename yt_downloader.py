from pytubefix import YouTube,Playlist
from pytubefix.exceptions import RegexMatchError, VideoUnavailable
from pytubefix.cli import on_progress
from  tkinter import Button, Label, Tk ,Entry,messagebox,filedialog
import os
#----colors------
c2 ="#dd2d4a"
c1 ="#f5f7fa" 

window = Tk()
window.title("YouTube Downloader")
window.geometry("800x400")
window.resizable(False, False)
window.configure(bg=c2)
window.iconbitmap("icone.ico")

title_label = Label(window, text="⋆ Download from Youtube  ⋆", font=("Helvetica", 40), fg=c1, bg=c2)
title_label.place(relx=0.5, rely=0.3, anchor="center")

entry = Entry(window, width=40,bg=c1)
entry.place(relx=0.5, rely=0.6, anchor="center")
entry.config(font=("sans", 20))

def download_mp4(url):
    directory = filedialog.askdirectory(initialdir=".", title="Select Directory")
    try:
     YouTube(url,use_oauth=False, allow_oauth_cache=False).streams.get_highest_resolution().download(directory)
     success_label = Label(window, text="Video downloaded >⩊<.ᐟ", font=("sans", 12), fg=c1, bg=c2)
     success_label.place(relx=0.5, rely=0.5, anchor="center")
     yt_title = YouTube(url, on_progress_callback=on_progress).title
     video_title=Label(window, text=f"Downloading: {yt_title}", font=("sans", 12), fg=c1, bg=c2)
     video_title.place(relx=0.5, rely=0.4, anchor="center")
     window.bell()
    except RegexMatchError:
        messagebox.showerror(title="invalid URL", message="Please enter a valid Youtube URL.")
    except Exception as e:
        messagebox.showerror(title="⚠️Oops", message=f"An unexpected error occurred: {e}")

downloadMP4_button = Button(window, text="Download video", command=lambda: download_mp4(entry.get().strip()), width=20, height=2,bg=c1, fg="black",font=("sans", 12))
downloadMP4_button.place(relx=0.37, rely=0.8, anchor="center")

downloadMP3_button = Button(window, text="Download Audio", command=lambda: download_mp3(entry.get().strip()), width=20, height=2, bg=c1, fg="black",font=("sans", 12))
downloadMP3_button.place(relx=0.63, rely=0.8, anchor="center")


def download_mp3(url):
    directory = filedialog.askdirectory(initialdir=".", title="Select Directory")
    try:
     YouTube(url,use_oauth=False,allow_oauth_cache=False).streams.get_audio_only().download(directory)
     success_label = Label(window, text="Audio downloaded >⩊<.ᐟ", font=("sans", 12), fg=c1, bg=c2)
     success_label.place(relx=0.5, rely=0.5, anchor="center")
     yt_title = YouTube(url, on_progress_callback=on_progress).title
     video_title=Label(window, text=f"Downloading: {yt_title}", font=("sans", 12), fg=c1, bg=c2)
     video_title.place(relx=0.5, rely=0.4, anchor="center")
     window.bell()
    except RegexMatchError:
        messagebox.showerror(title="invalid URL", message="Please enter a valid Youtube URL.")
    except Exception as e:
        messagebox.showerror(title="⚠️Oops", message=f"An unexpected error occurred: {e}")

window.mainloop()