class Employee:
    def __init__(self, employee_id, name, position, salary):
        self.employee_id = employee_id
        self.name = name
        self.position = position
        self.salary = salary
        self.hours_worked = 0
        self.tasks = []
        self.completed_tasks = 0

    def add_hours(self, hours):
        self.hours_worked += hours

    def calculate_pay(self):
        if self.salary is None:  # Проверка на наличие зарплаты
            return 0
        return (self.salary / 160) * self.hours_worked

    def add_task(self, task):
        self.tasks.append(task)

    def remove_task(self, task):
        if task in self.tasks:  # Проверка, есть ли задача в списке перед удалением
            self.tasks.remove(task)
            self.completed_tasks += 1  # Увеличиваем счетчик выполненных задач

    def reset_statistics(self):
        self.hours_worked = 0
        self.completed_tasks = 0

    def get_task_info(self):
        """Возвращает информацию о задачах сотрудника."""
        return [f"{task.title}: {task.status}" for task in self.tasks]

    def to_dict(self):
        return {
            "employee_id": self.employee_id,
            "name": self.name,
            "position": self.position,
            "salary": self.salary,
            "hours_worked": self.hours_worked,
            "completed_tasks": self.completed_tasks,
            "tasks": [task.to_dict() for task in self.tasks]
        }

    @staticmethod
    def from_dict(data):
        employee = Employee(data['employee_id'], data['name'], data['position'], data['salary'])
        employee.hours_worked = data.get('hours_worked', 0)  # Используем get для избежания KeyError
        employee.completed_tasks = data.get('completed_tasks', 0)  # Получаем количество выполненных задач
        employee.tasks = [Task.from_dict(task) for task in data.get('tasks', [])]  # Используем get для избежания KeyError
        return employee

class Task:
    def __init__(self, task_id, title, description):
        self.task_id = task_id
        self.title = title
        self.description = description
        self.status = "В процессе"
        self.assigned_employee = None

    def assign_employee(self, employee):
        if self.assigned_employee:
            self.assigned_employee.remove_task(self)
        self.assigned_employee = employee
        employee.add_task(self)

    def unassign_employee(self):
        if self.assigned_employee:
            self.assigned_employee.remove_task(self)
            self.assigned_employee = None

    def mark_complete(self):
        self.status = "Завершено"

    def to_dict(self):
        return {
            "task_id": self.task_id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "assigned_employee": self.assigned_employee.employee_id if self.assigned_employee else None
        }

    @staticmethod
    def from_dict(data):
        task = Task(data['task_id'], data['title'], data['description'])
        task.status = data['status']
        return task
