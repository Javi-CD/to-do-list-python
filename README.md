<div align="center">

# To-Do List Application

<i>A modular, well-structured Python To-Do List app using Tkinter for the UI and SQLite/MySQL for persistent storage.</i>

</div>

---

## Structure

- _`database/`_: Database management (SQLite/MySQL)
- _`models/`_: Data models (Task)
- _`controllers/`_: Business logic (CRUD operations)
- _`ui/`_: User interface (Tkinter)
- _`main.py`_: Entry point

---

## Usage

Run `main.py` to start the application:

```pwsh
# Using SQLite
python main.py

# Using MySQL
python main.py --mysql
```

---

## Features

- [x] Add tasks
- [x] Edit tasks
- [x] Delete tasks
- [x] Mark as completed task
- [x] Unmark as completed task

---

## Requirements

- Python 3.8+
- Tkinter (usually included)
- mysql-connector >= 2.2.9

---

## Conventions

- Google style docstrings
- Pythonic code and naming
- Modular structure

---

## License

**MIT** License
