# TERMINAL-BASED TODO LIST

#### Video Demo: <https://www.youtube.com/watch?v=-M7UadpKOiw>

## Description

Terminal-Based Todo List is a command-line program written in Python that lets you create, sort and manage your tasks straight from the terminal. The main goal of this project is to give you a yet flexible way to handle tasks without needing a graphical interface or an outside task service.

Unlike a to‑do list that only lets you add or delete tasks, this program gives you many ways to sort them. You can set priorities, attach tags, put deadlines and track progress by marking tasks done or not done. The list will automatically arrange tasks by priority and deadline, so you can see at a glance which ones need your attention first.

All task data lives in a JSON file, so your information stays safe even after you quit the program. The app also offers a command‑line interface where you can perform different actions using a numbered menu.

## Features

The program offers eight actions to manage your tasks.

### 1. Add Task

You can add a task by typing its description. The program also lets you optionally set a priority, add tags and give a deadline right when you create the task.

You do not have to limit the description to one word; you may write a sentence or phrase.

### 2. View Tasks

Shows every task in a table right in the terminal. Each row shows the task description, priority, tags, deadline and whether it is finished.

Tasks are sorted automatically by priority and deadline. Tasks with priority come first and within the same priority the ones with nearer deadlines are listed earlier.

### 3. Add Tags

Lets you label your tasks with tags. You can add tags to a task that has none or replace its tags with new ones.

A task may carry tags, which helps you group and spot related work.

### 4. Add Priority

Enables you to give a task a priority or change an existing one. The program uses three levels:

- High

- Medium

- Low

You can also leave a task without a priority. Whenever you change a priority, the list is reordered to match the level.

### 5. Mark Task Done

Lets you mark a task as finished. The status is saved in the data file, so you can see which tasks are done.

### 6. Mark Task Undone

Lets you turn a task back into unfinished. This is handy if you need to revisit a task.

### 7. Add Deadline

Lets you set a deadline for a task. Change an existing one. Deadlines help you keep track of what must be done by when and plan your work.

The program checks that the date you enter matches the required format.

### 8. Delete Task

Lets you delete a task forever from your list. After removal, the rest of the tasks are reordered so that the numbering stays consistent.

## Data Storage

The program keeps data in JSON format, which's a simple text way to store structured information. Every task is written to a file called `todo.json` in the app’s data folder.

JSON lets you save details like descriptions, priorities, tags, deadlines and whether a task is finished.

Each time you add, change, finish or delete a task, the program writes the information to the JSON file. This way your work is never lost when you close the app.

If the data folder or the JSON file is missing, the program will create them by itself.

## Implementation

The whole project is written in Python. It uses built‑in modules and a few external libraries to manage different parts of the app.

### Python Modules

- argparse: Helps read arguments and arrange task data when you add a new task.

- datetime: Handles dates and checks that deadlines are valid.

- json: Reads and writes the task data in JSON format.

- os: Manages folders and files.

- **re:** This library is used to validate input formats with expressions.

- **Shlex:** This library is used to split user input into arguments while preserving task descriptions that contain words.

### External Libraries

- **Rich:** This library is used to improve the interface with formatted and colored output.

- **Tabulate:** This library is used to display task information in a table.

## Error Handling and Input Validation

The application includes input validation to prevent information from being stored. For example, priority values are limited to the supported priority levels and deadlines must follow the expected date format.

The application also handles situations such as missing data files and invalid menu selections. These checks help make the application more reliable and prevent input from interfering with normal operation.

## How to Run the Project

Make sure Python 3 is installed on your system.

1. Clone the repository:

```bash

git clone <YOUR_REPOSITORY_URL>

```

1. Navigate to the project directory:

```bash

cd <PROJECT_DIRECTORY>

```

3.. Activate a virtual environment (optional but recommended):

```bash

python -m venv.venv

```

On Linux and macOS:

```bash

source.venv/bin/activate

```

1. Install the required dependencies:

```bash

pip install -r requirements.txt

```

1. Run the application:

```bash

python project.py

```

## Testing

The project includes a test file named `test_project.py`, which contains tests written using `pytest`. These tests are intended to verify the behavior of the applications functions and help ensure that different operations work as expected.

To run the tests, install `pytest` if it is not already installed and execute:

```bash

pytest test_project.py

```

## Conclusion

This project was developed as my project for CS50s Introduction to Programming with Python (CS50P). Through building this application, I gained experience working with Python modules, file handling, JSON data storage, command-line argument parsing, input validation and automated testing.

Importantly, this project gave me an opportunity to combine several concepts learned throughout the course into a single application. It also helped me understand how to structure a larger Python program and manage different functionalities while keeping the application organized.
