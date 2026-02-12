def validate_task_status_change(old_status: str, new_status: str):
    allowed_transitions = {
        "nieuw": ["bezig"],
        "bezig": ["afgerond"],
        "afgerond": []
    }

    if new_status not in allowed_transitions.get(old_status, []):
        raise ValueError(f"Status overgang niet toegestaan: {old_status} -> {new_status}")


def validate_project_can_close(tasks):
    for task in tasks:
        if task.status != "afgerond":
            raise ValueError("Project kan niet gesloten worden: niet alle taken zijn afgerond.")


def validate_task_can_be_deleted(task):
    if task.status != "afgerond":
        raise ValueError("Taak kan alleen verwijderd worden als deze afgerond is.")


def validate_unique_project_name(projects, new_name: str):
    for project in projects:
        if project.name.lower() == new_name.lower():
            raise ValueError("Projectnaam bestaat al. Kies een andere naam.")
