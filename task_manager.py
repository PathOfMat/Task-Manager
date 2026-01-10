import tkinter as tk
from tkinter import messagebox, simpledialog, Listbox, Frame, Scrollbar
import json
import os

class Employee:
    def __init__(self, employee_id, name, position, salary):
        self.employee_id = employee_id
        self.name = name
        self.position = position
        self.salary = salary
        self.hours_worked = 0
        self.tasks = []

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

    def get_task_info(self):
        return [f"{task.title}: {task.status}" for task in self.tasks]

    def to_dict(self):
        return {
            "employee_id": self.employee_id,
            "name": self.name,
            "position": self.position,
            "salary": self.salary,
            "hours_worked": self.hours_worked,
            "tasks": [task.to_dict() for task in self.tasks]
        }

    @staticmethod
    def from_dict(data):
        employee = Employee(data['employee_id'], data['name'], data['position'], data['salary'])
        employee.hours_worked = data.get('hours_worked', 0)  # Используем get для избежания KeyError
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
            self.assigned_employee.remove_task(self)  # Удаляем задачу у ранее назначенного сотрудника
        self.assigned_employee = employee
        employee.add_task(self)

    def unassign_employee(self):
        if self.assigned_employee:
            self.assigned_employee.remove_task(self)  # Удаляем задачу у сотрудника
            self.assigned_employee = None  # Снимаем назначение с сотрудника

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


