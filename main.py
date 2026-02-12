from project_manager import ProjectManager
from task_manager import TaskManager
from utils import print_project


def main():
    pm = ProjectManager()
    tm = TaskManager()

    while True:
        print("\n--- MENU ---")
        print("1. Project aanmaken")
        print("2. Taak toevoegen aan project")
        print("3. Taken tonen")
        print("4. Taak status wijzigen")
        print("5. Taak aanpassen")
        print("6. Taak verwijderen")
        print("7. Project sluiten")
        print("0. Stoppen")

        choice = input("Keuze: ")

        if choice == "0":
            print("Programma afgesloten.")
            break

        elif choice == "1":
            name = input("Projectnaam: ")

            try:
                project = pm.create_project(name)
                print(f"Project aangemaakt met ID {project.id}")
            except Exception as e:
                print("Fout:", e)

        elif choice == "2":
            pid = int(input("Project ID: "))
            project = pm.get_project(pid)

            if not project:
                print("Project niet gevonden.")
                continue

            if project.is_closed:
                print("Project is gesloten. Geen nieuwe taken mogelijk.")
                continue

            title = input("Titel taak: ")
            desc = input("Beschrijving: ")

            task = tm.create_task(title, desc)
            project.tasks.append(task)
            print("Taak toegevoegd.")

        elif choice == "3":
            pid = int(input("Project ID: "))
            project = pm.get_project(pid)

            if not project:
                print("Project niet gevonden.")
                continue

            print_project(project)

        elif choice == "4":
            pid = int(input("Project ID: "))
            project = pm.get_project(pid)

            if not project:
                print("Project niet gevonden.")
                continue

            tid = int(input("Taak ID: "))
            task = next((t for t in project.tasks if t.id == tid), None)

            if not task:
                print("Taak niet gevonden.")
                continue

            new_status = input("Nieuwe status (bezig/afgerond): ")

            try:
                tm.change_status(task, new_status)
                print("Status gewijzigd.")
            except Exception as e:
                print("Fout:", e)

        elif choice == "5":
            pid = int(input("Project ID: "))
            project = pm.get_project(pid)

            if not project:
                print("Project niet gevonden.")
                continue

            tid = int(input("Taak ID: "))
            task = next((t for t in project.tasks if t.id == tid), None)

            if not task:
                print("Taak niet gevonden.")
                continue

            title = input("Nieuwe titel (enter voor skip): ")
            desc = input("Nieuwe beschrijving (enter voor skip): ")

            try:
                tm.update_task(task, title if title else None, desc if desc else None)
                print("Taak aangepast.")
            except Exception as e:
                print("Fout:", e)

        elif choice == "6":
            pid = int(input("Project ID: "))
            project = pm.get_project(pid)

            if not project:
                print("Project niet gevonden.")
                continue

            tid = int(input("Taak ID: "))

            try:
                tm.delete_task(project, tid)
                print("Taak verwijderd.")
            except Exception as e:
                print("Fout:", e)

        elif choice == "7":
            pid = int(input("Project ID: "))
            project = pm.get_project(pid)

            if not project:
                print("Project niet gevonden.")
                continue

            try:
                pm.close_project(project)
                print("Project gesloten.")
            except Exception as e:
                print("Fout:", e)

        else:
            print("Ongeldige keuze.")


if __name__ == "__main__":
    main()
