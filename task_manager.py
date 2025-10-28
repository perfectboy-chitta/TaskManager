from task import Task  # Import the Task class from task.py

class TaskManager:
    
    def __init__(self):
        self.tasks = []

    def _find_task_by_id(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    # --- Create ---
    def create_task(self, title, description):
        new_task = Task(title, description)
        self.tasks.append(new_task)
        return new_task

    # --- Read ---
    def read_tasks(self):
        return self.tasks

    # --- Update ---
    def update_task(self, task_id, title=None, description=None, status=None):
        task = self._find_task_by_id(task_id)
        if task:
            task.update(title, description, status)
            return True
        return False 

    # --- Delete ---
    def delete_task(self, task_id):
        """
        Deletes a task identified by task_id.
        Returns True if the deletion was successful, False otherwise.
        """
        task = self._find_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            return True
        return False  # Task not found