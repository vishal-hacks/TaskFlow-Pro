import tkinter as tk
from tkinter import ttk, messagebox


from config import (
    APP_NAME,
    APP_VERSION,
    DEVELOPER,
    COMPANY,
    PRIORITIES
)

from task_manager import TaskManager


class TaskFlowApp:

    def __init__(self, root):

        self.root = root

        self.root.title(f"{APP_NAME} v{APP_VERSION}")
        self.root.geometry("1080x620")
        self.root.minsize(800, 550)

        self.manager = TaskManager()
        self.dark_mode = True

        self.title_var = tk.StringVar()
        self.priority_var = tk.StringVar(value="Medium")
        self.date_var = tk.StringVar()

        self.search_var = tk.StringVar()
        self.filter_var = tk.StringVar(value="All")

        self.status_var = tk.StringVar(
            value="Ready to manage your tasks."
        )

        self.style = ttk.Style(root)
        self.style.theme_use("clam")

        

        self.create_widgets()
        self.apply_theme()
        self.refresh_tasks()

    # ====================================
    # CREATE DASHBOARD
    # ====================================

    def create_widgets(self):

        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)

        container = ttk.Frame(
            self.root,
            padding=15
        )

        container.grid(sticky="nsew")
        container.columnconfigure(0, weight=1)
        container.rowconfigure(3, weight=1)

        # Header

        header = ttk.Frame(container)

        header.grid(
            row=0,
            column=0,
            sticky="ew",
            pady=(0, 10)
        )

        ttk.Label(
            header,
            text="TaskFlow Pro",
            style="Title.TLabel"
        ).pack(side="left")

        self.theme_button = ttk.Button(
            header,
            text="Light Mode",
            style="Secondary.TButton",
            command=self.toggle_theme
        )

        self.theme_button.pack(side="right")

        ttk.Label(
            header,
            text="  |  Smart Task Manager"
        ).pack(side="left")

        # Statistics Cards

        stats = ttk.Frame(container)

        stats.grid(
            row=1,
            column=0,
            sticky="ew",
            pady=(0, 10)
        )

        self.stat_labels = []

        cards = [
            ("TOTAL TASKS", "Total.TLabel"),
            ("COMPLETED", "Completed.TLabel"),
            ("PENDING", "Pending.TLabel")
        ]

        for index, (title, style_name) in enumerate(cards):

            stats.columnconfigure(index, weight=1)

            card = ttk.Frame(
                stats,
                style="Panel.TFrame",
                padding=12
            )

            card.grid(
                row=0,
                column=index,
                padx=4,
                sticky="ew"
            )

            ttk.Label(
                card,
                text=title,
                style="Muted.TLabel"
            ).pack(anchor="w")

            number = ttk.Label(
                card,
                text="0",
                style=style_name
            )

            number.pack(anchor="w")

            self.stat_labels.append(number)

                # Progress Section

        progress_frame = ttk.Frame(
            container,
            style="Panel.TFrame",
            padding=10
        )

        progress_frame.grid(
            row=2,
            column=0,
            sticky="ew",
            pady=(0, 10)
        )

        self.progress_label = ttk.Label(
            progress_frame,
            text="Overall Task Progress: 0%",
            style="Section.TLabel"
        )

        self.progress_label.pack(
            anchor="w",
            pady=(0, 5)
        )

        self.progress = ttk.Progressbar(
            progress_frame,
            maximum=100,
            mode="determinate"
        )

        self.progress.pack(fill="x", pady=5)


        # Main Content

        content = ttk.Frame(container)

        content.grid(
            row=3,
            column=0,
            sticky="nsew"
        )

        content.columnconfigure(1, weight=1)
        content.rowconfigure(0, weight=1)

        # Left Panel

        form = ttk.Frame(
            content,
            style="Panel.TFrame",
            padding=10
        )

        form.grid(
            row=0,
            column=0,
            sticky="ns",
            padx=(0, 10)
        )

        ttk.Label(
            form,
            text="Task Details",
            style="Section.TLabel"
        ).pack(anchor="w", pady=(0, 6))

        ttk.Label(
            form,
            text="Task Name",
            style="Panel.TLabel"
        ).pack(anchor="w")

        ttk.Entry(
            form,
            textvariable=self.title_var,
            width=28
        ).pack(fill="x", pady=(3, 6))

        ttk.Label(
            form,
            text="Priority",
            style="Panel.TLabel"
        ).pack(anchor="w")

        ttk.Combobox(
            form,
            textvariable=self.priority_var,
            values=PRIORITIES,
            state="readonly"
        ).pack(fill="x", pady=(3, 6))

        ttk.Label(
            form,
            text="Due Date (YYYY-MM-DD)",
            style="Panel.TLabel"
        ).pack(anchor="w")

        ttk.Entry(
            form,
            textvariable=self.date_var
        ).pack(fill="x", pady=(3, 6))

        ttk.Button(
            form,
            text="+ Add Task",
            style="Accent.TButton",
            command=self.add_task
        ).pack(fill="x", pady=2)

        ttk.Button(
            form,
            text="Update Task",
            style="Secondary.TButton",
            command=self.update_task
        ).pack(fill="x", pady=2)

        ttk.Button(
            form,
            text="Clear Form",
            style="Secondary.TButton",
            command=self.clear_form
        ).pack(fill="x", pady=2)

        # Right Panel

        panel = ttk.Frame(
            content,
            style="Panel.TFrame",
            padding=12
        )

        panel.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        ttk.Label(
            panel,
            text="My Tasks",
            style="Section.TLabel"
        ).pack(anchor="w", pady=(0, 8))

        # Search and Filter

        filters = ttk.Frame(
            panel,
            style="Panel.TFrame"
        )

        filters.pack(fill="x", pady=(0, 8))

        ttk.Label(
            filters,
            text="Search:",
            style="Panel.TLabel"
        ).pack(side="left")

        ttk.Entry(
            filters,
            textvariable=self.search_var
        ).pack(
            side="left",
            fill="x",
            expand=True,
            padx=6
        )

        ttk.Combobox(
            filters,
            textvariable=self.filter_var,
            values=["All", "Pending", "Completed"],
            state="readonly",
            width=12
        ).pack(side="right")

        # Task Table

        table_frame = ttk.Frame(
            panel,
            style="Panel.TFrame"
        )

        table_frame.pack(
            fill="both",
            expand=True
        )

        table_frame.columnconfigure(0, weight=1)
        table_frame.rowconfigure(0, weight=1)

        columns = (
            "title",
            "priority",
            "due_date",
            "status"
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse",
            height=5
        )

        headings = [
            ("title", "Task Name", 200),
            ("priority", "Priority", 85),
            ("due_date", "Due Date", 110),
            ("status", "Status", 110)
        ]

        for column, title, width in headings:

            self.table.heading(column, text=title)

            self.table.column(
                column,
                width=width,
                minwidth=70,
                anchor="w" if column == "title"
                else "center",
                stretch=(column == "title")
            )

        vertical_scroll = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview
        )

        horizontal_scroll = ttk.Scrollbar(
            table_frame,
            orient="horizontal",
            command=self.table.xview
        )

        self.table.configure(
            yscrollcommand=vertical_scroll.set,
            xscrollcommand=horizontal_scroll.set
        )

        self.table.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        vertical_scroll.grid(
            row=0,
            column=1,
            sticky="ns"
        )

        horizontal_scroll.grid(
            row=1,
            column=0,
            sticky="ew"
        )

        self.table.bind(
            "<<TreeviewSelect>>",
            self.select_task
        )

        # Action Buttons

        actions = ttk.Frame(
            panel,
            style="Panel.TFrame"
        )

        actions.pack(fill="x", pady=(10, 0))

        ttk.Button(
            actions,
            text="Complete / Reopen",
            style="Success.TButton",
            command=self.toggle_task
        ).pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 4)
        )

        ttk.Button(
            actions,
            text="Delete Task",
            style="Danger.TButton",
            command=self.delete_task
        ).pack(
            side="left",
            fill="x",
            expand=True,
            padx=(4, 0)
        )

        # Footer

        footer = ttk.Frame(container)

        footer.grid(
            row=4,
            column=0,
            sticky="ew",
            pady=(8, 0)
        )

        ttk.Label(
            footer,
            textvariable=self.status_var
        ).pack(side="left")

        ttk.Label(
            footer,
            text=f"Developed by: {DEVELOPER}"
        ).pack(side="right")

        self.search_var.trace_add(
            "write", self.refresh_tasks
        )

        self.filter_var.trace_add(
            "write", self.refresh_tasks
        )

    # ====================================
    # TASK OPERATIONS
    # ====================================

    def add_task(self):

        try:

            self.manager.add_task(
                self.title_var.get(),
                self.priority_var.get(),
                self.date_var.get().strip()
            )

            self.clear_form()
            self.refresh_tasks()

            self.status_var.set(
                "Task added successfully."
            )

        except (ValueError, OSError) as error:

            messagebox.showerror(
                "Error", str(error)
            )

    def update_task(self):

        task_id = self.get_selected_id()

        if not task_id:
            return

        try:

            self.manager.update_task(
                task_id,
                self.title_var.get(),
                self.priority_var.get(),
                self.date_var.get().strip()
            )

            self.refresh_tasks()
            self.clear_form()

            self.status_var.set(
                "Task updated successfully."
            )

        except (ValueError, OSError) as error:

            messagebox.showerror(
                "Error", str(error)
            )

    def toggle_task(self):

        task_id = self.get_selected_id()

        if not task_id:
            return

        try:

            self.manager.toggle_status(task_id)

            self.refresh_tasks()
            self.clear_form()

            self.status_var.set(
                "Task status updated successfully."
            )

        except (ValueError, OSError) as error:

            messagebox.showerror(
                "Error", str(error)
            )

    def delete_task(self):

        task_id = self.get_selected_id()

        if not task_id:
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this task?"
        )

        if not confirm:
            return

        try:

            self.manager.delete_task(task_id)

            self.refresh_tasks()
            self.clear_form()

            self.status_var.set(
                "Task deleted successfully."
            )

        except (ValueError, OSError) as error:

            messagebox.showerror(
                "Error", str(error)
            )

    def get_selected_id(self):

        selected = self.table.selection()

        if not selected:

            messagebox.showwarning(
                "Warning",
                "Please select a task first."
            )

            return None

        return selected[0]

    def select_task(self, event=None):

        selected = self.table.selection()

        if not selected:
            return

        task = self.manager.get_task(selected[0])

        self.title_var.set(task["title"])
        self.priority_var.set(task["priority"])
        self.date_var.set(task["due_date"])

    def clear_form(self):

        self.title_var.set("")
        self.priority_var.set("Medium")
        self.date_var.set("")

        for item in self.table.selection():
            self.table.selection_remove(item)

    # ====================================
    # REFRESH DASHBOARD
    # ====================================

    def refresh_tasks(self, *args):

        for item in self.table.get_children():
            self.table.delete(item)

        search = self.search_var.get().lower()
        status = self.filter_var.get()

        for task in self.manager.get_tasks():

            if search not in task["title"].lower():
                continue

            if (
                status != "All"
                and task["status"] != status
            ):
                continue

            self.table.insert(
                "",
                "end",
                iid=task["id"],
                values=(
                    task["title"],
                    task["priority"],
                    task["due_date"] or "-",
                    task["status"]
                ),
                tags=(task["status"],)
            )

        total, completed, pending, progress = (
            self.manager.get_statistics()
        )

        for label, value in zip(
            self.stat_labels,
            [total, completed, pending]
        ):

            label.configure(text=str(value))

        self.progress["value"] = progress
        

        self.progress_label.configure(
            text=(
                f"Overall Task Progress: "
                f"{progress:.1f}%"
            )
        )

    # ====================================
    # DARK AND LIGHT THEMES
    # ====================================

    def toggle_theme(self):

        self.dark_mode = not self.dark_mode

        self.apply_theme()

    def apply_theme(self):

        if self.dark_mode:

            bg = "#0b1120"
            panel = "#151e30"
            field = "#1e293b"
            fg = "#f8fafc"
            muted = "#94a3b8"
            border = "#334155"
            accent = "#818cf8"
            success = "#34d399"
            warning = "#fbbf24"

        else:

            bg = "#eef2ff"
            panel = "#ffffff"
            field = "#f8fafc"
            fg = "#0f172a"
            muted = "#64748b"
            border = "#cbd5e1"
            accent = "#4f46e5"
            success = "#15803d"
            warning = "#b45309"

        self.root.configure(bg=bg)

        self.theme_button.configure(
            text="Light Mode"
            if self.dark_mode
            else "Dark Mode"
        )

        s = self.style

        s.configure(
            "TFrame",
            background=bg
        )

        s.configure(
            "Panel.TFrame",
            background=panel
        )

        s.configure(
            "TLabel",
            background=bg,
            foreground=fg,
            font=("Segoe UI", 10)
        )

        s.configure(
            "Title.TLabel",
            background=bg,
            foreground=accent,
            font=("Segoe UI", 24, "bold")
        )

        s.configure(
            "Panel.TLabel",
            background=panel,
            foreground=fg
        )

        s.configure(
            "Muted.TLabel",
            background=panel,
            foreground=muted,
            font=("Segoe UI", 10, "bold")
        )

        s.configure(
            "Section.TLabel",
            background=panel,
            foreground=fg,
            font=("Segoe UI", 15, "bold")
        )

        for style_name, color in [
            ("Total.TLabel", accent),
            ("Completed.TLabel", success),
            ("Pending.TLabel", warning)
        ]:

            s.configure(
                style_name,
                background=panel,
                foreground=color,
                font=("Segoe UI", 25, "bold")
            )

        # Button Styles

        button_styles = [
            ("Accent.TButton", "#4f46e5", "#4338ca"),
            ("Secondary.TButton", "#475569", "#334155"),
            ("Success.TButton", "#15803d", "#166534"),
            ("Danger.TButton", "#dc2626", "#b91c1c")
        ]

        for name, color, active in button_styles:

            s.configure(
                name,
                background=color,
                foreground="#ffffff",
                padding=7,
                font=("Segoe UI", 10, "bold"),
                borderwidth=0
            )

            s.map(
                name,
                background=[("active", active)]
            )

        # Input Fields

        s.configure(
            "TEntry",
            fieldbackground=field,
            foreground=fg,
            insertcolor=fg,
            bordercolor=border,
            padding=6
        )

        s.configure(
            "TCombobox",
            fieldbackground=field,
            foreground=fg,
            background=field,
            padding=5
        )

        s.map(
            "TCombobox",
            fieldbackground=[("readonly", field)],
            foreground=[("readonly", fg)]
        )

        # Table Theme

        s.configure(
            "Treeview",
            background=field,
            fieldbackground=field,
            foreground=fg,
            rowheight=32,
            borderwidth=0,
            font=("Segoe UI", 10)
        )

        s.configure(
            "Treeview.Heading",
            background="#4338ca",
            foreground="#ffffff",
            font=("Segoe UI", 10, "bold"),
            padding=8
        )

        s.map(
            "Treeview",
            background=[("selected", "#4f46e5")],
            foreground=[("selected", "#ffffff")]
        )

        self.table.tag_configure(
            "Completed",
            foreground=success
        )

        self.table.tag_configure(
            "Pending",
            foreground=warning
        )

        s.configure(
            "Horizontal.TProgressbar",
            background="#22c55e",
            troughcolor=border,
            bordercolor=border,
            thickness=10
        )

        

    

       