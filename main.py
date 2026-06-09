import tkinter as tk

# --- Theme Configuration ---
bg_color = "#1A1A1A"
accent_color = "#6200EE"
text_color = "#FFFFFF"
coral_pink = "#FF4081"
input_bg = "#333333"

window = tk.Tk()
window.title("Task Tracker")
window.geometry("550x650")
window.configure(bg=bg_color)

# --- State Management ---
all_tasks = []
is_masked = False

# --- Header Section ---
tk.Label(text="Focus List", font=("Helvetica", 28, "bold"), bg=bg_color, fg=text_color).pack(pady=(30, 5))
tk.Label(text="Maximize your daily productivity by tracking your top goals.", 
         font=("Helvetica", 10), bg=bg_color, fg="#AAAAAA").pack(pady=(0, 20))

# --- Input Section ---
tk.Label(text="Enter your priority task here:", font=("Helvetica", 10, "bold"), 
         bg=bg_color, fg=text_color).pack(anchor="w", padx=65)

input_frame = tk.Frame(window, bg=input_bg, padx=5, pady=5)
input_frame.pack(fill="x", padx=60, pady=(5, 15))

inputBox = tk.Entry(input_frame, font=("Helvetica", 14), bg=input_bg, fg=text_color, 
                    insertbackground="white", borderwidth=0, relief="flat")
inputBox.pack(fill="x", ipady=8)

# --- Logic & Buttons ---
def update_list():
    taskList.delete(0, tk.END)
    for task in all_tasks:
        display = "******" if is_masked else task
        taskList.insert(tk.END, f"  • {display}")

def addTask():
    task = inputBox.get()
    if task:
        all_tasks.append(task)
        update_list()
        inputBox.delete(0, tk.END)

tk.Button(text="Add Task", font=("Helvetica", 12, "bold"), bg=accent_color, fg=text_color, 
          command=addTask, borderwidth=0, cursor="hand2", pady=10).pack(fill="x", padx=60)

# --- List Section ---
tk.Label(text="Your priority tasks are listed below:", font=("Helvetica", 10, "bold"), 
         bg=bg_color, fg=text_color).pack(anchor="w", padx=65, pady=(20, 5))

list_container = tk.Frame(window, bg="#2D2D2D", padx=15, pady=15)
list_container.pack(fill="x", padx=60, pady=(0, 15))

taskList = tk.Listbox(list_container, height=10, bg="#2D2D2D", fg=text_color, 
                      font=("Helvetica", 13), borderwidth=0, highlightthickness=0, 
                      selectbackground="#444444")
taskList.pack(fill="both", expand=True)

# --- Button Section (Side-by-Side) ---
def toggleMask():
    global is_masked
    is_masked = not is_masked
    update_list()

def clearAll():
    all_tasks.clear()
    update_list()

btn_frame = tk.Frame(window, bg=bg_color)
btn_frame.pack(fill="x", padx=60)

# Toggle Button
tk.Button(btn_frame, text="Show/Hide", font=("Helvetica", 10, "bold"), bg="#444444", fg=text_color, 
          command=toggleMask, borderwidth=0, cursor="hand2", pady=8).pack(side="left", fill="x", expand=True, padx=(0, 5))

# Clear Button
tk.Button(btn_frame, text="Clear All", font=("Helvetica", 10, "bold"), bg=coral_pink, fg="white", 
          command=clearAll, borderwidth=0, cursor="hand2", pady=8).pack(side="right", fill="x", expand=True, padx=(5, 0))

window.mainloop()