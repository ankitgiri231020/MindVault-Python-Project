from modules.database_module import get_connection

from models.task import Task
from models.assignment import Assignment
from models.event import Event
from models.memory import Memory

from modules.task_module import add_task,complete_task
from modules.assignment_module import add_assignment

from modules.event_module import add_event
from modules.memory_module import add_memory,search_memory,get_memories

from datetime import datetime,timedelta

import re




def get_date_from_text(text):

    text=text.lower()

    today=datetime.now().date()

    if "today" in text:

        return str(today)

    if "tomorrow" in text:

        tomorrow=today+timedelta(days=1)

        return str(tomorrow)

    match=re.search(
        r'(\d{1,2})-(\d{1,2})-(\d{4})',
        text
    )

    if match:

        day=int(match.group(1))
        month=int(match.group(2))
        year=int(match.group(3))

        try:

            date=datetime(
                year,
                month,
                day
            ).date()

            return str(date)

        except ValueError:

            return None


    match=re.search(
        r'(\d{1,2})\s+'
        r'(january|february|march|april|may|june|july|'
        r'august|september|october|november|december)',
        text
    )

    if match:

        day=int(match.group(1))
        month_name=match.group(2)

        month=datetime.strptime(
            month_name,
            "%B"
        ).month

        year=today.year

        try:

            date=datetime(
                year,
                month,
                day
            ).date()

            return str(date)

        except ValueError:

            return None

    return None

def get_title_after_date(command):

    command=command.strip()

    command=re.sub(
        r'^add\s+(task|assignment|event)\s+for\s+',
        '',
        command
    )

    command=re.sub(
        r'^(today|tomorrow)\s*',
        '',
        command
    )

    command=re.sub(
        r'^\d{1,2}-\d{1,2}-\d{4}\s*',
        '',
        command
    )

    command=re.sub(
        r'^\d{1,2}\s+'
        r'(january|february|march|april|may|june|july|'
        r'august|september|october|november|december)'
        r'(?:\s+\d{4})?\s*',
        '',
        command
    )

    if command.startswith(":"):
        command=command[1:].strip()

    return command.strip()


def get_date_details(date):

    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute(
        "SELECT * FROM tasks WHERE task_date=?",
        (date,)
    )

    tasks=cursor.fetchall()

    cursor.execute(
        "SELECT * FROM assignments WHERE due_date=?",
        (date,)
    )

    assignments=cursor.fetchall()

    cursor.execute(
        "SELECT * FROM events WHERE event_date=?",
        (date,)
    )

    events=cursor.fetchall()

    conn.close()

    return tasks,assignments,events


def add_task_command(command):

    date=get_date_from_text(command)

    if not date:

        return "Please provide a valid date."

    title=get_title_after_date(command)

    if title=="":

        return (
            "Please provide a task name.\n"
            "Example: add task for tomorrow Complete Python project"
        )

    task=Task(
        title,
        "",
        "General",
        date,
        "",
        "Medium"
    )

    add_task(task)

    return "Task added successfully."


def add_assignment_command(command):

    date=get_date_from_text(command)

    if not date:

        return "Please provide a valid date."

    title=get_title_after_date(command)

    if title=="":

        return (
            "Please provide an assignment name.\n"
            "Example: add assignment for tomorrow Python Assignment"
        )

    assignment=Assignment(
        "General",
        title,
        "",
        date,
        0
    )

    add_assignment(assignment)

    return "Assignment added successfully."


def add_event_command(command):

    date=get_date_from_text(command)

    if not date:

        return "Please provide a valid date."

    title=get_title_after_date(command)

    if title=="":

        return (
            "Please provide an event name.\n"
            "Example: add event for tomorrow College Presentation"
        )

    event=Event(
        title,
        "",
        date,
        "",
        "",
        ""
    )

    add_event(event)

    return "Event added successfully."


def save_memory_command(command):

    content=command.replace(
        "save memory",
        "",
        1
    ).strip()

    if content.startswith(":"):

        content=content[1:].strip()

    if content=="":

        return (
            "Please provide memory content.\n"
            "Example: save memory My project is MINDVAULT"
        )

    memory=Memory(
        "Memory",
        content,
        "General"
    )

    add_memory(memory)

    return "Memory saved successfully."


def show_tasks(date):

    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute(
        "SELECT * FROM tasks WHERE task_date=?",
        (date,)
    )

    tasks=cursor.fetchall()

    conn.close()

    if not tasks:

        return "No tasks found."

    answer="TASKS\n"

    for task in tasks:

        answer+=str(task[0])
        answer+=". "
        answer+=task[1]
        answer+=" - "
        answer+=task[7]
        answer+="\n"

    return answer


