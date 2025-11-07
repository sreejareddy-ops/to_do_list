# To-Do List Manager (Tkinter + JSON)

Objective
---------
Build a clean, professional To-Do List desktop application using Python 3 and Tkinter that allows users to create, view, update, complete, and delete tasks with persistent storage in a local JSON file.

Features Implemented
--------------------
- Add New Task (with input validation)
- View All Tasks (list shows number and status: ✅ Completed / 🕒 Pending)
- Update Task (edit selected task)
- Mark Task as Completed (single or multiple selection)
- Delete Task (with confirmation)
- Persistent Storage via `tasks.json` (auto-load on start, safe save on changes and exit)
- Exit safely: tasks are saved on window close
- Input validation, exception handling, and status messages

Files
-----
- todo_app.py — Main Python script with the Tkinter GUI and JSON persistence.
- tasks.json — Created automatically when you add/save tasks (not included initially).

Algorithm / Workflow
--------------------
1. On startup, the app tries to load tasks from `tasks.json`. If the file is missing or malformed, it starts with an empty list.
2. The GUI is created: input entry, listbox, and action buttons (Add, Update, Mark Completed, Delete, Exit).
3. User actions:
   - Add: validate input, append task to list, save to disk, refresh list.
   - Update: select one task, open an edit dialog, validate, save, refresh.
   - Mark Completed: select one or more tasks, mark them as completed, save, refresh.
   - Delete: select tasks, confirm deletion, remove, save, refresh.
4. On close, the app saves the current tasks and exits.

Code Explanation (important functions)
--------------------------------------
- load_tasks():
  Loads tasks from `tasks.json`. Validates structure and recovers gracefully on error.

- save_tasks():
  Writes the tasks list to disk using a temp-file-then-replace pattern to reduce corruption risk.

- refresh_task_list():
  Updates the Listbox contents to reflect `self.tasks`. Displays an index and status emoji.

- add_task():
  Reads the entry field, validates, appends a new task dict `{"task": "...", "completed": False}`, saves and refreshes.

- update_task():
  Uses a simple dialog to let the user edit the selected task's description. Validates non-empty input.

- mark_completed():
  Marks selected task(s) as completed (True), saves and refreshes.

- delete_task():
  Confirms deletion and removes selected task(s) safely, then saves.

- on_double_click():
  Quick edit: double-click an item to open the update dialog.

Data Structure
--------------
Tasks are maintained as a list of dictionaries in memory:
```
{"task": "Buy groceries", "completed": False}
```

UI Design Notes
---------------
- Title: "To-Do List Manager"
- Entry widget to type tasks; Enter key adds the task.
- Buttons:
  - Add (green)
  - Update (orange)
  - Mark Completed (blue)
  - Delete (red)
  - Exit (gray)
- Tasks are displayed in a Listbox with emoji status and numbered indices.

How to Run
----------
1. Ensure Python 3.x is installed.
2. Save `todo_app.py` in a folder.
3. Run:
   ```
   python todo_app.py
   ```
4. `tasks.json` will be created in the same folder when tasks are first saved.

Future Enhancements
-------------------
- Task priorities (High, Medium, Low) with color-coding.
- Search/filter tasks and sort by status/priority.
- Dark/light theme toggle.
- Persist timestamps (created_at, completed_at) and show them.
- Export/import tasks (CSV, JSON) and cloud sync option (e.g., Google Drive/Dropbox).
- Unit tests and packaging as a standalone executable (PyInstaller).
- Add undo/redo and bulk operations.

Notes
-----
- The app uses an atomic save (write `.tmp` then replace). If you move or delete `tasks.json` manually while the app runs, it will start with an empty list but will recreate the file on save.
- The UI uses standard Tkinter widgets for compatibility across platforms.

Enjoy using the To-Do List Manager! If you want, I can:
- Add task priority and filtering,
- Provide a packaged executable for Windows/macOS,
- Or convert the layout to use a Treeview for richer columns.
