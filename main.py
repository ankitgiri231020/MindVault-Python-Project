from modules.database_module import create_tables
from modules.command_module import process_command
from modules.voice_module import speak,listen

from rich.console import Console
from rich.panel import Panel
from rich.table import Table


create_tables()
 
console=Console()



console.print(
    Panel(
        "[bold cyan]MINDVAULT[/bold cyan]\n"
        "[white]Personal Memory & Life Assistant[/white]",
        border_style="cyan"
    )
)

console.print(
    "[dim]Type [bold]help[/bold] for commands | "
    "[bold]voice[/bold] for voice mode | "
    "[bold]exit[/bold] to close[/dim]\n"
)



while True:

    command=console.input(
        "[bold green]You:[/bold green] "
    ).strip()


    if command.lower()=="exit":

        console.print(
            Panel(
                "[bold cyan]Goodbye tata see u 👋[/bold cyan]",
                border_style="cyan"
            )
        )

        break


    if command=="":

        continue



    if command.lower()=="voice":

        console.print(
            Panel(
                "[bold yellow]🎤 Voice Mode Activated[/bold yellow]\n"
                "Listening...",
                border_style="yellow"
            )
        )

        command=listen()

        if command=="":

            console.print(
                "[bold red]Could not understand your voice.[/bold red]\n"
            )

            continue


        console.print(
            "[bold blue]You said:[/bold blue] "
            +command
        )



    if command.lower()=="show all commands":

        command="help"



    answer=process_command(command)


    console.print(
        Panel(
            answer,
            title="[bold cyan]MINDVAULT[/bold cyan]",
            border_style="cyan"
        )
    )


    if command.lower()!="help":

        speak(answer)

    console.print()





# # # ADD TASK:
# # # add task for today Complete Python project
# # # add task for tomorrow Complete Python project
# # # add task for 29-09-2026 Prepare presentation
# # # add task for 29 September Prepare presentation

# # # ADD ASSIGNMENT:
# # # add assignment for today Python Assignment
# # # add assignment for tomorrow Python Assignment
# # # add assignment for 29-09-2026 AIML Assignment
# # # add assignment for 29 September AIML Assignment

# # # ADD EVENT:
# # # add event for today College Presentation
# # # add event for tomorrow College Presentation
# # # add event for 29-09-2026 Project Exhibition
# # # add event for 29 September Project Exhibition
# # # add event for tomorrow Meeting 2:00 p.m.

# # # MEMORY:
# # # save memory My project is MINDVAULT
# # # show memory
# # # search memory project

# # # SHOW:
# # # show all tasks for today
# # # show all tasks for tomorrow
# # # show all tasks for 29-09-2026

# # # show all assignments for tomorrow
# # # show all events for tomorrow

# # # show all for today
# # # show all for tomorrow
# # # show all for 29-09-2026

# # # OTHER:
# # # complete task 1
# # # help
# # # """



# import sqlite3
# conn=sqlite3.connect("database/mindvault.db")
# conn.execute("DELETE FROM tasks")
# conn.execute("DELETE FROM assignments")
# conn.execute("DELETE FROM events")
# conn.execute("DELETE FROM memories")
# conn.execute("DELETE FROM sqlite_sequence WHERE name='tasks'")
# conn.execute("DELETE FROM sqlite_sequence WHERE name='assignments'")
# conn.execute("DELETE FROM sqlite_sequence WHERE name='events'")
# conn.execute("DELETE FROM sqlite_sequence WHERE name='memories'")
# print("All data deleted successfully.")
# conn.commit()
# conn.close()