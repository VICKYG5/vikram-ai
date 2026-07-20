class TaskHistory:

    def __init__(self):

        self.items = []

    def add(self, task):

        self.items.append(task)

    def latest(self, n=10):

        return self.items[-n:]


history = TaskHistory()
