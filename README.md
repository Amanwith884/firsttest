# 📋 Python CSV-Based Task Management System

A robust, console-based task management application built entirely in Python using standard libraries (`csv` and `os`). It features persistent CSV file storage, priority-based sorting, error-safe input handling, and unique ID tracking.

## ✨ Features
- **Task Management:** Add new tasks, search by ID, view all active tasks, and remove tasks securely.
- **Priority Sorting:** Automatically sorts tasks by priority (`3: High`, `2: Medium`, `1: Low`) upon insertion.
- **Persistent Storage:** Automatically synchronizes and saves all changes to a local `tasks.csv` file.
- **Error Handling:** Gracefully handles invalid numeric entries, menu inputs, and missing/corrupted file scenarios.
- **Clean Interactive CLI:** Simple terminal-based user menu with clean feedback prompts.

## 🚀 How to Run

1. Make sure Python 3.x is installed on your system.
2. Save the script code into a file named `main.py`.
3. Open your terminal or command prompt in the project directory and run:

```bash
python main.py
```
Sample Session
Plaintext
============== WELCOME ==============
1. add Task
2. search task
3. show tasks
4. remove task
5. exit
enter your choice: 1
Performer name:: Alice
Discription: Fix database bug
performer id: 101
priority (1 low, 2 medium, 3 high): 3
task added.
🧠 Design Notes
Data Persistence: Automatically creates a CSV header if the file doesn't exist and rewrites/appends data safely on updates.

ID Validation: Prevents duplicate task IDs from being added to the system.

Separation of Concerns: Core logic (Task, Task_List) is cleanly separated from the command-line interface execution functions (run_add, run_search, etc.).
