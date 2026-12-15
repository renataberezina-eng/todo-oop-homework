from datetime import date, datetime


class Task:
    """Класс задачи."""

    def __init__(self, name, description="", due_date=None):
        self.name = name
        self.description = description
        self.is_done = False
        self.due_date = due_date

    def mark_as_done(self):
        """Отметить задачу как выполненную."""
        self.is_done = True

    def change_description(self, new_text):
        """Изменить описание задачи."""
        self.description = new_text

    def is_overdue(self):
        """Проверить, просрочена ли задача."""
        if self.is_done or self.due_date is None:
            return False
        if isinstance(self.due_date, str):
            due = datetime.strptime(self.due_date, "%Y-%m-%d").date()
        else:
            due = self.due_date
        return due < date.today()

    def __str__(self):
        status = "выполнена" if self.is_done else "не выполнена"
        return f"Задача: {self.name} ({status}), срок: {self.due_date}"


class Project:
    """Класс проекта."""

    def __init__(self, name, description=""):
        self.name = name
        self.description = description
        self.tasks = []

    def add_task(self, task):
        """Добавить задачу в проект."""
        self.tasks.append(task)

    def remove_task(self, task):
        """Удалить задачу из проекта."""
        if task in self.tasks:
            self.tasks.remove(task)

    def get_completed_tasks(self):
        """Вернуть список выполненных задач."""
        return [t for t in self.tasks if t.is_done]

    def get_progress(self):
        """Вернуть прогресс в процентах."""
        if not self.tasks:
            return 0
        completed = len(self.get_completed_tasks())
        return round(completed / len(self.tasks) * 100)

    def __str__(self):
        return f"Проект: {self.name} (задач: {len(self.tasks)})"


class User:
    """Класс пользователя."""

    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.projects = []

    def create_project(self, name, description=""):
        """Создать новый проект и добавить его пользователю."""
        project = Project(name, description)
        self.projects.append(project)
        return project

    def get_all_tasks(self):
        """Вернуть все задачи по всем проектам пользователя."""
        all_tasks = []
        for project in self.projects:
            all_tasks.extend(project.tasks)
        return all_tasks

    def __str__(self):
        return f"Пользователь: {self.name} ({self.email})"


# --- Пример работы системы ---
if __name__ == "__main__":
    # Создаём пользователя
    user = User("Анна", "anna@example.com")
    print(user)

    # Создаём проект
    project = user.create_project("Ремонт", "Подготовка квартиры к ремонту")
    print(project)

    # Создаём задачи
    task1 = Task("Купить краску", "Белая, 5 литров", "2026-12-20")
    task2 = Task("Вызвать мастера", "Позвонить Ивану", "2026-12-18")

    # Добавляем задачи в проект
    project.add_task(task1)
    project.add_task(task2)

    # Отмечаем одну задачу выполненной
    task1.mark_as_done()

    # Меняем описание второй задачи
    task2.change_description("Позвонить Ивану до 18:00")

    # Показываем результаты
    print("\nЗадачи в проекте:")
    for t in project.tasks:
        print(" -", t)

    print("\nВыполненные задачи:")
    for t in project.get_completed_tasks():
        print(" -", t.name)

    print(f"\nПрогресс проекта: {project.get_progress()}%")

    print("\nВсе задачи пользователя:")
    for t in user.get_all_tasks():
        print(" -", t)