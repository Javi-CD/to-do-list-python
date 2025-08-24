import tkinter as tk
from tkinter import messagebox

from ..controllers.task_controller import TaskController


class MainWindow(tk.Tk):
    """Main application window for the To-Do List app."""

    def __init__(self, use_mysql=False):
        super().__init__()
        self.title("To-Do List")
        self.geometry("650x600")
        self.configure(bg="#f5f6fa")
        self.resizable(False, False)
        self.controller = TaskController(use_mysql=use_mysql)
        self.create_widgets()
        self.refresh_tasks()

    def create_widgets(self) -> None:
        """Creates the main widgets for the application."""
        self._create_title_label()
        main_frame = self._create_main_frame()
        list_frame = self._create_list_frame(main_frame)
        self._create_task_listbox(list_frame)
        form_frame = self._create_form_frame(main_frame)
        self._create_form_fields(form_frame)
        btn_frame = self._create_btn_frame(form_frame)
        self._create_buttons(btn_frame)

    def _create_title_label(self) -> None:
        """Creates the title label for the application."""
        title_label = tk.Label(
            self,
            text="To-Do List",
            font=("Segoe UI", 22, "bold"),
            bg="#f5f6fa",
            fg="#2d3436",
        )
        title_label.pack(pady=(20, 10))

    def _create_main_frame(self) -> tk.Frame:
        """Creates the main frame for the application."""
        main_frame = tk.Frame(self, bg="#f5f6fa")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=10)
        return main_frame

    def _create_list_frame(self, main_frame: tk.Frame) -> tk.LabelFrame:
        """Creates the list frame for the application.

        Args:
            main_frame (tk.Frame): The main frame of the application.

        Returns:
            tk.LabelFrame: The list frame containing the task list.
        """
        list_frame = tk.LabelFrame(
            main_frame,
            text="Tasks",
            font=("Segoe UI", 12, "bold"),
            bg="#dfe6e9",
            fg="#636e72",
            bd=2,
            relief=tk.GROOVE,
        )
        list_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 15), pady=5)
        return list_frame

    def _create_task_listbox(self, list_frame: tk.LabelFrame) -> None:
        """Creates the task listbox for the application.

        Args:
            list_frame (tk.LabelFrame): The list frame containing the task list.
        """
        self.task_listbox = tk.Listbox(
            list_frame,
            width=35,
            height=18,
            font=("Segoe UI", 11),
            bg="#ffffff",
            fg="#2d3436",
            selectbackground="#00b894",
            selectforeground="#ffffff",
            bd=0,
            highlightthickness=0,
        )
        self.task_listbox.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

    def _create_form_frame(self, main_frame: tk.Frame) -> tk.LabelFrame:
        """Creates the form frame for the application.

        Args:
            main_frame (tk.Frame): The main frame of the application.

        Returns:
            tk.LabelFrame: The form frame for adding/editing tasks.
        """
        form_frame = tk.LabelFrame(
            main_frame,
            text="Add / Edit Task",
            font=("Segoe UI", 12, "bold"),
            bg="#dfe6e9",
            fg="#636e72",
            bd=2,
            relief=tk.GROOVE,
        )
        form_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(15, 0), pady=5)
        return form_frame

    def _create_form_fields(self, form_frame: tk.LabelFrame) -> None:
        """Creates the form fields for adding/editing tasks.

        Args:
            form_frame (tk.LabelFrame): The form frame for adding/editing tasks.
        """
        self._create_title_field(form_frame)
        self._create_desc_field(form_frame)

    def _create_title_field(self, form_frame: tk.LabelFrame) -> None:
        """Creates the title field for adding/editing tasks.

        Args:
            form_frame (tk.LabelFrame): The form frame for adding/editing tasks.
        """
        lbl_title = tk.Label(
            form_frame, text="Title:", font=("Segoe UI", 11), bg="#dfe6e9", fg="#2d3436"
        )
        lbl_title.pack(anchor="w", padx=10, pady=(15, 2))
        self.title_entry = tk.Entry(
            form_frame,
            width=30,
            font=("Segoe UI", 11),
            bg="#f8fafc",
            fg="#888888",
            bd=0,
            highlightthickness=2,
            highlightbackground="#b2bec3",
            highlightcolor="#00b894",
            relief=tk.FLAT,
            insertbackground="#00b894",
        )
        self.title_entry.pack(padx=10, pady=6, ipady=6)
        self.title_entry.insert(0, "Enter task title...")
        self.title_entry.bind(
            "<FocusIn>",
            lambda e: self._clear_placeholder(self.title_entry, "Enter task title..."),
        )
        self.title_entry.bind(
            "<FocusOut>",
            lambda e: self._add_placeholder(self.title_entry, "Enter task title..."),
        )

    def _create_desc_field(self, form_frame: tk.LabelFrame) -> None:
        """Creates the description field for adding/editing tasks.

        Args:
            form_frame (tk.LabelFrame): The form frame for adding/editing tasks.
        """
        lbl_desc = tk.Label(
            form_frame,
            text="Description:",
            font=("Segoe UI", 11),
            bg="#dfe6e9",
            fg="#2d3436",
        )
        lbl_desc.pack(anchor="w", padx=10, pady=(10, 2))
        self.desc_entry = tk.Entry(
            form_frame,
            width=30,
            font=("Segoe UI", 11),
            bg="#f8fafc",
            fg="#888888",
            bd=0,
            highlightthickness=2,
            highlightbackground="#b2bec3",
            highlightcolor="#00b894",
            relief=tk.FLAT,
            insertbackground="#00b894",
        )
        self.desc_entry.pack(padx=10, pady=6, ipady=6)
        self.desc_entry.insert(0, "Enter description (optional)...")
        self.desc_entry.bind(
            "<FocusIn>",
            lambda e: self._clear_placeholder(
                self.desc_entry, "Enter description (optional)..."
            ),
        )
        self.desc_entry.bind(
            "<FocusOut>",
            lambda e: self._add_placeholder(
                self.desc_entry, "Enter description (optional)..."
            ),
        )

    def _clear_placeholder(self, entry: tk.Entry, placeholder: str) -> None:
        """Clears the placeholder text from the entry field.

        Args:
            entry (tk.Entry): The entry field to clear the placeholder from.
            placeholder (str): The placeholder text to clear.
        """
        if entry.get() == placeholder:
            entry.delete(0, tk.END)
            entry.config(fg="#222f3e")

    def _add_placeholder(self, entry: tk.Entry, placeholder: str) -> None:
        """Adds a placeholder text to the entry field if it's empty.

        Args:
            entry (tk.Entry): The entry field to add the placeholder to.
            placeholder (str): The placeholder text to add.
        """
        if not entry.get():
            entry.insert(0, placeholder)
            entry.config(fg="#888888")

    def _create_btn_frame(self, form_frame: tk.LabelFrame) -> tk.Frame:
        """Creates the button frame for the task form.

        Args:
            form_frame (tk.LabelFrame): The form frame for adding/editing tasks.

        Returns:
            tk.Frame: The button frame for the task form.
        """
        btn_frame = tk.Frame(form_frame, bg="#dfe6e9")
        btn_frame.pack(pady=20, fill=tk.X, expand=True)
        btn_frame.grid_columnconfigure(0, weight=1)
        return btn_frame

    def _create_buttons(self, btn_frame: tk.Frame) -> None:
        """Creates the button widgets for the task form.

        Args:
            btn_frame (tk.Frame): The button frame for the task form.
        """
        self._create_button_widgets(btn_frame)
        self._place_buttons()
        self._setup_responsive_layout(btn_frame)
        self._setup_button_hover_effects()

    def _create_button_widgets(self, btn_frame: tk.Frame) -> None:
        """Creates the button widgets for the task form.

        Args:
            btn_frame (tk.Frame): The button frame for the task form.
        """
        self.add_btn = tk.Button(
            btn_frame,
            text="Add Task",
            command=self.add_task,
            font=("Segoe UI", 11, "bold"),
            fg="#ffffff",
            activeforeground="#ffffff",
            width=14,
            bd=0,
            cursor="hand2",
            relief=tk.FLAT,
            bg="#00b894",
            activebackground="#00cec9",
        )
        self.del_btn = tk.Button(
            btn_frame,
            text="Delete Task",
            command=self.delete_task,
            font=("Segoe UI", 11, "bold"),
            fg="#ffffff",
            activeforeground="#ffffff",
            width=14,
            bd=0,
            cursor="hand2",
            relief=tk.FLAT,
            bg="#d63031",
            activebackground="#e17055",
        )
        self.mark_btn = tk.Button(
            btn_frame,
            text="Mark Completed",
            command=self.mark_completed,
            font=("Segoe UI", 11, "bold"),
            fg="#ffffff",
            activeforeground="#ffffff",
            width=14,
            bd=0,
            cursor="hand2",
            relief=tk.FLAT,
            bg="#0984e3",
            activebackground="#74b9ff",
        )
        self.unmark_btn = tk.Button(
            btn_frame,
            text="Unmark Completed",
            command=self.unmark_completed,
            font=("Segoe UI", 11, "bold"),
            fg="#ffffff",
            activeforeground="#ffffff",
            width=14,
            bd=0,
            cursor="hand2",
            relief=tk.FLAT,
            bg="#636e72",
            activebackground="#b2bec3",
        )
        self.edit_btn = tk.Button(
            btn_frame,
            text="Edit Task",
            command=self.edit_task,
            font=("Segoe UI", 11, "bold"),
            fg="#ffffff",
            activeforeground="#ffffff",
            width=14,
            bd=0,
            cursor="hand2",
            relief=tk.FLAT,
            bg="#fdcb6e",
            activebackground="#ffeaa7",
        )

    def _place_buttons(self) -> None:
        """Places the button widgets in the button frame."""
        self.add_btn.grid(row=0, column=0, padx=10, pady=8, sticky="ew")
        self.del_btn.grid(row=0, column=1, padx=10, pady=8, sticky="ew")
        self.mark_btn.grid(row=0, column=2, padx=10, pady=8, sticky="ew")
        self.unmark_btn.grid(row=0, column=3, padx=10, pady=8, sticky="ew")
        self.edit_btn.grid(row=0, column=4, padx=10, pady=8, sticky="ew")

    def _setup_responsive_layout(self, btn_frame: tk.Frame) -> None:
        """Sets up the responsive layout for the button frame.

        Args:
            btn_frame (tk.Frame): The button frame for the task form.
        """

        def update_button_layout(event=None):
            """Updates the layout of the buttons based on the available width.

            Args:
                event (tk.Event, optional): The event that triggered the update. Defaults to None.
            """
            width = btn_frame.winfo_width()

            if width < 400:
                self.add_btn.grid_configure(row=0, column=0, sticky="ew")
                self.del_btn.grid_configure(row=1, column=0, sticky="ew")
                self.mark_btn.grid_configure(row=2, column=0, sticky="ew")
                self.unmark_btn.grid_configure(row=3, column=0, sticky="ew")
                self.edit_btn.grid_configure(row=4, column=0, sticky="ew")
            else:
                self.add_btn.grid_configure(row=0, column=0, sticky="ew")
                self.del_btn.grid_configure(row=0, column=1, sticky="ew")
                self.mark_btn.grid_configure(row=0, column=2, sticky="ew")
                self.unmark_btn.grid_configure(row=0, column=3, sticky="ew")
                self.edit_btn.grid_configure(row=0, column=4, sticky="ew")

        btn_frame.bind("<Configure>", update_button_layout)

    def _setup_button_hover_effects(self) -> None:
        """Sets up the hover effects for the button widgets."""

        def make_on_enter(btn, hover):
            def on_enter(event):
                btn.config(bg=hover)

            return on_enter

        def make_on_leave(btn, color):
            def on_leave(event):
                btn.config(bg=color)

            return on_leave

        for btn, color, hover in [
            (self.add_btn, "#00b894", "#00cec9"),
            (self.del_btn, "#d63031", "#e17055"),
            (self.mark_btn, "#0984e3", "#74b9ff"),
            (self.unmark_btn, "#636e72", "#b2bec3"),
            (self.edit_btn, "#fdcb6e", "#ffeaa7"),
        ]:
            btn.bind("<Enter>", make_on_enter(btn, hover))
            btn.bind("<Leave>", make_on_leave(btn, color))

    def unmark_completed(self) -> None:
        """Unmarks the selected task as completed."""
        selection = self.task_listbox.curselection()

        if not selection:
            messagebox.showwarning("Selection Error", "No task selected.")
            return

        idx = selection[0]
        task = self.tasks[idx]

        if not task.completed:
            messagebox.showinfo(
                "Not Completed", "This task is not marked as completed."
            )
            return

        self.controller.update_task(task.id, task.title, task.description, False)
        self.refresh_tasks()
        messagebox.showinfo("Task Unmarked", "The task has been unmarked as completed.")

    def edit_task(self) -> None:
        """Edits the selected task."""
        selection = self.task_listbox.curselection()

        if not selection:
            messagebox.showwarning("Selection Error", "No task selected.")
            return

        idx = selection[0]
        task = self.tasks[idx]
        title = self.title_entry.get().strip()
        desc = self.desc_entry.get().strip()

        # Avoid editing with placeholder text
        if title == "Enter task title..." or not title:
            messagebox.showwarning("Input Error", "Task title cannot be empty.")
            return

        if desc == "Enter description (optional)...":
            desc = ""

        self.controller.update_task(task.id, title, desc, task.completed)
        self.refresh_tasks()
        messagebox.showinfo("Task Edited", "The task has been updated successfully.")

    def refresh_tasks(self) -> None:
        """Refreshes the task list display."""
        self.task_listbox.delete(0, tk.END)
        self.tasks = self.controller.get_tasks()

        for idx, task in enumerate(self.tasks):
            desc = f" - {task.description}" if task.description else ""
            display_text = f"{task.title}{desc}"
            self.task_listbox.insert(tk.END, display_text)

            if task.completed:
                self.task_listbox.itemconfig(idx, {"bg": "#b2f7b2", "fg": "#388e3c"})
            else:
                self.task_listbox.itemconfig(idx, {"bg": "#ffffff", "fg": "#2d3436"})

    def add_task(self) -> None:
        """Adds a new task to the task list."""
        title = self.title_entry.get().strip()
        desc = self.desc_entry.get().strip()

        if not title:
            messagebox.showwarning("Input Error", "Task title cannot be empty.")
            return

        self.controller.add_task(title, desc)
        self.refresh_tasks()
        self.title_entry.delete(0, tk.END)
        self.desc_entry.delete(0, tk.END)
        messagebox.showinfo("Task Created", "The task has been created successfully.")

    def delete_task(self) -> None:
        """Deletes the selected task from the task list."""
        selection = self.task_listbox.curselection()

        if not selection:
            messagebox.showwarning("Selection Error", "No task selected.")
            return

        idx = selection[0]
        task = self.tasks[idx]
        self.controller.delete_task(task.id)
        self.refresh_tasks()
        messagebox.showinfo("Task Deleted", "The task has been deleted successfully.")

    def mark_completed(self) -> None:
        """Marks the selected task as completed."""
        selection = self.task_listbox.curselection()

        if not selection:
            messagebox.showwarning("Selection Error", "No task selected.")
            return

        idx = selection[0]
        task = self.tasks[idx]

        if task.completed:
            messagebox.showinfo(
                "Already Completed", "This task is already marked as completed."
            )
            return

        self.controller.update_task(task.id, task.title, task.description, True)
        self.refresh_tasks()
        messagebox.showinfo("Task Completed", "The task has been marked as completed.")

    def on_close(self) -> None:
        """Handles the window close event."""
        self.controller.close()
        self.destroy()
