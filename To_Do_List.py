import csv

FILENAME = "tasks.csv"


class InvalidError(Exception):
    pass


class Task:
    PRIORITIES = ("High", "Medium", "Low")

    def __init__(self, name, description, priority):
        self.name = name
        self.description = description
        self.priority = priority

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, name):
        name = name.strip()
        if not name:
            raise InvalidError("Name cannot be empty")
        self.__name = name

    @property
    def description(self):
        return self.__description

    @description.setter
    def description(self, description):
        description = description.strip()
        if not description:
            raise InvalidError("Description cannot be empty")
        self.__description = description

    @property
    def priority(self):
        return self.__priority

    @priority.setter
    def priority(self, priority):
        priority = priority.strip().capitalize()
        if priority not in Task.PRIORITIES:
            raise InvalidError("Priority must be High, Medium or Low")
        self.__priority = priority


class ToDoList:
    def __init__(self, filename):
        self.filename = filename
        self.tasks = []
        self.load_csv()

    def add_task(self, task):
        self.tasks.append(task)
        self.save_csv()

    def remove_task(self, index):
        if index < 0 or index >= len(self.tasks):
            raise InvalidError("Invalid task number")
        removed = self.tasks.pop(index)
        self.save_csv()
        return removed

    def display_tasks(self):
        if not self.tasks:
            print("No tasks yet.")
            return
        for number, task in enumerate(self.tasks, start=1):
            print(f"{number}. {task.name} - {task.description} ({task.priority})")

    def save_csv(self):
        with open(self.filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            for task in self.tasks:
                writer.writerow([task.name, task.description, task.priority])

    def load_csv(self):
        self.tasks = []
        try:
            with open(self.filename, newline="", encoding="utf-8") as file:
                for row in csv.reader(file):
                    if len(row) == 3:
                        try:
                            self.tasks.append(Task(row[0], row[1], row[2]))
                        except InvalidError:
                            pass  # skip bad rows
        except FileNotFoundError:
            pass  # first run: no file yet


def main():
    todo = ToDoList(FILENAME)

    while True:
        print("\n1. Add task")
        print("2. Remove task")
        print("3. View tasks")
        print("4. Save list")
        print("5. Exit")
        choice = input("Choose: ").strip()

        try:
            if choice == "1":
                name = input("Name: ")
                description = input("Description: ")
                priority = input("Priority (High/Medium/Low): ")
                todo.add_task(Task(name, description, priority))
                print("Task added.")

            elif choice == "2":
                todo.display_tasks()
                number = input("Task number to remove: ")
                if number.isdigit():
                    removed = todo.remove_task(int(number) - 1)
                    print(f"Removed: {removed.name}")
                else:
                    print("Please enter a number.")

            elif choice == "3":
                todo.display_tasks()

            elif choice == "4":
                todo.save_csv()
                print("Saved.")

            elif choice == "5":
                todo.save_csv()
                break

            else:
                print("Invalid option.")

        except InvalidError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()