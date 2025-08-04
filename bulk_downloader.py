import os
import threading
import tkinter as tk
from tkinter import messagebox, filedialog
from yt_dlp import YoutubeDL

# GUI setup
root = tk.Tk()
root.title("Bulk YouTube Downloader")

# Set default download format
format_choice = tk.StringVar(value="video")

# Entry box for URLs
tk.Label(root, text="Paste YouTube links below (one per line):").pack()
url_text = tk.Text(root, height=10, width=60)
url_text.pack()

# Format selector
tk.Label(root, text="Select format:").pack()
format_menu = tk.OptionMenu(root, format_choice, "video", "audio")
format_menu.pack()

# Status label
status_label = tk.Label(root, text="")
status_label.pack()

# Download function
def download():
    urls = url_text.get("1.0", tk.END).strip().splitlines()
    if not urls:
        messagebox.showwarning("Warning", "Please enter at least one URL.")
        return

    output_folder = filedialog.askdirectory(title="Select Download Folder")
    if not output_folder:
        return

    format_selected = format_choice.get()
    ydl_opts = {
        'outtmpl': os.path.join(output_folder, '%(title)s.%(ext)s'),
    }

    if format_selected == "audio":
        ydl_opts.update({
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        })
    else:
        ydl_opts.update({'format': 'bestvideo+bestaudio/best'})

    def run_download():
        try:
            with YoutubeDL(ydl_opts) as ydl:
                for i, url in enumerate(urls, start=1):
                    status_label.config(text=f"Downloading {i}/{len(urls)}...")
                    ydl.download([url])
            status_label.config(text="All downloads completed.")
        except Exception as e:
            status_label.config(text=f"Error: {str(e)}")

    threading.Thread(target=run_download).start()

# Buttons
tk.Button(root, text="Download", command=download, bg="blue", fg="white").pack(pady=5)
tk.Button(root, text="Exit", command=root.quit, bg="red", fg="white").pack()

root.mainloop()
