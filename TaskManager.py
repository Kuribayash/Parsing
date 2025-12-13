import random

class Task:
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.deadline = random.randint(1, 30)  # день місяця
        self.done = random.choice([True, False])


class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)
        print(f"Завдання '{task.name}' додано")

    def remove_task(self, task):
        if task in self.tasks:
            self.tasks.remove(task)
            print(f"Завдання '{task.name}' видалено")

    def mark_done(self, task):
        task.done = True
        print(f"Завдання '{task.name}' виконано")

    def show_tasks(self):
        if not self.tasks:
            print("Завдань немає")
            return

        for task in self.tasks:
            status = "Виконано" if task.done else "Не виконано"
            print(f"{task.name} | {status} | дедлайн: день {task.deadline}")


task1 = Task("Домашка", "Зробити Python")
task2 = Task("Прибирання", "Прибрати кімнату")
task3 = Task("Прогулянка", "Вийти на вулицю")

manager = TaskManager()
manager.add_task(task1)
manager.add_task(task2)
manager.add_task(task3)

manager.show_tasks()