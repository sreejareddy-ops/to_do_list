#!/usr/bin/env python3
"""
To-Do List Manager (Tkinter + JSON persistence)

File: todo_app.py
Author: GitHub Copilot (as requested)
Description: A professional To-Do List application using Tkinter with JSON-backed persistence.
Python: 3.x
"""

import json
import os
import tkinter as tk
from tkinter import messagebox, simpledialog, ttk

TASKS_FILE = "tasks.json"


class ToDoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List Manager")
        self.root.geometry("600x420")
        self.root.resizable(False, False)

        # Task data: list of dicts: {"task": str, "completed": bool}
        self.tasks = []

        # Build GUI
        self._build_gui()

        # Load tasks from disk
        self.load_tasks()
        self.refresh_task_list()

        # Ensure data saved on exit
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

    # -------------------------
    # GUI setup
    # -------------------------
    def _build_gui(self):
        # Top frame: input + add button
        top_frame = ttk.Frame(self.root, padding=(10, 10, 10, 5))
        top_frame.pack(fill="x")

        self.task_var = tk.StringVar()
        self.entry = ttk.Entry(top_frame, textvariable=self.task_var, width=56)
        self.entry.pack(side="left", padx=(0, 8), ipady=4)
        self.entry.bind("<Return>", lambda e: self.add_task())

        add_btn = tk.Button(
            top_frame,
            text="Add",
            bg="#4CAF50",
            fg="white",
            width=10,
            command=self.add_task,
        )
        add_btn.pack(side="left")

        # Middle frame: listbox + scrollbar
        middle_frame = ttk.Frame(self.root, padding=(10, 5, 10, 5))
        middle_frame.pack(fill="both", expand=True)

        # Listbox with scrollbar
        self.listbox = tk.Listbox(
            middle_frame,
            selectmode=tk.EXTENDED,
            font=("Segoe UI", 11),
            activestyle="none",
            highlightthickness=1,
            bd=0,
        )
        self.listbox.pack(side="left", fill="both", expand=True)
        self.listbox.bind("<Double-1>", self.on_double_click)

        scrollbar = ttk.Scrollbar(middle_frame, orient="vertical", command=self.listbox.yview)
        scrollbar.pack(side="right", fill="y")
        self.listbox.config(yscrollcommand=scrollbar.set)

        # Bottom frame: action buttons
        bottom_frame = ttk.Frame(self.root, padding=(10, 8, 10, 10))
        bottom_frame.pack(fill="x")

        update_btn = tk.Button(
            bottom_frame,
            text="Update",
            bg="#FFA500",
            fg="white",
            width=14,
            command=self.update_task,
        )
        update_btn.pack(side="left", padx=6)

        complete_btn = tk.Button(
            bottom_frame,
            text="Mark Completed",
            bg="#2196F3",
            fg="white",
            width=14,
            command=self.mark_completed,
        )
        complete_btn.pack(side="left", padx=6)

        delete_btn = tk.Button(
            bottom_frame,
            text="Delete",
            bg="#F44336",
            fg="white",
            width=14,
            command=self.delete_task,
        )
        delete_btn.pack(side="left", padx=6)

        exit_btn = tk.Button(
            bottom_frame,
            text="Exit",
            bg="#6c757d",
            fg="white",
            width=14,
            command=self.on_closing,
        )
        exit_btn.pack(side="right", padx=6)

        # Helpful status label
        self.status_var = tk.StringVar(value="Ready")
        status_bar = ttk.Label(self.root, textvariable=self.status_var, anchor="w", padding=(10, 4))
        status_bar.pack(fill="x", side="bottom")

    # -------------------------
    # Persistence
    # -------------------------
    def load_tasks(self):
        """Load existing tasks from JSON file. If file not found, start with empty list."""
        if not os.path.exists(TASKS_FILE):
            self.tasks = []
            return
        try:
            with open(TASKS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, list):
                # Validate items
                valid = []
                for item in data:
                    if isinstance(item, dict) and "task" in item:
                        valid.append({"task": str(item.get("task", "")).strip(), "completed": bool(item.get("completed", False))})
                self.tasks = valid
            else:
                self.tasks = []
        except (json.JSONDecodeError, IOError) as e:
            messagebox.showwarning("Load Error", f"Could not read {TASKS_FILE}. Starting with an empty list.\n\n{e}")
            self.tasks = []

    def save_tasks(self):
        """Save current tasks to JSON file. Uses atomic write pattern (write temp then replace)."""
        tmp_file = TASKS_FILE + ".tmp"
        try:
            with open(tmp_file, "w", encoding="utf-8") as f:
                json.dump(self.tasks, f, indent=2, ensure_ascii=False)
            os.replace(tmp_file, TASKS_FILE)
            self.status_var.set("Tasks saved")
        except Exception as e:
            messagebox.showerror("Save Error", f"Could not save tasks to {TASKS_FILE}.\n\n{e}")
            self.status_var.set("Save failed")

    # -------------------------
    # UI refresh & helpers
    # -------------------------
    def refresh_task_list(self):
        """Refresh the Listbox display to reflect the current self.tasks list."""
        self.listbox.delete(0, tk.END)
        for idx, item in enumerate(self.tasks, start=1):
            status = "✅ Completed" if item.get("completed") else "🕒 Pending"
            display_text = f"{idx}. [{status}] {item.get('task')}"
            self.listbox.insert(tk.END, display_text)
        self.status_var.set(f"{len(self.tasks)} task(s)")

    def get_selected_indices(self):
        """Return list of selected task indices (0-based)."""
        sel = self.listbox.curselection()
        return [int(i) for i in sel]

    # -------------------------
    # CRUD operations
    # -------------------------
    def add_task(self):
        """Add a new task from the Entry widget."""
        text = self.task_var.get().strip()
        if not text:
            messagebox.showinfo("Input required", "Please enter a task description.")
            return
        new_task = {"task": text, "completed": False}
        self.tasks.append(new_task)
        self.save_tasks()
        self.refresh_task_list()
        self.task_var.set("")
        self.entry.focus_set()

    def update_task(self):
        """Update the selected task's description using a simple dialog."""
        selected = self.get_selected_indices()
        if not selected:
            messagebox.showinfo("Select task", "Please select a task to update (you can select only one).")
            return
        # For update, force single selection (use the first selected)
        idx = selected[0]
        current_text = self.tasks[idx]["task"]
        new_text = simpledialog.askstring("Update Task", "Edit the task description:", initialvalue=current_text, parent=self.root)
        if new_text is None:
            # user cancelled
            return
        new_text = new_text.strip()
        if not new_text:
            messagebox.showinfo("Input required", "Task description cannot be empty.")
            return
        self.tasks[idx]["task"] = new_text
        self.save_tasks()
        self.refresh_task_list()

    def mark_completed(self):
        """Mark one or more selected tasks as completed."""
        selected = self.get_selected_indices()
        if not selected:
            messagebox.showinfo("Select task(s)", "Please select one or more tasks to mark as completed.")
            return
        for idx in selected:
            self.tasks[idx]["completed"] = True
        self.save_tasks()
        self.refresh_task_list()

    def delete_task(self):
        """Delete selected tasks after confirmation."""
        selected = self.get_selected_indices()
        if not selected:
            messagebox.showinfo("Select task(s)", "Please select one or more tasks to delete.")
            return
        count = len(selected)
        msg = f"Are you sure you want to permanently delete the selected {count} task(s)?"
        if not messagebox.askyesno("Confirm Delete", msg):
            return
        # Remove from tasks list in reverse order to preserve indices
        for idx in sorted(selected, reverse=True):
            try:
                self.tasks.pop(idx)
            except IndexError:
                pass
        self.save_tasks()
        self.refresh_task_list()

    # -------------------------
    # Event handlers
    # -------------------------
    def on_double_click(self, event):
        """Double click on an item opens update dialog for quick edit."""
        # Use nearest to support clicks outside selection
        idx = self.listbox.nearest(event.y)
        if idx is None:
            return
        # Select the item
        self.listbox.selection_clear(0, tk.END)
        self.listbox.selection_set(idx)
        self.update_task()

    def on_closing(self):
        """Save tasks and close application safely."""
        try:
            self.save_tasks()
        except Exception:
            # save_tasks already handles errors and reports them
            pass
        self.root.destroy()


def main():
    root = tk.Tk()
    app = ToDoApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()