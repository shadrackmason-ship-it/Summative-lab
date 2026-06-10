from models.task import Task

class Project:
    def __init__(self, title):
        self.title = title
        self.tasks = []

    def add_task(self, title):
        self.tasks.append(Task(title))

    def get_task(self, title):
        for t in self.tasks:
            if t.title == title:
                return t
        return None

    def to_dict(self):
        return {
            "title": self.title,
            "tasks": [t.to_dict() for t in self.tasks]
        }

    @classmethod
    def from_dict(cls, data):
        p = cls(data["title"])
        p.tasks = [Task.from_dict(t) for t in data.get("tasks", [])]
        return p