def show_assignments(date):

    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute(
        "SELECT * FROM assignments WHERE due_date=?",
        (date,)
    )

    assignments=cursor.fetchall()

    conn.close()

    if not assignments:

        return "No assignments found."

    answer="ASSIGNMENTS\n"

    for assignment in assignments:

        answer+=str(assignment[0])
        answer+=". "
        answer+=assignment[2]
        answer+=" - "
        answer+=assignment[7]
        answer+="\n"

    return answer


def show_events(date):

    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute(
        "SELECT * FROM events WHERE event_date=?",
        (date,)
    )

    events=cursor.fetchall()

    conn.close()

    if not events:

        return "No events found."

    answer="EVENTS\n"

    for event in events:

        answer+=str(event[0])
        answer+=". "
        answer+=event[1]
        answer+="\n"

    return answer


def show_all_for_date(date):

    tasks,assignments,events=get_date_details(date)

    date_object=datetime.strptime(
        date,
        "%Y-%m-%d"
    ).date()

    answer="SCHEDULE FOR "+str(date_object)+"\n\n"

    answer+="TASKS\n"

    if tasks:

        for task in tasks:

            answer+=str(task[0])
            answer+=". "
            answer+=task[1]
            answer+=" - "
            answer+=task[7]
            answer+="\n"

    else:

        answer+="No tasks.\n"


    answer+="\nASSIGNMENTS\n"

    if assignments:

        for assignment in assignments:

            answer+=str(assignment[0])
            answer+=". "
            answer+=assignment[2]
            answer+=" - "
            answer+=assignment[7]
            answer+="\n"

    else:

        answer+="No assignments.\n"


    answer+="\nEVENTS\n"

    if events:

        for event in events:

            answer+=str(event[0])
            answer+=". "
            answer+=event[1]
            answer+="\n"

    else:

        answer+="No events.\n"

    return answer


def show_memories():

    memories=get_memories()

    if not memories:

        return "No memories found."

    answer="SAVED MEMORIES\n"

    for memory in memories:

        answer+=str(memory[0])
        answer+=". "
        answer+=memory[2]
        answer+="\n"

    return answer


def search_memory_command(command):

    keyword=command.replace(
        "search memory",
        "",
        1
    ).strip()

    if keyword=="":

        return "Please provide a memory keyword."

    memories=search_memory(keyword)

    if not memories:

        return "No matching memory found."

    answer="MEMORY SEARCH RESULTS\n"

    for memory in memories:

        answer+=str(memory[0])
        answer+=". "
        answer+=memory[2]
        answer+="\n"

    return answer


def process_command(command):

    command=command.lower().strip()


    if command.startswith("add task"):

        return add_task_command(command)


    if command.startswith("add assignment"):

        return add_assignment_command(command)


    if command.startswith("add event"):

        return add_event_command(command)


    if command.startswith("save memory"):

        return save_memory_command(command)


    if command.startswith("complete task"):

        match=re.search(
            r'complete task\s+(\d+)',
            command
        )

        if not match:

            return "Use format: complete task 1"

        task_id=int(match.group(1))

        success=complete_task(task_id)

        if success:

            return "Task completed successfully."

        return "Task ID not found."


    if command=="show memory" or command=="show memories":

        return show_memories()


    if command.startswith("search memory"):

        return search_memory_command(command)


    if command.startswith("show all"):

        date=get_date_from_text(command)

        if not date:

            return (
                "Please provide a date.\n"
                "Example: show all for tomorrow"
            )

        if "tasks" in command:

            return show_tasks(date)

        if "assignments" in command:

            return show_assignments(date)

        if "events" in command:

            return show_events(date)

        return show_all_for_date(date)


    if command=="help" or command=="commands":

        return """AVAILABLE COMMANDS

ADD TASK:
add task for today Complete Python project
add task for tomorrow Complete Python project
add task for 29-09-2026 Prepare presentation
add task for 29 September Prepare presentation

ADD ASSIGNMENT:
add assignment for today Python Assignment
add assignment for tomorrow Python Assignment
add assignment for 29-09-2026 AIML Assignment
add assignment for 29 September AIML Assignment

ADD EVENT:
add event for today College Presentation
add event for tomorrow College Presentation
add event for 29-09-2026 Project Exhibition
add event for 29 September Project Exhibition
add event for tomorrow Meeting 2:00 p.m.

MEMORY:
save memory My project is MINDVAULT
show memory
search memory project

SHOW:
show all tasks for today
show all tasks for tomorrow
show all tasks for 29-09-2026

show all assignments for tomorrow
show all events for tomorrow

show all for today
show all for tomorrow
show all for 29-09-2026

OTHER:
complete task 1
help
"""

    return (
        "Command not recognized.\n"
        "Type help to see available commands."
    )