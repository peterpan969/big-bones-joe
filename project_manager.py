from models import Project
from validators import validate_project_can_close, validate_unique_project_name


class ProjectManager:
    def __init__(self):
        self.projects = []
        self.next_project_id = 1

    def create_project(self, name: str) -> Project:
        validate_unique_project_name(self.projects, name)

        project = Project(id=self.next_project_id, name=name)
        self.projects.append(project)
        self.next_project_id += 1
        return project

    def get_project(self, project_id: int):
        return next((p for p in self.projects if p.id == project_id), None)

    def close_project(self, project: Project):
        validate_project_can_close(project.tasks)
        project.is_closed = True

def create_project(self, name: str) -> Project:
    name = name.strip()
    validate_unique_project_name(self.projects, name)

    project = Project(id=self.next_project_id, name=name)
    self.projects.append(project)
    self.next_project_id += 1
    return project
