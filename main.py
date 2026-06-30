#!/usr/bin/env python3
from storage import Storage
from task_manager import TaskManager
from ui import ConsoleUI

def main() -> None:
    """Точка входа в приложение."""
    # Инициализация компонентов согласно SRP (Single Responsibility Principle)
    storage = Storage(filename="tasks.json")
    manager = TaskManager(storage=storage)
    ui = ConsoleUI(manager=manager)

    # Запуск интерфейса
    ui.run()

if __name__ == "__main__":
    main()
