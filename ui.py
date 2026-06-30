from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt, Confirm
from task_manager import TaskManager
from task import Task


class ConsoleUI:
    """Класс, отвечающий за консольный интерфейс пользователя."""

    def __init__(self, manager: TaskManager):
        self.manager = manager
        self.console = Console()

    def display_menu(self) -> None:
        """Отображает главное меню приложения."""
        self.console.print("\n[bold blue]=== Advanced To-Do List ===[/bold blue]")
        self.console.print("[1] 📋 Показать все задачи")
        self.console.print("[2] 🎯 Матрица Эйзенхауэра")
        self.console.print("[3] ➕ Добавить задачу")
        self.console.print("[4] ✏️  Редактировать задачу")
        self.console.print("[5] ✅ Изменить статус (Выполнено/Нет)")
        self.console.print("[6] ❌ Удалить задачу")
        self.console.print("[0] 🚪 Выход")

    def run(self) -> None:
        """Основной цикл работы интерфейса."""
        while True:
            self.display_menu()
            choice = Prompt.ask("\nВыберите действие", choices=["1", "2", "3", "4", "5", "6", "0"], default="1")

            if choice == "1":
                self.show_all_tasks()
            elif choice == "2":
                self.show_eisenhower_matrix()
            elif choice == "3":
                self.add_task_prompt()
            elif choice == "4":
                self.edit_task_prompt()
            elif choice == "5":
                self.toggle_task_prompt()
            elif choice == "6":
                self.delete_task_prompt()
            elif choice == "0":
                self.console.print("[bold green]До свидания![/bold green]")
                break

    def show_all_tasks(self) -> None:
        """Выводит таблицу со всеми задачами."""
        tasks = self.manager.get_all_tasks()
        if not tasks:
            self.console.print("[yellow]Список задач пуст.[/yellow]")
            return

        table = Table(title="Все задачи", title_style="bold magenta")
        table.add_column("№", justify="center", style="cyan", no_wrap=True)
        table.add_column("Название", style="white")
        table.add_column("Описание", style="italic dim")
        table.add_column("Категория матрицы", style="blue")
        table.add_column("Статус", justify="center")

        for idx, task in enumerate(tasks, start=1):
            status = "[green]✔ Выполнено[/green]" if task.is_completed else "[red]❌ В процессе[/red]"
            table.add_row(
                str(idx),
                task.title,
                task.description,
                task.get_eisenhower_category(),
                status
            )
        self.console.print(table)

    def show_eisenhower_matrix(self) -> None:
        """Отображает задачи, сгруппированные по матрице Эйзенхауэра."""
        tasks = self.manager.get_all_tasks()
        if not tasks:
            self.console.print("[yellow]Список задач пуст.[/yellow]")
            return

        categories = {
            "Сделать сейчас (Важно + Срочно)": ("[bold red]", []),
            "Запланировать (Важно + Не срочно)": ("[bold yellow]", []),
            "Делегировать (Не важно + Срочно)": ("[bold orange3]", []),
            "Выполнить позже (Не важно + Не срочно)": ("[bold green]", [])
        }

        for idx, task in enumerate(tasks, start=1):
            cat_name = task.get_eisenhower_category()
            if cat_name in categories:
                categories[cat_name][1].append((idx, task))

        self.console.print("\n[bold underline purple]МАТРИЦА ЭЙЗЕНХАУЭРА[/bold underline purple]\n")

        for cat_title, (style, cat_tasks) in categories.items():
            table = Table(title=f"{style}{cat_title}[/{style}]", title_align="left", box=None)
            table.add_column("ID", style="cyan")
            table.add_column("Задача", style="white")
            table.add_column("Статус", justify="center")

            if not cat_tasks:
                table.add_row("-", "[dim]Нет задач в этой категории[/dim]", "-")
            else:
                for idx, task in cat_tasks:
                    status = "[green]✔[/green]" if task.is_completed else "[red]❌[/red]"
                    title_style = "[strike dim]" if task.is_completed else ""
                    table.add_row(str(idx), f"{title_style}{task.title}", status)

            self.console.print(table)
            self.console.print("-" * 40)

    def add_task_prompt(self) -> None:
        """Интерфейс добавления задачи."""
        self.console.print("\n[bold green]Добавление новой задачи[/bold green]")
        title = Prompt.ask("Введите название задачи").strip()
        if not title:
            self.console.print("[red]Ошибка: название не может быть пустым![/red]")
            return

        description = Prompt.ask("Введите описание (необязательно)").strip()
        is_important = Confirm.ask("Задача важная?")
        is_urgent = Confirm.ask("Задача срочная?")

        self.manager.add_task(title, description, is_important, is_urgent)
        self.console.print("[bold green]🎉 Задача успешно добавлена![/bold green]")

    def edit_task_prompt(self) -> None:
        """Интерфейс редактирования задачи."""
        self.show_all_tasks()
        tasks = self.manager.get_all_tasks()
        if not tasks:
            return

        try:
            idx_input = int(Prompt.ask("\nВведите номер задачи для редактирования")) - 1
            if 0 <= idx_input < len(tasks):
                self.console.print(
                    "[bold yellow]Редактирование задачи (оставьте пустым, чтобы не менять)[/bold yellow]")

                current_task = tasks[idx_input]

                title = Prompt.ask(f"Название [{current_task.title}]", default=current_task.title).strip()
                description = Prompt.ask(f"Описание [{current_task.description}]",
                                         default=current_task.description).strip()
                is_important = Confirm.ask("Задача важная?", default=current_task.is_important)
                is_urgent = Confirm.ask("Задача срочная?", default=current_task.is_urgent)

                self.manager.update_task(idx_input, title, description, is_important, is_urgent)
                self.console.print("[bold green]✏️  Задача успешно обновлена![/bold green]")
            else:
                self.console.print("[red]Ошибка: Неверный номер задачи.[/red]")
        except ValueError:
            self.console.print("[red]Ошибка: Введите корректное число.[/red]")

    def toggle_task_prompt(self) -> None:
        """Интерфейс переключения статуса задачи."""
        self.show_all_tasks()
        tasks = self.manager.get_all_tasks()
        if not tasks:
            return

        try:
            idx_input = int(Prompt.ask("\nВведите номер задачи для изменения статуса")) - 1
            if self.manager.toggle_status(idx_input):
                self.console.print("[bold green]🔄 Статус задачи изменен![/bold green]")
            else:
                self.console.print("[red]Ошибка: Неверный номер задачи.[/red]")
        except ValueError:
            self.console.print("[red]Ошибка: Введите корректное число.[/red]")

    def delete_task_prompt(self) -> None:
        """Интерфейс удаления задачи."""
        self.show_all_tasks()
        tasks = self.manager.get_all_tasks()
        if not tasks:
            return

        try:
            idx_input = int(Prompt.ask("\nВведите номер задачи для удаления")) - 1
            if self.manager.delete_task(idx_input):
                self.console.print("[bold red]❌ Задача удалена![/bold red]")
            else:
                self.console.print("[red]Ошибка: Неверный номер задачи.[/red]")
        except ValueError:
            self.console.print("[red]Ошибка: Введите корректное число.[/red]")