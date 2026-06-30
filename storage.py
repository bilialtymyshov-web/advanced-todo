import json
import os
from typing import List, Dict, Any

class Storage:
    """Класс для работы с файловым хранилищем JSON."""
    def __init__(self, filename: str = "tasks.json"):
        self.filename = filename

    def load_tasks(self) -> List[Dict[str, Any]]:
        """Загружает список задач из файла. Возвращает пустой список при ошибках."""
        if not os.path.exists(self.filename):
            return []
        try:
            with open(self.filename, 'r', encoding='utf-8') as file:
                data = json.load(file)
                return data if isinstance(data, list) else []
        except (json.JSONDecodeError, IOError):
            # Если файл поврежден, возвращаем пустой список для отказоустойчивости
            return []

    def save_tasks(self, tasks_data: List[Dict[str, Any]]) -> bool:
        """Сохраняет список задач в файл."""
        try:
            with open(self.filename, 'w', encoding='utf-8') as file:
                json.dump(tasks_data, file, ensure_ascii=False, indent=4)
                return True
        except IOError:
            return False