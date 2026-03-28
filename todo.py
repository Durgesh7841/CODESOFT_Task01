import tkinter as tk
from tkinter import messagebox
import json
import os

TASKS_FILE = "tasks.json"

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List")
        self.root.geometry("450x550")
        self.root.resizable(False, False)
        
        # Load data
        self.tasks = []
        self.load_tasks()
        
        self.setup_ui()

    def load_tasks(self):
        if os.path.exists(TASKS_FILE):
            try:
                with open(TASKS_FILE, "r") as f:
                    self.tasks = json.load(f)
            except Exception as e:
                print(f"Error loading tasks: {e}")
                self.tasks = []
        else:
            self.tasks = []

    def save_tasks(self):
        try:
            with open(TASKS_FILE, "w") as f:
                json.dump(self.tasks, f, indent=4)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save tasks: {e}")

    def setup_ui(self):
        # Title
        title_label = tk.Label(self.root, text="My Tasks", font=("Helvetica", 24, "bold"))
        title_label.pack(pady=15)
        
        # Main Frame
        main_frame = tk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Listbox with Scrollbar
        list_frame = tk.Frame(main_frame)
        list_frame.pack(fill=tk.BOTH, expand=True)
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.task_listbox = tk.Listbox(
            list_frame, 
            font=("Helvetica", 12), 
            selectbackground="#a6a6a6",
            yscrollcommand=scrollbar.set,
            height=15
        )
        self.task_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.task_listbox.yview)
        
        # Event binding
        self.task_listbox.bind('<Double-1>', self.toggle_complete_event)
        
        # Input Frame
        input_frame = tk.Frame(self.root)
        input_frame.pack(fill=tk.X, padx=20, pady=10)
        
        self.task_entry = tk.Entry(input_frame, font=("Helvetica", 14))
        self.task_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        self.task_entry.bind('<Return>', lambda event: self.add_task())
        
        add_btn = tk.Button(input_frame, text="Add Task", font=("Helvetica", 12), bg="#4caf50", fg="white", command=self.add_task)
        add_btn.pack(side=tk.RIGHT)
        
        # Buttons Frame
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(fill=tk.X, padx=20, pady=(0, 20))
        
        complete_btn = tk.Button(btn_frame, text="Mark Completed", font=("Helvetica", 11), bg="#2196f3", fg="white", command=self.toggle_complete)
        complete_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 5))
        
        delete_btn = tk.Button(btn_frame, text="Delete Task", font=("Helvetica", 11), bg="#f44336", fg="white", command=self.delete_task)
        delete_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=5)
        
        clear_btn = tk.Button(btn_frame, text="Clear All", font=("Helvetica", 11), bg="#ff9800", fg="white", command=self.clear_tasks)
        clear_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(5, 0))
        
        self.refresh_listbox()

    def refresh_listbox(self):
        self.task_listbox.delete(0, tk.END)
        for index, task in enumerate(self.tasks):
            status = "✓" if task.get("completed", False) else " "
            display_text = f"[{status}] {task['title']}"
            self.task_listbox.insert(tk.END, display_text)
            
            if task.get("completed", False):
                self.task_listbox.itemconfig(index, fg="gray")
            else:
                self.task_listbox.itemconfig(index, fg="black")

    def add_task(self):
        title = self.task_entry.get().strip()
        if title:
            new_task = {
                "title": title,
                "completed": False
            }
            self.tasks.append(new_task)
            self.save_tasks()
            self.refresh_listbox()
            self.task_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Warning", "Task cannot be empty!")

    def toggle_complete(self):
        try:
            selected_index = self.task_listbox.curselection()[0]
            self.tasks[selected_index]["completed"] = not self.tasks[selected_index]["completed"]
            self.save_tasks()
            self.refresh_listbox()
            # Reselect the item
            self.task_listbox.selection_set(selected_index)
        except IndexError:
            messagebox.showwarning("Warning", "Please select a task to mark as completed!")

    def toggle_complete_event(self, event):
        self.toggle_complete()

    def delete_task(self):
        try:
            selected_index = self.task_listbox.curselection()[0]
            del self.tasks[selected_index]
            self.save_tasks()
            self.refresh_listbox()
        except IndexError:
            messagebox.showwarning("Warning", "Please select a task to delete!")

    def clear_tasks(self):
        if not self.tasks:
            return
        if messagebox.askyesno("Confirm Clear", "Are you sure you want to delete all tasks?"):
            self.tasks.clear()
            self.save_tasks()
            self.refresh_listbox()

if __name__ == "__main__":
    # Change working directory so tasks.json is generated here correctly
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()
