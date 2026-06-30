from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()


def show_title():
    console.print(
        Panel.fit(
            "[bold cyan]Student Management System[/bold cyan]",
            border_style="green"
        )
    )


def show_menu():
    table = Table(title="Main Menu")

    table.add_column("Option", justify="center", style="cyan")
    table.add_column("Feature", style="green")

    table.add_row("1", "Add Student")
    table.add_row("2", "View Students")
    table.add_row("3", "Search Student")
    table.add_row("4", "Update Student")
    table.add_row("5", "Delete Student")
    table.add_row("6", "Sort Students")
    table.add_row("7", "Export CSV")
    table.add_row("8", "Dashboard")
    table.add_row("9", "Exit")

    console.print(table)


def success(message):
    console.print(f"[bold green]✔ {message}[/bold green]")


def error(message):
    console.print(f"[bold red]✖ {message}[/bold red]")


def info(message):
    console.print(f"[bold blue]{message}[/bold blue]")


def display_students(students):
    if not students:
        error("No students found.")
        return

    table = Table(title="Student Records")

    table.add_column("ID", justify="center", style="cyan", no_wrap=True)
    table.add_column("Name", style="green")
    table.add_column("Age", justify="center")
    table.add_column("Course", style="yellow")
    table.add_column("Semester", justify="center")
    table.add_column("CGPA", justify="center", style="magenta")
    table.add_column("Email", style="blue")
    table.add_column("Phone", justify="center")

    for student in students:
        table.add_row(
            str(student.student_id),
            student.name,
            str(student.age),
            student.course,
            str(student.semester),
            f"{student.cgpa:.2f}",
            student.email,
            student.phone
        )

    console.print(table)