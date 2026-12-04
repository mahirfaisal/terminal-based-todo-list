import pytest
import json
import io
from project import date_compare, mark_task_done
from project import ask
from project import add_priority


def test_date_compare():
    tsk = {"deadline": "01-11-2026"}
    assert date_compare(tsk) <= 0
    tsk2 = {"deadline": "29-11-2026"}
    assert date_compare(tsk2) <= 0


def test_ask(monkeypatch, capsys):
    monkeypatch.setattr("sys.stdin", io.StringIO("1"))
    ask()
    captured = capsys.readouterr()

    assert "what do you want to do?: " in captured.out
    assert "1" in captured.out


def test_mark_task_done(tmp_path):
    content = {
        "tasks": [
            {
                "no": 1,
                "task": "make all 15 questions for the BDMO academic team",
                "priority": "high",
                "tags": "eca",
                "deadline": "03-12-2026",
                "completion-status": "Not completed",
            }
        ]
    }
    d = tmp_path / "sub"
    d.mkdir()
    p = d / "test.json"
    with open(p, "w") as file:
        json.dump(content, file, indent=4)
    with open(p) as file:
        data = json.load(file)
    num = "1"
    assert data == content
    mark_task_done(p, no=num)
    with open(p) as file:
        new_data = json.load(file)
    tasks = new_data["tasks"]
    task = tasks[0]
    assert task["completion-status"] == "completed"
