class Task:

    def __init__(self,title,description,category,task_date,task_time,priority):

        self.title=title
        self.description=description
        self.category=category
        self.task_date=task_date
        self.task_time=task_time
        self.priority=priority

        self.status="Pending"