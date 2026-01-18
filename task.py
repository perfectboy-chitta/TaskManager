class Task:
    _id_counter = 1  # Class-level counter for unique IDs

    def __init__(self, title, description, status="Pending"):
        self.id = Task._id_counter
        self.title = title
        self.description = description
        self.status = status
        Task._id_counter += 1

    
    def __str__(self):
        return f"[{self.id}] {self.title} ({self.status})\n    {self.description}"

    def update(self, title=None, description=None, status=None):
        if title is not None:
            self.title = title
        if description is not None:
            self.description = description
        if status is not None:
            self.status = status
