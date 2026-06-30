from dataclasses import dataclass, asdict
from typing import Dict, Any

@dataclass
class Task:
    """Класс, представляющий отдельную задачу."""
    title: str
    description: str
    is_important: bool
    is_urgent: bool
    is_completed: bool = False

    def get_eisenhower_category(self) -> str:
        """Определяет категорию задачи по матрице Эйзенхауэра."""
        if self.is_important and self.is_urgent:
            return "Сделать сейчас (Важно + Срочно)"
        elif self.is_important and not self.is_urgent:
            return "Запланировать (Важно + Не срочно)"
        elif not self.is_important and self.is_urgent:
            return "Делегировать (Не важно + Срочно)"
        else:
            return "Выполнить позже (Не важно + Не срочно)"

    def to_dict(self) -> Dict[str, Any]:
        """Преобразует объект задачи в словарь для JSON."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Task":
        """Создает объект задачи из словаря."""
        return cls(
            title=data["title"],
            description=data["description"],
            is_important=data["is_important"],
            is_urgent=data["is_urgent"],
            is_completed=data.get("is_completed", False)
        )