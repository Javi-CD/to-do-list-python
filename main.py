import sys

from src.ui.main_window import MainWindow


def main():
    """Launches the To-Do List application UI."""
    use_mysql = "--mysql" in sys.argv
    app = MainWindow(use_mysql=use_mysql)
    app.protocol("WM_DELETE_WINDOW", app.on_close)
    app.mainloop()


if __name__ == "__main__":
    main()
