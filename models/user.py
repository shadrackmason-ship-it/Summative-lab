from models.project import Project

class User:
    def __init__(self, name):
        self.name = name
        self.projects = []

    def add_project(self, title):
        self.projects.append(Project(title))

    def get_project(self, title):
        for p in self.projects:
            if p.title == title:
                return p
        return None

    def to_dict(self):
        return {
            "name": self.name,
            "projects": [p.to_dict() for p in self.projects]
        }

    @classmethod
    def from_dict(cls, data):
        user = cls(data["name"])
        user.projects = [Project.from_dict(p) for p in data.get("projects", [])]
        return user