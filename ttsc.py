import tkinter as tk
from tkinter import messagebox, filedialog
from gtts import gTTS
import pygame
import os

def text_to_speech():
    text = text_input.get("1.0", tk.END).strip()

    if not text:
        messagebox.showwarning("Warning", "Please enter some text.")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".mp3",
        filetypes=[("MP3 files", "*.mp3")],
        title="Save MP3 File"
    )

    if not file_path:
        return

    try:
        # Save MP3
        tts = gTTS(text=text, lang='en')
        tts.save(file_path)

        messagebox.showinfo("Success", f"MP3 saved successfully!\n{file_path}")

        # Play using pygame
        pygame.mixer.init()
        pygame.mixer.music.load(file_path)
        pygame.mixer.music.play()

    except Exception as e:
        messagebox.showerror("Error", f"Something went wrong:\n{e}")

# GUI
root = tk.Tk()
root.title("Text to Speech Converter")
root.geometry("400x300")

label = tk.Label(root, text="Enter Text Below:", font=("Arial", 12))
label.pack(pady=10)

text_input = tk.Text(root, height=8, width=40)
text_input.pack(pady=5)

convert_button = tk.Button(root, text="Convert to MP3", command=text_to_speech)
convert_button.pack(pady=15)

root.mainloop()
