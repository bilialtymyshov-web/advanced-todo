from typing import List, Optional
from task import Task
from storage import Storage

class TaskManager:
    """Класс для управления бизнес-логикой списка задач."""
    def __init__(self, storage: Storage):
        self.storage = storage
        self._tasks: List[Task] = [Task.from_dict(t) for t in self.storage.load_tasks()]

    def _save(self) -> None:
        """Внутренний метод для синхронизации изменений с хранилищем."""
        tasks_data = [task.to_dict() for task in self._tasks]
        self.storage.save_tasks(tasks_data)

    def get_all_tasks(self) -> List[Task]:
        """Возвращает актуальный список всех задач."""
        return self._tasks

    def add_task(self, title: str, description: str, is_important: bool, is_urgent: bool) -> None:
        """Добавляет новую задачу."""
        new_task = Task(title, description, is_important, is_urgent)
        self._tasks.append(new_task)
        self._save()

    def delete_task(self, index: int) -> bool:
        """Удаляет задачу по индексу (0-indexed)."""
        if 0 <= index < len(self._tasks):
            self._tasks.pop(index)
            self._save()
            return True
        return False

    def toggle_status(self, index: int) -> bool:
        """Переключает статус выполнения задачи."""
        if 0 <= index < len(self._tasks):
            self._tasks[index].is_completed = not self._tasks[index].is_completed
            self._save()
            return True
        return False

    def update_task(self, index: int, title: str, description: str, is_important: bool, is_urgent: bool) -> bool:
        """Редактирует существующую задачу."""
        if 0 <= index < len(self._tasks):
            task = self._tasks[index]
            task.title = title
            task.description = description
            task.is_important = is_important
            task.is_urgent = is_urgent
            self._save()
            return True
        return False