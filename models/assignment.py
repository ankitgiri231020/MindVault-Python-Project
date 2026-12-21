class Assignment:

    def __init__(self,subject,title,description,due_date,total_questions):

        self.subject=subject
        self.title=title
        self.description=description
        self.due_date=due_date

        self.total_questions=total_questions
        self.completed_questions=0

        self.status="Pending"