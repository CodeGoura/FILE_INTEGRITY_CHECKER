"""FILE INTEGRITY CHECKER 
Monitors file changes by computing and comparing hash values
"""
import hashlib
import json
import os
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext


HASH_FILE = "file_hashes.json"

def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    try:
        with open(file_path,"rb") as file:
            while chunk := file.read(4096):
                sha256.update(chunk)
        return sha256.hexdigest()
    except Exception:
        return None
    
def save_hashes(folder_path, output_box):
    if not folder_path:
        messagebox.showwarning("warning","Please select a folder")
        return
    file_hashes = {}

    output_box.delete(1.0,tk.END)
    output_box.insert(tk.END,"Creating baseline hashes...")

    for root_dir, _, files in os.walk(folder_path):
        for file_name in files:
            file_path = os.path.join(root_dir, file_name)
            file_hashes[file_path] = calculate_hash(file_path)
            output_box.insert(tk.END, f"[HASHED] {file_path}")
            output_box.see(tk.END)

    with open(HASH_FILE, "w") as hash_file:
        json.dump(file_hashes, hash_file, indent=4)

    output_box.insert(tk.END, "Baseline hashes saved successfully.")
    output_box.see(tk.END)

#integrity check

def check_integrity(output_box):
    if not os.path.exists(HASH_FILE):
        messagebox.showerror("ERROR","No baseline hash file found")
        return
    with open(HASH_FILE,'r') as hash_file:
        saved_hashes = json.load(hash_file)
    output_box.delete(1.0, tk.END)
    output_box.insert(tk.END, "checking File Integrity...")

    for file_path, old_hash in saved_hashes.items():
        current_hash = calculate_hash(file_path)

        if current_hash is None:
            output_box.insert(tk.END, f"[REMOVED] {file_path}")

        elif current_hash != old_hash:
            output_box.insert(tk.END, f"[MODIFIED] {file_path}")

        else:
            output_box.insert(tk.END, f"[OK] {file_path}")

        output_box.see(tk.END)

def browse_folder(folder_var):
    folder_selected = filedialog.askdirectory()

    if folder_selected:
        folder_var.set(folder_selected)

#GUI
root = tk.Tk()
root.title("File Integrity Checker")
root.geometry("750x550")
root.config(bg="#f4f1e8")

heading = tk.Label(
    root,
    text="FILE INTEGRITY CHECKER",
    font=("Arial", 22, "bold"),
    bg="#f4f1e8",
    fg="#111111"
)
heading.pack(pady=20)
folder_var = tk.StringVar()

folder_frame = tk.Frame(root, bg="#f4f1e8")
folder_frame.pack(pady=10)

folder_entry = tk.Entry(
    folder_frame,
    textvariable=folder_var,
    width=55,
    font=("Arial", 11)
)
folder_entry.pack(side=tk.LEFT, padx=5)

browse_button = tk.Button(
    folder_frame,
    text="Browse",
    bg="#f05a24",
    fg="white",
    font=("Arial", 10, "bold"),
    padx=15,
    command=lambda: browse_folder(folder_var)
)
browse_button.pack(side=tk.LEFT)

# Buttons
button_frame = tk.Frame(root, bg="#f4f1e8")
button_frame.pack(pady=15)

create_button = tk.Button(
    button_frame,
    text="Create Baseline",
    width=20,
    bg="#2e7d32",
    fg="white",
    font=("Arial", 11, "bold"),
    pady=8,
    command=lambda: save_hashes(folder_var.get(), output_box)
)
create_button.grid(row=0, column=0, padx=10)

check_button = tk.Button(
    button_frame,
    text="Check Integrity",
    width=20,
    bg="#1565c0",
    fg="white",
    font=("Arial", 11, "bold"),
    pady=8,
    command=lambda: check_integrity(output_box)
)
check_button.grid(row=0, column=1, padx=10)

# Output Box
output_box = scrolledtext.ScrolledText(
    root,
    width=90,
    height=22,
    font=("Consolas", 10),
    bg="#ffffff",
    fg="#222222"
)
output_box.pack(pady=20)

root.mainloop()