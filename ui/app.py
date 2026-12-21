import sys
import os
import threading
import tkinter as tk
from tkinter import messagebox, simpledialog

PROJECT_PATH=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_PATH not in sys.path:
    sys.path.insert(0,PROJECT_PATH)

from modules.database_module import create_tables,get_connection
from modules.command_module import process_command
from modules.voice_module import listen,speak

create_tables()


class MindVaultApp:

    def __init__(self,root):

        self.root=root
        self.root.title("MINDVAULT - Personal Memory & Life Assistant")
        self.root.geometry("1100x720")
        self.root.minsize(900,620)
        self.root.configure(bg="#0f172a")

        self.setup_style()
        self.create_ui()

        self.show_output(
            "Welcome to MINDVAULT\n\n"
            "Your personal memory and life assistant is ready.\n\n"
            "Use the buttons on the left or type a command below."
        )

        self.refresh_data()


    # ---------------- UI ----------------

    def setup_style(self):

        self.colors={
            "bg":"#0f172a",
            "panel":"#111827",
            "panel2":"#1e293b",
            "input":"#0b1220",
            "text":"#e5e7eb",
            "muted":"#94a3b8",
            "cyan":"#67e8f9",
            "blue":"#0891b2",
            "blue2":"#0e7490",
            "green":"#22c55e",
            "purple":"#a78bfa",
            "yellow":"#f59e0b",
            "red":"#ef4444"
        }


    def create_ui(self):

        # Header
        header=tk.Frame(
            self.root,
            bg=self.colors["panel"],
            height=88
        )
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="MINDVAULT",
            font=("Segoe UI",25,"bold"),
            fg=self.colors["cyan"],
            bg=self.colors["panel"]
        ).pack(anchor="w",padx=28,pady=(13,0))

        tk.Label(
            header,
            text="Personal Memory & Life Assistant",
            font=("Segoe UI",10),
            fg=self.colors["muted"],
            bg=self.colors["panel"]
        ).pack(anchor="w",padx=30)


        # Main
        main=tk.Frame(
            self.root,
            bg=self.colors["bg"]
        )
        main.pack(
            fill="both",
            expand=True,
            padx=22,
            pady=18
        )


        # Left sidebar
        sidebar=tk.Frame(
            main,
            bg=self.colors["panel"],
            width=275
        )
        sidebar.pack(
            side="left",
            fill="y",
            padx=(0,15)
        )
        sidebar.pack_propagate(False)

        tk.Label(
            sidebar,
            text="QUICK ACTIONS",
            font=("Segoe UI",10,"bold"),
            fg=self.colors["cyan"],
            bg=self.colors["panel"]
        ).pack(
            anchor="w",
            padx=18,
            pady=(18,10)
        )

        self.add_side_button(
            sidebar,
            "📋  Today's Schedule",
            lambda:self.command("show all for today")
        )

        self.add_side_button(
            sidebar,
            "📅  Tomorrow's Schedule",
            lambda:self.command("show all for tomorrow")
        )

        self.add_side_button(
            sidebar,
            "🧠  Show Memories",
            lambda:self.command("show memory")
        )

        self.add_side_button(
            sidebar,
            "➕  Add Task",
            self.add_task_dialog
        )

        self.add_side_button(
            sidebar,
            "📝  Add Assignment",
            self.add_assignment_dialog
        )

        self.add_side_button(
            sidebar,
            "🎯  Add Event",
            self.add_event_dialog
        )

        self.add_side_button(
            sidebar,
            "🔄  Refresh",
            self.refresh_data
        )


        tk.Label(
            sidebar,
            text="VOICE",
            font=("Segoe UI",10,"bold"),
            fg=self.colors["cyan"],
            bg=self.colors["panel"]
        ).pack(
            anchor="w",
            padx=18,
            pady=(22,8)
        )

        self.voice_button=tk.Button(
            sidebar,
            text="🎤  Voice Mode",
            command=self.start_voice,
            font=("Segoe UI",10,"bold"),
            fg="white",
            bg=self.colors["blue"],
            activebackground=self.colors["blue2"],
            relief="flat",
            cursor="hand2",
            pady=11
        )
        self.voice_button.pack(
            fill="x",
            padx=18
        )


        # Main right side
        right=tk.Frame(
            main,
            bg=self.colors["bg"]
        )
        right.pack(
            side="left",
            fill="both",
            expand=True
        )


        # Information cards
        cards=tk.Frame(
            right,
            bg=self.colors["bg"]
        )
        cards.pack(
            fill="x",
            pady=(0,12)
        )

        self.task_count=self.make_card(
            cards,
            "TASKS",
            self.colors["green"]
        )

        self.assignment_count=self.make_card(
            cards,
            "ASSIGNMENTS",
            self.colors["purple"]
        )

        self.event_count=self.make_card(
            cards,
            "EVENTS",
            self.colors["yellow"]
        )

        self.memory_count=self.make_card(
            cards,
            "MEMORIES",
            self.colors["cyan"]
        )


        # Output panel
        output_panel=tk.Frame(
            right,
            bg=self.colors["panel"]
        )
        output_panel.pack(
            fill="both",
            expand=True
        )

        tk.Label(
            output_panel,
            text="MINDVAULT OUTPUT",
            font=("Segoe UI",10,"bold"),
            fg=self.colors["cyan"],
            bg=self.colors["panel"]
        ).pack(
            anchor="w",
            padx=15,
            pady=(12,7)
        )

        text_frame=tk.Frame(
            output_panel,
            bg=self.colors["panel"]
        )
        text_frame.pack(
            fill="both",
            expand=True,
            padx=12,
            pady=(0,12)
        )

        self.output=tk.Text(
            text_frame,
            bg=self.colors["input"],
            fg=self.colors["text"],
            insertbackground="white",
            selectbackground="#164e63",
            font=("Consolas",10),
            relief="flat",
            wrap="word",
            padx=15,
            pady=12
        )
        self.output.pack(
            side="left",
            fill="both",
            expand=True
        )

        scroll=tk.Scrollbar(
            text_frame,
            command=self.output.yview
        )
        scroll.pack(
            side="right",
            fill="y"
        )

        self.output.config(
            yscrollcommand=scroll.set,
            state="disabled"
        )


        # Command bar
        command_bar=tk.Frame(
            self.root,
            bg=self.colors["panel"],
            height=70
        )
        command_bar.pack(
            fill="x"
        )
        command_bar.pack_propagate(False)

        self.entry=tk.Entry(
            command_bar,
            bg=self.colors["input"],
            fg="white",
            insertbackground="white",
            font=("Segoe UI",11),
            relief="flat"
        )
        self.entry.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(18,8),
            pady=15
        )

        self.entry.bind(
            "<Return>",
            lambda event:self.run_command()
        )

        tk.Button(
            command_bar,
            text="SEND",
            command=self.run_command,
            font=("Segoe UI",10,"bold"),
            fg="white",
            bg=self.colors["blue"],
            activebackground=self.colors["blue2"],
            relief="flat",
            cursor="hand2",
            padx=22
        ).pack(
            side="right",
            padx=(0,18),
            pady=15
        )


    def add_side_button(self,parent,text,command):

        tk.Button(
            parent,
            text=text,
            command=command,
            anchor="w",
            font=("Segoe UI",10),
            fg=self.colors["text"],
            bg=self.colors["panel2"],
            activebackground="#164e63",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            padx=13,
            pady=9
        ).pack(
            fill="x",
            padx=18,
            pady=3
        )


    def make_card(self,parent,title,color):

        frame=tk.Frame(
            parent,
            bg=self.colors["panel"],
            height=75
        )
        frame.pack(
            side="left",
            fill="both",
            expand=True,
            padx=4
        )
        frame.pack_propagate(False)

        tk.Frame(
            frame,
            bg=color,
            width=4
        ).pack(
            side="left",
            fill="y"
        )

        tk.Label(
            frame,
            text=title,
            font=("Segoe UI",9,"bold"),
            fg=color,
            bg=self.colors["panel"]
        ).pack(
            anchor="w",
            padx=13,
            pady=(10,0)
        )

        count=tk.Label(
            frame,
            text="0",
            font=("Segoe UI",18,"bold"),
            fg="white",
            bg=self.colors["panel"]
        )
        count.pack(
            anchor="w",
            padx=13
        )

        return count


    # ---------------- Output ----------------

    def show_output(self,text):

        self.output.config(state="normal")
        self.output.delete("1.0",tk.END)
        self.output.insert(tk.END,text)
        self.output.config(state="disabled")


    def add_output(self,text):

        self.output.config(state="normal")
        self.output.insert(tk.END,"\n\n"+text)
        self.output.see(tk.END)
        self.output.config(state="disabled")


    # ---------------- Commands ----------------

    def command(self,command):

        self.entry.delete(0,tk.END)
        self.entry.insert(0,command)
        self.run_command()


    def run_command(self):

        command=self.entry.get().strip()

        if command=="":
            return

        self.entry.delete(0,tk.END)

        self.add_output(
            "You: "+command
        )

        if command.lower()=="exit":
            self.root.destroy()
            return

        try:

            answer=process_command(command)

            self.add_output(
                "MINDVAULT:\n"+answer
            )

            self.refresh_data()

            threading.Thread(
                target=speak,
                args=(answer,),
                daemon=True
            ).start()

        except Exception as error:

            self.add_output(
                "ERROR:\n"+str(error)
            )


    # ---------------- Dialogs ----------------

    def add_task_dialog(self):

        title=simpledialog.askstring(
            "Add Task",
            "Enter task name:"
        )

        if not title:
            return

        date=simpledialog.askstring(
            "Task Date",
            "Enter date (today/tomorrow/DD-MM-YYYY):",
            initialvalue="today"
        )

        if not date:
            return

        command="add task for "+date+" "+title

        self.command(command)


    def add_assignment_dialog(self):

        title=simpledialog.askstring(
            "Add Assignment",
            "Enter assignment name:"
        )

        if not title:
            return

        date=simpledialog.askstring(
            "Assignment Date",
            "Enter due date (today/tomorrow/DD-MM-YYYY):",
            initialvalue="tomorrow"
        )

        if not date:
            return

        command="add assignment for "+date+" "+title

        self.command(command)


    def add_event_dialog(self):

        title=simpledialog.askstring(
            "Add Event",
            "Enter event name:"
        )

        if not title:
            return

        date=simpledialog.askstring(
            "Event Date",
            "Enter event date (today/tomorrow/DD-MM-YYYY):",
            initialvalue="tomorrow"
        )

        if not date:
            return

        command="add event for "+date+" "+title

        self.command(command)


    # ---------------- Voice ----------------

    def start_voice(self):

        self.voice_button.config(
            text="🎤 Listening...",
            state="disabled"
        )

        self.add_output(
            "MINDVAULT: Voice mode activated...\n"
            "Speak your command."
        )

        threading.Thread(
            target=self.voice_thread,
            daemon=True
        ).start()


    def voice_thread(self):

        try:

            command=listen()

            if command:

                self.root.after(
                    0,
                    lambda:self.process_voice(command)
                )

            else:

                self.root.after(
                    0,
                    lambda:self.add_output(
                        "MINDVAULT: I could not understand your voice."
                    )
                )

        except Exception as error:

            self.root.after(
                0,
                lambda:self.add_output(
                    "VOICE ERROR:\n"+str(error)
                )
            )

        finally:

            self.root.after(
                0,
                lambda:self.voice_button.config(
                    text="🎤  Voice Mode",
                    state="normal"
                )
            )


    def process_voice(self,command):

        self.add_output(
            "You: "+command
        )

        try:

            answer=process_command(command)

            self.add_output(
                "MINDVAULT:\n"+answer
            )

            self.refresh_data()

            threading.Thread(
                target=speak,
                args=(answer,),
                daemon=True
            ).start()

        except Exception as error:

            self.add_output(
                "ERROR:\n"+str(error)
            )


    # ---------------- Database Counts ----------------

    def refresh_data(self):

        try:

            conn=get_connection()
            cursor=conn.cursor()

            cursor.execute(
                "SELECT COUNT(*) FROM tasks"
            )
            tasks=cursor.fetchone()[0]

            cursor.execute(
                "SELECT COUNT(*) FROM assignments"
            )
            assignments=cursor.fetchone()[0]

            cursor.execute(
                "SELECT COUNT(*) FROM events"
            )
            events=cursor.fetchone()[0]

            cursor.execute(
                "SELECT COUNT(*) FROM memories"
            )
            memories=cursor.fetchone()[0]

            conn.close()

            self.task_count.config(
                text=str(tasks)
            )

            self.assignment_count.config(
                text=str(assignments)
            )

            self.event_count.config(
                text=str(events)
            )

            self.memory_count.config(
                text=str(memories)
            )

        except Exception:
            pass


def main():

    root=tk.Tk()

    app=MindVaultApp(root)

    root.protocol(
        "WM_DELETE_WINDOW",
        root.destroy
    )

    root.mainloop()


if __name__=="__main__":
    main()
