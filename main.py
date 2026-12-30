import tkinter as tk
import sys

from pathlib import Path
from tkinter import messagebox
from gui import TaskFlowApp


def main():

    root = tk.Tk()

    base_path = Path(
        getattr(
            sys,
            "_MEIPASS",
            Path(__file__).resolve().parent
        )
    )

    icon_path = (
        base_path / "assets" / "icons" / "taskflow.ico"
    )

    if icon_path.exists():

        root.iconbitmap(str(icon_path))

    try:

        app = TaskFlowApp(root)

    except (ValueError, OSError) as error:

        root.withdraw()

        messagebox.showerror(
            "Application Error",
            str(error)
        )

        root.destroy()
        return

    root.mainloop()


if __name__ == "__main__":

    main()