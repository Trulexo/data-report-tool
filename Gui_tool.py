import tkinter as tk
from tkinter import filedialog, messagebox
import pandas as pd

# Create the main window
window = tk.Tk()
window.title("Automated Data Report")
window.geometry("500x600")

# Title label

title = tk.Label(window, text="Automated Data Report Tool", font=("Arial", 16))
title.pack(pady=20)

# Variable to store the file path
filepath = tk.StringVar()
filepath.set("No file selected...")


# File label - shows which file is selected
file_label = tk.Label(window, textvariable=filepath, font=("Arial", 10), fg="gray", wraplength=400)
file_label.pack(pady=5)


# Browse button - open file picker

def browse_file():
    file = filedialog.askopenfilename(
        title="Select a CSV file",
        filetypes=[("CSV files", "*.csv")]
    )
    if file:
        filepath.set(file)


# Browse button
browse_btn = tk.Button(window, text="Browse for CSV file", command=browse_file, width=20)
browse_btn.pack(pady=10)

# Section Label
options_label = tk.Label(window, text="What would you like to do?", font=("Arial", 11))
options_label.pack(pady=10)


# Button functions
def run_full_report():
    file = filepath.get()
    if file == "No file selected...":
        messagebox.showerror("Error", "Please select a CSV file first!")
        return
    try:
        df = pd.read_csv(file)
        df = df.drop_duplicates()
        df = df.dropna(how='all')
        df.to_excel("Clean_report.xlsx", index=False)
        rows = len(df)
        cols = len(df.columns)
        result_box.config(state="normal")
        result_box.delete("1.0", tk.END)
        result_box.insert(tk.END,
            f"File loaded successfully!\n"
            f"Total rows: {rows}\n"
            f"Total columns: {cols}\n"
            f"Clean report saved as Clean_report.xlsx!"
        )
        result_box.config(state="disabled")
    except Exception as e:
        messagebox.showerror("Error", f"Something went wrong:\n{e}")

def run_clean_report():
    file = filepath.get()
    if file == "No file selected...":
        messagebox.showerror("Error", "Please select a CSV file first!")
        return
    try:
        df = pd.read_csv(file)
        before = len(df)
        df = df.drop_duplicates()
        df = df.dropna(how='all')
        after = len(df)
        df.to_excel("Clean_report.xlsx", index=False)
        messagebox.showinfo(
            "Cleaning Done!",
            f"Rows before cleaning: {before}\n"
            f"Rows after cleaning: {after}\n"
            f"Rows removed: {before - after}\n\n"
            f"Saved as Clean_report.xlsx!"
        )
    except Exception as e:
        messagebox.showerror("Error", f"Something went wrong:\n{e}")


def run_summary_only():
    file = filepath.get()
    if file == "No file selected...":
        messagebox.showerror("Error", "Please select a CSV file first!")
        return
    try:
        df = pd.read_csv(file)
        df = df.drop_duplicates()
        df = df.dropna(how='all')
        rows = len(df)
        cols = len(df.columns)
        stats = df.describe().round(2).to_string()
        messagebox.showinfo("Summary",
                            f"Total rows: {rows}\n"
                            f"Total columns: {cols}\n\n"
                            f"{stats}")
    except Exception as e:
        messagebox.showerror("Error", f"Something went wrong:\n{e}")




# The 3 buttons
btn1 = tk.Button(window, text="1 - Run Full Report", command=run_full_report, width=25, bg="#4CAF50", fg="white")
btn1.pack(pady=5)

btn2 = tk.Button(window, text="2 - Just Clean the Data", command=run_clean_report, width=25, bg="#2196F3", fg="white")
btn2.pack(pady=5)

btn3 = tk.Button(window, text="3 - Just View the Summary", command=run_summary_only, width=25, bg="#FF9800", fg="white")
btn3.pack(pady=5)


# Results section label

results_label = tk.Label(window, text="Results:", font=("Arial", 11))
results_label.pack(pady=5)

# Text box display results

result_box = tk.Text(window, height=10, width=55, font=("Arial", 10))
result_box.pack(pady=5)
result_box.config(state="disabled")


# Start the window

window.mainloop()