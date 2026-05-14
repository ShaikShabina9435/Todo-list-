import tkinter as tk
from tkinter import messagebox

# Main Window
root = tk.Tk()
root.title("Modern To-Do List")
root.geometry("500x650")
root.config(bg="#0f172a")
root.resizable(False, False)

# Functions
def add_task():
    task = task_entry.get()

    if task != "":
        task_listbox.insert(tk.END, "✔ " + task)
        task_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Please enter a task!")

def delete_task():
    try:
        selected = task_listbox.curselection()[0]
        task_listbox.delete(selected)
    except:
        messagebox.showwarning("Warning", "Select a task to delete!")

def clear_tasks():
    task_listbox.delete(0, tk.END)

def mark_done():
    try:
        selected = task_listbox.curselection()[0]
        task = task_listbox.get(selected)

        if "✔" in task:
            new_task = task.replace("✔", "✅")
            task_listbox.delete(selected)
            task_listbox.insert(selected, new_task)

    except:
        messagebox.showwarning("Warning", "Select a task!")

# Heading
title = tk.Label(
    root,
    text="✨ Modern To-Do List",
    font=("Arial", 26, "bold"),
    bg="#0f172a",
    fg="#38bdf8"
)
title.pack(pady=20)

# Input Frame
input_frame = tk.Frame(root, bg="#0f172a")
input_frame.pack(pady=10)

# Entry Box
task_entry = tk.Entry(
    input_frame,
    width=24,
    font=("Arial", 18),
    bg="#1e293b",
    fg="white",
    bd=0,
    insertbackground="white"
)
task_entry.grid(row=0, column=0, padx=10, ipady=10)

# Add Button
add_btn = tk.Button(
    input_frame,
    text="Add",
    font=("Arial", 14, "bold"),
    bg="#10b981",
    fg="white",
    bd=0,
    padx=15,
    pady=10,
    cursor="hand2",
    command=add_task
)
add_btn.grid(row=0, column=1)

# Listbox Frame
list_frame = tk.Frame(root, bg="#0f172a")
list_frame.pack(pady=20)

# Scrollbar
scrollbar = tk.Scrollbar(list_frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

# Task Listbox
task_listbox = tk.Listbox(
    list_frame,
    width=35,
    height=15,
    font=("Arial", 16),
    bg="#111827",
    fg="white",
    selectbackground="#38bdf8",
    bd=0,
    activestyle="none",
    yscrollcommand=scrollbar.set
)

task_listbox.pack()

scrollbar.config(command=task_listbox.yview)

# Buttons Frame
btn_frame = tk.Frame(root, bg="#0f172a")
btn_frame.pack(pady=20)

# Done Button
done_btn = tk.Button(
    btn_frame,
    text="Mark Done",
    font=("Arial", 13, "bold"),
    bg="#06b6d4",
    fg="white",
    bd=0,
    padx=15,
    pady=10,
    cursor="hand2",
    command=mark_done
)
done_btn.grid(row=0, column=0, padx=10)

# Delete Button
delete_btn = tk.Button(
    btn_frame,
    text="Delete",
    font=("Arial", 13, "bold"),
    bg="#ef4444",
    fg="white",
    bd=0,
    padx=20,
    pady=10,
    cursor="hand2",
    command=delete_task
)
delete_btn.grid(row=0, column=1, padx=10)

# Clear Button
clear_btn = tk.Button(
    btn_frame,
    text="Clear All",
    font=("Arial", 13, "bold"),
    bg="#f59e0b",
    fg="white",
    bd=0,
    padx=20,
    pady=10,
    cursor="hand2",
    command=clear_tasks
)
clear_btn.grid(row=0, column=2, padx=10)

# Footer
footer = tk.Label(
    root,
    text="Python Tkinter Interactive Project",
    font=("Arial", 11),
    bg="#0f172a",
    fg="gray"
)
footer.pack(side="bottom", pady=15)

# Run App
root.mainloop()