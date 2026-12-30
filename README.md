# ✅ TaskFlow Pro – To-Do List Management System

![Python](https://img.shields.io/badge/Python-3.14-blue?logo=python)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-purple)
![Version](https://img.shields.io/badge/Version-1.0.0-blue)
![Tests](https://img.shields.io/badge/Tests-12%2F12%20Passed-brightgreen)
![Platform](https://img.shields.io/badge/Platform-Windows-blue?logo=windows)

A modern desktop task management application developed
using Python, Tkinter and JSON file handling.

Developed as Task 02 of the Python Developer Internship
at Auspify Technologies.

## 📥 Download Application

[![Download TaskFlow Pro](https://img.shields.io/badge/Download-TaskFlow%20Pro-6366f1?style=for-the-badge&logo=windows)](https://github.com/vishal-hacks/TaskFlow-Pro/releases/latest)

- Version: v1.0.0
- Platform: Windows
- No separate Python installation required.

## 📌 Project Overview

TaskFlow Pro helps users organize their daily activities,
manage priorities, track deadlines and monitor task
completion progress through a professional graphical
user interface.

## ✨ Key Features

- Add new tasks
- View all tasks
- Update existing tasks
- Mark tasks as completed
- Reopen completed tasks
- Delete tasks with confirmation
- Automatic JSON data storage
- Task priority management
- Due date management
- Real-time task search
- Pending and completed task filters
- Dashboard statistics
- Task completion progress bar
- Dark and light themes
- Input validation and error handling
- Custom application icon
- Windows executable packaging

## 🏢 Internship Requirements

| Requirement             | Implementation |
| ----------------------- | -------------- |
| Add Tasks               | Implemented    |
| Display All Tasks       | Implemented    |
| Mark Tasks as Completed | Implemented    |
| Delete Unwanted Tasks   | Implemented    |
| Save Task Data to File  | Implemented    |

## 🛠️ Technologies Used

| Technology  | Purpose                    |
| ----------- | -------------------------- |
| Python      | Application Development    |
| Tkinter     | Graphical User Interface   |
| JSON        | Local Data Storage         |
| OOP         | Modular Programming        |
| UUID        | Unique Task Identification |
| Datetime    | Date Management            |
| Unittest    | Automated Testing          |
| Pillow      | Application Icon Creation  |
| PyInstaller | Windows EXE Packaging      |

## 📂 Project Structure

```text
TaskFlow-Pro/
│
├── main.py
├── gui.py
├── task_manager.py
├── config.py
├── create_icon.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── assets/
│   └── icons/
│       ├── taskflow.png
│       └── taskflow.ico
│
├── screenshots/
│   ├── dashboard.png
│   ├── add-task.png
│   ├── all-tasks.png
│   ├── additional-task.png
│   ├── completed-tasks.png
│   ├── pending-tasks.png
│   ├── delete-task.png
│   ├── deleted-task.png
│   ├── search-task.png
│   ├── task-progress.png
│   ├── dark-mode.png
│   ├── light-mode.png
│   ├── json-storage.png
│   └── unit-testing.png
│
└── tests/
    └── test_task_manager.py
```

## 🚀 Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/vishal-hacks/TaskFlow-Pro.git
```

### Step 2: Open Project Folder

```bash
cd TaskFlow-Pro
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Run Application

```bash
python main.py
```

No external runtime dependencies are required.

## 📖 How to Use

1. Enter a task name.
2. Select Low, Medium or High priority.
3. Enter an optional due date.
4. Click Add Task.
5. Select a task to update or delete it.
6. Mark tasks as completed or reopen them.
7. Use search and status filters.
8. Monitor your progress on the dashboard.
9. Switch between dark and light themes.

## 💾 JSON Data Storage

TaskFlow Pro automatically saves task information
in a local JSON file.

Windows data storage location:

```text
%LOCALAPPDATA%\TaskFlow-Pro\tasks.json
```

Tasks remain available after closing and reopening
the application.

## 📸 Application Screenshots

### 1. Dashboard

![Dashboard](./screenshots/dashboard.png)

### 2. Add Task

![Add Task](./screenshots/add-task.png)

### 3. All Tasks

![All Tasks](./screenshots/all-tasks.png)

### 4. Additional Task

![Additional Task](./screenshots/additional-task.png)

### 5. Completed Tasks

![Completed Tasks](./screenshots/completed-tasks.png)

### 6. Pending Tasks

![Pending Tasks](./screenshots/pending-tasks.png)

### 7. Delete Task Confirmation

![Delete Task](./screenshots/delete-task.png)

### 8. Task Deleted Successfully

![Deleted Task](./screenshots/deleted-task.png)

### 9. Search Task

![Search Task](./screenshots/search-task.png)

### 10. Task Completion Progress

![Task Progress](./screenshots/task-progress.png)

### 11. Dark Mode

![Dark Mode](./screenshots/dark-mode.png)

### 12. Light Mode

![Light Mode](./screenshots/light-mode.png)

### 13. JSON Data Storage

![JSON Storage](./screenshots/json-storage.png)

### 14. Automated Unit Testing

![Unit Testing](./screenshots/unit-testing.png)

## 🧪 Automated Testing

Run all unit tests:

```bash
python -m unittest discover -s tests -v
```

### Test Results

| Test                        | Status |
| --------------------------- | ------ |
| Add Task                    | Passed |
| Default Priority            | Passed |
| Update Task                 | Passed |
| Complete Task               | Passed |
| Reopen Task                 | Passed |
| Delete Task                 | Passed |
| Empty Title Validation      | Passed |
| Initial Empty Tasks         | Passed |
| Invalid Date Validation     | Passed |
| Invalid Priority Validation | Passed |
| JSON Data Storage           | Passed |
| Task Statistics             | Passed |

- Total Tests: 12
- Passed: 12
- Failed: 0
- Success Rate: 100%

## 📦 Windows EXE Build

Install build dependencies:

```bash
python -m pip install pillow pyinstaller
```

Generate application icons:

```bash
python create_icon.py
```

Build executable:

```powershell
python -m PyInstaller --noconfirm --clean --onefile --windowed --name "TaskFlow-Pro" --icon "assets/icons/taskflow.ico" --add-data "assets/icons/taskflow.ico;assets/icons" main.py
```

Executable location:

```text
dist/TaskFlow-Pro.exe
```

## 🎯 Learning Outcomes

- Python Programming
- Object-Oriented Programming
- Lists and Dictionaries
- CRUD Operations
- JSON File Handling
- Desktop GUI Development
- Event Handling
- Input Validation
- Exception Handling
- Automated Unit Testing
- Software Packaging
- Git and GitHub

## 🏢 Internship Details

| Field        | Information            |
| ------------ | ---------------------- |
| Company      | Auspify Technologies   |
| Internship   | Python Developer       |
| Task Number  | 02                     |
| Task Name    | To-Do List Application |
| Difficulty   | Easy                   |
| Project Name | TaskFlow Pro           |
| Version      | 1.0.0                  |

## 👨‍💻 Developer

**Vishal Rakhonde**

Python Developer Intern

GitHub: https://github.com/vishal-hacks

## 🚀 Future Enhancements

- Task reminders
- Task categories
- Calendar integration
- CSV export
- Advanced task analytics

---

⭐ If you find this project useful, consider starring
the repository.

**Developed by Vishal Rakhonde**

**Auspify Technologies | Python Developer Internship**