class TimeTrackingApp:
    def __init__(self, master):
        self.master = master
        master.title("Учет рабочего времени и задач")

        self.employees = []
        self.tasks = []
        self.load_data()

        self.button_frame = Frame(master)
        self.button_frame.pack(side=tk.LEFT, padx=10)

        self.output_frame = Frame(master)
        self.output_frame.pack(side=tk.RIGHT, padx=10)

        self.output_listbox = Listbox(self.output_frame, width=70, height=15)
        self.output_listbox.pack()

        self.scrollbar = Scrollbar(self.output_frame)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.output_listbox.config(yscrollcommand=self.scrollbar.set)
        self.scrollbar.config(command=self.output_listbox.yview)

        # Кнопки в первом столбце
        self.add_employee_button = tk.Button(self.button_frame, text="Добавить сотрудника", command=self.add_employee)
        self.add_employee_button.grid(row=0, column=0, sticky="ew")

        self.add_task_button = tk.Button(self.button_frame, text="Добавить задачу", command=self.add_task)
        self.add_task_button.grid(row=1, column=0, sticky="ew")

        self.add_hours_button = tk.Button(self.button_frame, text="Добавить часы", command=self.add_hours)
        self.add_hours_button.grid(row=2, column=0, sticky="ew")

        # Кнопки во втором столбце
        self.assign_task_button = tk.Button(self.button_frame, text="Назначить задачу", command=self.assign_task)
        self.assign_task_button.grid(row=3, column=1, sticky="ew")

        self.complete_task_button = tk.Button(self.button_frame, text="Завершить задачу", command=self.complete_task)
        self.complete_task_button.grid(row=4, column=1, sticky="ew")

        self.show_employees_button = tk.Button(self.button_frame, text="Показать сотрудников", command=self.show_employees)
        self.show_employees_button.grid(row=0, column=1, sticky="ew")

        self.show_tasks_button = tk.Button(self.button_frame, text="Показать активные задачи", command=self.show_active_tasks)
        self.show_tasks_button.grid(row=1, column=1, sticky="ew")

    def load_data(self):
        if os.path.exists('employees.json'):
            with open('employees.json', 'r') as f:
                employees_data = json.load(f)
                self.employees = [Employee.from_dict(emp) for emp in employees_data]

        if os.path.exists('tasks.json'):
            with open('tasks.json', 'r') as f:
                tasks_data = json.load(f)
                self.tasks = [Task.from_dict(task) for task in tasks_data]

    def save_data(self):
        with open('employees.json', 'w') as f:
            json.dump([emp.to_dict() for emp in self.employees], f)

        with open('tasks.json', 'w') as f:
            json.dump([task.to_dict() for task in self.tasks], f)

    def add_employee(self):
        name = simpledialog.askstring("Имя", "Введите имя сотрудника:")
        if not name:  # Проверка на пустое имя
            messagebox.showwarning("Ошибка", "Имя сотрудника не может быть пустым.")
            return
        position = simpledialog.askstring("Должность", "Введите должность сотрудника:")
        salary = simpledialog.askfloat("Зарплата", "Введите зарплату сотрудника:")
        employee_id = len(self.employees) + 1  # Генерация уникального ID
        employee = Employee(employee_id, name, position, salary)
        self.employees.append(employee)
        self.save_data()
        messagebox.showinfo("Успех", f"Сотрудник {name} добавлен.")

    def add_task(self):
        title = simpledialog.askstring("Название задачи", "Введите название задачи:")
        if not title:  # Проверка на пустое название задачи
            messagebox.showwarning("Ошибка", "Название задачи не может быть пустым.")
            return
        description = simpledialog.askstring("Описание задачи", "Введите описание задачи:")
        task_id = len(self.tasks) + 1  # Генерация уникального ID
        task = Task(task_id, title, description)
        self.tasks.append(task)
        self.save_data()
        messagebox.showinfo("Успех", f"Задача '{title}' добавлена.")

    def add_hours(self):
        employee_name = simpledialog.askstring("Добавление часов", "Введите имя сотрудника:")
        hours = simpledialog.askfloat("Часы", "Введите количество отработанных часов:")
        employee = next((emp for emp in self.employees if emp.name == employee_name), None)

        if employee:
            employee.add_hours(hours)
            self.save_data()
            messagebox.showinfo("Успех", f"{hours} часов добавлено для {employee_name}. Заработок: {employee.calculate_pay():.2f}.")
        else:
            messagebox.showwarning("Ошибка", f"Сотрудник '{employee_name}' не найден.")

    def complete_task(self):
        task_title = simpledialog.askstring("Завершение задачи", "Введите название задачи для завершения:")
        task = next((t for t in self.tasks if t.title == task_title), None)

        if task:
            if task.assigned_employee:
                task.assigned_employee.remove_task(task)  # Удаляем задачу у сотрудника
            task.mark_complete()
            task.unassign_employee()  # Снимаем назначение с сотрудника
            self.save_data()
            messagebox.showinfo("Успех", f"Задача '{task_title}' завершена.")
        else:
            messagebox.showwarning("Ошибка", f"Задача '{task_title}' не найдена.")

    def assign_task(self):
        if not self.employees:
            messagebox.showwarning("Предупреждение", "Сначала добавьте сотрудников.")
            return

        title = simpledialog.askstring("Название задачи", "Введите название задачи:")
        employee_name = simpledialog.askstring("Назначение задачи", "Введите имя сотрудника для назначения задачи:")
        employee = next((emp for emp in self.employees if emp.name == employee_name), None)

        if employee:
            task = next((t for t in self.tasks if t.title == title), None)
            if task:
                task.assign_employee(employee)
                self.save_data()
                messagebox.showinfo("Успех", f"Задача '{title}' назначена {employee_name}.")
            else:
                messagebox.showwarning("Ошибка", f"Задача '{title}' не найдена.")
        else:
            messagebox.showwarning("Ошибка", f"Сотрудник '{employee_name}' не найден.")

    def show_employees(self):
        self.output_listbox.delete(0, tk.END)
        for employee in self.employees:
            task_info = "\n".join(employee.get_task_info())
            pay = employee.calculate_pay()
            self.output_listbox.insert(tk.END, f"ID: {employee.employee_id}, Сотрудник: {employee.name}, Должность: {employee.position}, Зарплата: {employee.salary}, Отработано часов: {employee.hours_worked}, Заработок: {pay:.2f}, Задачи:\n{task_info if task_info else 'Нет задач'}")

    def show_active_tasks(self):
        self.output_listbox.delete(0, tk.END)
        for task in self.tasks:
            assigned_employee = task.assigned_employee.name if task.assigned_employee else 'Не назначен'
            self.output_listbox.insert(tk.END, f"ID: {task.task_id}, Задача: {task.title}, Статус: {task.status}, Назначен: {assigned_employee}")


if __name__ == "__main__":
    root = tk.Tk()
    app = TimeTrackingApp(root)
    root.mainloop()
