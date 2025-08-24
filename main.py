"""
main.py

Entry point for the To-Do List application.

Runs the Tkinter UI.
"""

from src.ui.main_window import MainWindow


def main():
    """Launches the To-Do List application UI."""
    app = MainWindow()
    app.protocol("WM_DELETE_WINDOW", app.on_close)
    app.mainloop()


if __name__ == "__main__":
    main()
