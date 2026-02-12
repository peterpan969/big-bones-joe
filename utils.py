def print_project(project):
    print(f"\nProject [{project.id}] {project.name}")
    print(f"Status: {'GESLOTEN' if project.is_closed else 'OPEN'}")

    if not project.tasks:
        print("Geen taken.")
        return

    print("\nTaken:")
    for task in project.tasks:
        finished = task.finished_at.strftime("%Y-%m-%d %H:%M") if task.finished_at else "-"
        print(f"  [{task.id}] {task.title} | {task.status} | afgerond op: {finished}")
