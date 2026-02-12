from datetime import datetime
from models import Task
from validators import validate_task_status_change, validate_task_can_be_deleted


class TaskManager:
    def __init__(self):
        self.next_task_id = 1

    def create_task(self, title: str, description: str = "") -> Task:
        task = Task(
            id=self.next_task_id,
            title=title,
            description=description
        )
        self.next_task_id += 1
        return task

    def update_task(self, task: Task, title: str = None, description: str = None):
        if task.status == "afgerond":
            raise ValueError("Afgeronde taak mag niet meer aangepast worden.")

        if title:
            task.title = title
        if description:
            task.description = description

    def change_status(self, task: Task, new_status: str):
        validate_task_status_change(task.status, new_status)

        task.status = new_status

        if new_status == "afgerond":
            task.finished_at = datetime.now()

    def delete_task(self, project, task_id: int):
        task = next((t for t in project.tasks if t.id == task_id), None)
        if not task:
            raise ValueError("Taak niet gevonden.")

        validate_task_can_be_deleted(task)
        project.tasks.remove(task)
