import os
import tkinter as tk
from tkinter import ttk, messagebox


def create_full_path(file_path: str, output_widget, max_depth=3):
    if not file_path.strip():
        messagebox.showwarning("Input Error", "Please enter a file path!")
        return

    directory = os.path.dirname(file_path)

    # Create missing directories
    if directory:
        os.makedirs(directory, exist_ok=True)

    # Create the file if it doesn't exist
    if not os.path.exists(file_path):
        with open(file_path, "w") as f:
            pass

    # Clear previous output
    output_widget.delete("1.0", tk.END)

    # Print folder tree (limited depth)
    output_widget.insert(tk.END, f"📂 Folder Tree for: {os.path.dirname(file_path)}\n\n")
    print_tree(os.path.dirname(file_path), output_widget, depth=0, max_depth=max_depth)


def print_tree(root, output_widget, prefix="", depth=0, max_depth=3):
    """Recursively prints the folder tree up to max_depth levels."""
    if not os.path.exists(root) or depth > max_depth:
        return
    
    try:
        items = sorted(os.listdir(root))
    except PermissionError:
        return  # Skip folders we cannot access
    
    for index, item in enumerate(items):
        path = os.path.join(root, item)
        connector = "└── " if index == len(items) - 1 else "├── "
        output_widget.insert(tk.END, prefix + connector + item + "\n")
        if os.path.isdir(path) and depth < max_depth:
            extension = "    " if index == len(items) - 1 else "│   "
            print_tree(path, output_widget, prefix + extension, depth + 1, max_depth)


# ---------------- UI Setup ----------------
root = tk.Tk()
root.title("Folder & File Creator")
root.geometry("650x450")

# Input field
frame = ttk.Frame(root, padding=10)
frame.pack(fill="x")

ttk.Label(frame, text="Enter File Path:").pack(side="left")
file_path_var = tk.StringVar()
file_entry = ttk.Entry(frame, textvariable=file_path_var, width=50)
file_entry.pack(side="left", padx=5)

def on_create():
    create_full_path(file_path_var.get(), output_text)

ttk.Button(frame, text="Create", command=on_create).pack(side="left")

# Output area
output_text = tk.Text(root, wrap="none", font=("Consolas", 10))
output_text.pack(expand=True, fill="both", padx=10, pady=10)

root.mainloop()
