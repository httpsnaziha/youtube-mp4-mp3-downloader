from pytubefix import YouTube
from  tkinter import Button, Label, Tk ,Entry
import os
#----colors------
bg ="#333d56"
pink="#f5f5e7"

window = Tk()
window.title("YouTube Downloader")
window.geometry("800x400")
window.resizable(False, False)
window.configure(bg=bg)

title_label = Label(window, text="⋆ dowᥒᥣoᥲd from ყoυtυbᥱ  ⋆", font=("Ink Free", 30), fg=pink, bg=bg)
title_label.place(relx=0.5, rely=0.3, anchor="center")

entry = Entry(window, width=40,bg=pink, fg=bg)
entry.place(relx=0.5, rely=0.6, anchor="center")
entry.config(font=("sans", 20))


def download_mp4(url):
    YouTube(url).streams.get_highest_resolution().download("./downloads")
    success_label = Label(window, text="Video downloaded >⩊<.ᐟ", font=("sans", 12), fg=pink, bg=bg)
    success_label.place(relx=0.5, rely=0.9, anchor="center")
    window.bell()
    

downloadMP4_button = Button(window, text="Download MP4", command=lambda: download_mp4(entry.get()), width=20, height=2,bg=pink, fg=bg)
downloadMP4_button.place(relx=0.4, rely=0.8, anchor="center")

downloadMP3_button = Button(window, text="Download MP3", command=lambda: download_mp3(entry.get()), width=20, height=2, bg=pink, fg=bg)
downloadMP3_button.place(relx=0.6, rely=0.8, anchor="center")


def download_mp3(url):
    YouTube(url).streams.get_audio_only().download("./downloads")
    success_label = Label(window, text="Audio downloaded >⩊<.ᐟ", font=("sans", 12), fg=pink, bg=bg)
    success_label.place(relx=0.5, rely=0.9, anchor="center")
    window.bell()

window.mainloop()