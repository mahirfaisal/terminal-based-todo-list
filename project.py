import argparse
import datetime
import json
import os
import re
import shlex

import rich
from tabulate import tabulate

main_folder = "TO-DO List"
json_file = "todo.json"
full_location = "TO-DO List/todo.json"


def main():
    create_dirs()
    a = ask()
    match a:
        case "1":
            add_task(full_location)
            sort(full_location)
        case "2":
            view_tasks(full_location)
            sort(full_location)
        case "3":
            view_tasks(full_location)
            user_input = input("enter the number: ")
            set_tags = input("set tags: ")
            add_tags(full_location, no=user_input, tgs=set_tags)
            sort(full_location)
            view_tasks(full_location)
        case "4":
            view_tasks(full_location)
            number = input("enter the number: ")
            priority = input("set priority: ")
            add_priority(full_location, no=number, prior=priority)
            sort(full_location)
            view_tasks(full_location)
        case "5":
            view_tasks(full_location)
            user_input = input("enter the number: ")
            mark_task_done(full_location, no=user_input)
            sort(full_location)
            view_tasks(full_location)
        case "6":
            view_tasks(full_location)
            user_input = input("enter the number: ")
            mark_task_undone(full_location, no=user_input)
            sort(full_location)
            view_tasks(full_location)

        case "7":
            view_tasks(full_location)
            add_deadline(full_location)
            sort(full_location)
            view_tasks(full_location)
        case "8":
            view_tasks(full_location)
            user_input = input("enter the number: ")
            delete_task(full_location, no=user_input)
            sort(full_location)
            view_tasks(full_location)
        case _:
            print("not valid input")


def create_dirs():
    os.makedirs(main_folder, exist_ok=True)
    with open(full_location, "a") as _:
        pass
    if os.path.getsize(full_location) == 0:
        data = {"tasks": []}
        with open(full_location, "w") as file:
            json.dump(data, file, indent=4)


def ask():
    table = [
        [
            "(1.) add task",
            "(2.) view tasks",
            "(3.) add tags",
        ],
        [
            "(4.) add priority",
            "(5.) mark task done",
            "(6.) mark task undone",
        ],
        [
            "(7.) add deadline",
            "(8.) delete task",
            "++++++++++++++++++",
        ],
    ]
    print(tabulate(table))
    return input("what do you want to do?: ")


def date_compare(tsk):
    split_pattern = r"[-/.]"
    d, m, y = re.split(split_pattern, tsk["deadline"])
    cd = datetime.date(int(y), int(m), int(d))
    return (cd - datetime.date.today()).total_seconds()


def sort(a):
    with open(a) as file:
        data = json.load(file)
        tasks = data["tasks"]
        completion_map = {"Not completed": 1, "completed": 2}
        priority_map = {"high": 1, "medium": 2, "low": 3, None: 4}
        sorted_tasks = sorted(
            tasks,
            key=lambda tsk: (
                completion_map[tsk["completion-status"]],
                priority_map[tsk["priority"]],
                float("inf") if tsk["deadline"] == None else date_compare(tsk=tsk),
            ),
        )
        i = 1
        for task in sorted_tasks:
            task["no"] = i
            i += 1
        data["tasks"] = sorted_tasks
    with open(a, "w") as file:
        json.dump(data, file, indent=4)


def add_task(a):
    while True:
        print("format : task -p priority -t tag -d deadline")
        task = input("task: ")
        tokenized_task = shlex.split(task)
        if task == "quit" or task == "q":
            break
        else:
            parser = argparse.ArgumentParser()
            parser.add_argument("task", nargs="+")
            parser.add_argument("-p", "--priority")
            parser.add_argument("-t", "--tags")
            parser.add_argument("-d", "--deadline")
            parser.add_argument("-c", "--completion-status")
            args = parser.parse_args(tokenized_task)
            prior = [
                "high",
                "low",
                "medium",
                None,
                "High",
                "Low",
                "Medium",
            ]
            if args.completion_status == None:
                args.completion_status = "Not completed"
            if args.priority not in prior:
                print(f"priority has to be one of those{prior}")
            else:
                with open(a) as file:
                    data = json.load(file)
                    data["tasks"].append(
                        {
                            "no": "",
                            "task": " ".join(args.task),
                            "priority": args.priority,
                            "tags": args.tags,
                            "deadline": args.deadline,
                            "completion-status": args.completion_status,
                        }
                    )
                with open(a, "w") as file:
                    json.dump(data, file, indent=4)


