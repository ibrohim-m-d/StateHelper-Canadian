import tkinter as tk
from tkinter import messagebox
import os
import sys
import pygame

# Initialize pygame mixer
pygame.mixer.init()

# Function to access bundled files (for PyInstaller compatibility)
def resource_path(relative_path):
    """Get absolute path to resource (handles PyInstaller runtime paths)"""
    try:
        base_path = sys._MEIPASS  # This is used in PyInstaller's .exe
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# Dictionary of US states
states = {
    "AL": "Alabama", "AK": "Alaska", "AZ": "Arizona", "AR": "Arkansas", "CA": "California",
    "CO": "Colorado", "CT": "Connecticut", "DE": "Delaware", "FL": "Florida", "GA": "Georgia",
    "HI": "Hawaii", "ID": "Idaho", "IL": "Illinois", "IN": "Indiana", "IA": "Iowa",
    "KS": "Kansas", "KY": "Kentucky", "LA": "Louisiana", "ME": "Maine", "MD": "Maryland",
    "MA": "Massachusetts", "MI": "Michigan", "MN": "Minnesota", "MS": "Mississippi", "MO": "Missouri",
    "MT": "Montana", "NE": "Nebraska", "NV": "Nevada", "NH": "New Hampshire", "NJ": "New Jersey",
    "NM": "New Mexico", "NY": "New York", "NC": "North Carolina", "ND": "North Dakota", "OH": "Ohio",
    "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania", "RI": "Rhode Island", "SC": "South Carolina",
    "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas", "UT": "Utah", "VT": "Vermont",
    "VA": "Virginia", "WA": "Washington", "WV": "West Virginia", "WI": "Wisconsin", "WY": "Wyoming"
}

# Function to find and play audio file
def check_state():
    code = entry.get().strip().upper()
    full_name = states.get(code)
    if full_name:
        result_label.config(text=f"{code} is {full_name}")
        file_name = f"{full_name.lower().replace(' ', '-')}.mp3"
        audio_file = resource_path(os.path.join("audio", file_name))
        if os.path.isfile(audio_file):
            try:
                pygame.mixer.music.stop()
                pygame.mixer.music.load(audio_file)
                pygame.mixer.music.play()
            except Exception as e:
                messagebox.showerror("Audio Error", f"Could not play audio file.\n{e}")
        else:
            messagebox.showwarning("Audio Missing", f"Audio file '{file_name}' not found.")
    else:
        messagebox.showerror("Not Found", f"No state found for '{code}'")

# GUI setup
root = tk.Tk()
root.title("State Lookup")
root.geometry("250x250")
root.resizable(False, False)
root.attributes('-topmost', True)

entry = tk.Entry(root, font=("Arial", 18), justify="center")
entry.pack(pady=30)
entry.focus()

# Bind Enter and Tab to trigger the action
entry.bind("<Return>", lambda event: check_state())
entry.bind("<Tab>", lambda event: check_state())

btn = tk.Button(root, text="Find & Play", command=check_state, font=("Arial", 12))
btn.pack()

result_label = tk.Label(root, text="", font=("Arial", 14), fg="blue")
result_label.pack(pady=20)

root.mainloop()