def view_tasks(a):
    with open(a) as file:
        data = json.load(file)
        tasks = data["tasks"]
        for task in tasks:
            prrty = task["priority"]
            if task["completion-status"] != "completed":
                if prrty == "high":
                    rich.print(
                        f"[red on black]{task['no']:02d}. {task['task']}   t:{task['tags']}   d:{task['deadline']}[/red on black]"
                    )
                elif prrty == "medium":
                    rich.print(
                        f"[yellow on black]{task['no']:02d}. {task['task']}   t:{task['tags']}   d:{task['deadline']}[/yellow on black]"
                    )
                elif prrty == "low" or prrty == None:
                    rich.print(
                        f"[white on black]{task['no']:02d}. {task['task']}  t:{task['tags']}   d:{task['deadline']}[/white on black]"
                    )
            else:
                rich.print(
                    f"[green on black]{task['no']:02d}. {task['task']}   t:{task['tags']}   d:{task['deadline']}[/green on black]"
                )


def add_tags(a, no, tgs):
    with open(a) as file:
        data = json.load(file)
    tasks = data["tasks"]
    for task in tasks:
        if int(no) == task["no"]:
            task["tags"] = tgs
    with open(a, "w") as file:
        json.dump(data, file, indent=4)


def add_priority(a, no, prior):
    with open(a) as file:
        data = json.load(file)
    tasks = data["tasks"]
    for task in tasks:
        if int(no) == task["no"]:
            task["priority"] = prior
    with open(a, "w") as file:
        json.dump(data, file, indent=4)


def mark_task_done(a, no):
    with open(a) as file:
        data = json.load(file)
    tasks = data["tasks"]
    for task in tasks:
        if int(no) == task["no"]:
            task["completion-status"] = "completed"
    with open(a, "w") as file:
        json.dump(data, file, indent=4)


def mark_task_undone(a, no):

    with open(a) as file:
        data = json.load(file)
    tasks = data["tasks"]
    for task in tasks:
        if int(no) == task["no"]:
            task["completion-status"] = "Not completed"
    with open(a, "w") as file:
        json.dump(data, file, indent=4)


def add_deadline(a):
    user_input = input("enter the number of the task: ")
    while True:
        deadline = input("enter deadline(dd-mm-yyyy): ")
        date_pattern = r"\b(0[1-9]|[12][0-9]|3[01])[-/.](0[1-9]|1[0-2])[-/.](\d{4})\b"
        split_pattern = r"[-/.]"
        try:
            d, m, y = re.split(split_pattern, deadline)
            cd = datetime.date(int(y), int(m), int(d))
            if re.search(date_pattern, deadline):
                if cd >= datetime.date.today():
                    with open("TO-DO List/todo.json") as file:
                        data = json.load(file)
                    tasks = data["tasks"]
                    for task in tasks:
                        if int(user_input) == task["no"]:
                            task["deadline"] = deadline
                    with open("TO-DO List/todo.json", "w") as file:
                        json.dump(data, file, indent=4)
                    sort(a)
                    break
                else:
                    print("the date should not be past today")
                    continue
            else:
                print("input a date of the valid format(dd-mm-yyyy)")
                continue
        except ValueError:
            continue


def delete_task(a, no):
    with open(a) as file:
        data = json.load(file)
    tasks = data["tasks"]
    for task in tasks:
        if int(no) == task["no"]:
            tasks.pop(task["no"] - 1)
    with open(a, "w") as file:
        json.dump(data, file, indent=4)


if __name__ == "__main__":
    main()
