import tkinter as tk
from tkinter import messagebox, simpledialog, Listbox, Frame, Scrollbar
from models import Employee, Task
from storage import load_data, save_data
from analysis import visualize_data

class TimeTrackingApp:
    def __init__(self, master):
        self.master = master
        master.title("Учет рабочего времени и задач")

        self.employees = self.load_employees()  # Загрузка сотрудников
        self.tasks = self.load_tasks()  # Загрузка задач

        self.button_frame = Frame(master)
        self.button_frame.pack(side=tk.LEFT, padx=10)

        self.output_frame = Frame(master)
        self.output_frame.pack(side=tk.RIGHT, padx=10)

        self.output_listbox = Listbox(self.output_frame, width=140, height=15)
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

        self.assign_task_button = tk.Button(self.button_frame, text="Назначить задачу", command=self.assign_task)
        self.assign_task_button.grid(row=3, column=0, sticky="ew")

        self.complete_task_button = tk.Button(self.button_frame, text="Завершить задачу", command=self.complete_task)
        self.complete_task_button.grid(row=4, column=0, sticky="ew")

        # Кнопки во втором столбце
        self.reset_employee_stats_button = tk.Button(self.button_frame, text="Сбросить статистику сотрудника", command=self.reset_employee_statistics)
        self.reset_employee_stats_button.grid(row=3, column=1, sticky="ew")

        self.reset_all_stats_button = tk.Button(self.button_frame, text="Сбросить статистику всех", command=self.reset_all_statistics)
        self.reset_all_stats_button.grid(row=4, column=1, sticky="ew")

        self.visualize_data_button = tk.Button(self.button_frame, text="Визуализировать данные", command=self.visualize_data)
        self.visualize_data_button.grid(row=2, column=1, sticky="ew")

        self.show_employees_button = tk.Button(self.button_frame, text="Показать сотрудников", command=self.show_employees)
        self.show_employees_button.grid(row=0, column=1, sticky="ew")

        self.show_tasks_button = tk.Button(self.button_frame, text="Показать активные задачи", command=self.show_active_tasks)
        self.show_tasks_button.grid(row=1, column=1, sticky="ew")

    def load_employees(self):
        employees_data = load_data('data/employees.json')
        return [Employee.from_dict(emp) for emp in employees_data]

    def load_tasks(self):
        tasks_data = load_data('data/tasks.json')
        return [Task.from_dict(task) for task in tasks_data]

    def save_data(self):
        save_data('data/employees.json', [emp.to_dict() for emp in self.employees])
        save_data('data/tasks.json', [task.to_dict() for task in self.tasks])

    def add_employee(self):
        name = simpledialog.askstring("Имя", "Введите имя сотрудника:")
        if not name:
            messagebox.showwarning("Ошибка", "Имя сотрудника не может быть пустым.")
            return
        position = simpledialog.askstring("Должность", "Введите должность сотрудника:")
        salary = simpledialog.askfloat("Зарплата", "Введите зарплату сотрудника:")
        employee_id = len(self.employees) + 1
        employee = Employee(employee_id, name, position, salary)
        self.employees.append(employee)
        self.save_data()
        messagebox.showinfo("Успех", f"Сотрудник {name} добавлен.")

    def add_task(self):
        title = simpledialog.askstring("Название задачи", "Введите название задачи:")
        if not title:
            messagebox.showwarning("Ошибка", "Название задачи не может быть пустым.")
            return
        description = simpledialog.askstring("Описание задачи", "Введите описание задачи:")
        task_id = len(self.tasks) + 1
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
                task.assigned_employee.remove_task(task)
            task.mark_complete()
            task.unassign_employee()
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

    def reset_employee_statistics(self):
        employee_name = simpledialog.askstring("Сброс статистики", "Введите имя сотрудника для сброса статистики:")
        if not employee_name:
            messagebox.showwarning("Ошибка", "Имя сотрудника не может быть пустым.")
            return
        employee = next((emp for emp in self.employees if emp.name == employee_name), None)

        if employee:
            employee.reset_statistics()
            self.save_data()
            messagebox.showinfo("Успех", f"Статистика для сотрудника '{employee_name}' сброшена.")
        else:
            messagebox.showwarning("Ошибка", f"Сотрудник '{employee_name}' не найден.")

    def reset_all_statistics(self):
        if messagebox.askyesno("Подтверждение", "Вы уверены, что хотите сбросить статистику всех сотрудников?"):
            for employee in self.employees:
                employee.reset_statistics()
            self.save_data()
            messagebox.showinfo("Успех", "Статистика всех сотрудников сброшена.")

    def show_employees(self):
        self.output_listbox.delete(0, tk.END)
        for employee in self.employees:
            task_info = "\n".join(employee.get_task_info())
            pay = employee.calculate_pay()
            self.output_listbox.insert(tk.END, f"ID: {employee.employee_id}, Сотрудник: {employee.name}, Должность: {employee.position}, Зарплата: {employee.salary}, Отработано часов: {employee.hours_worked}, Выполнено задач: {employee.completed_tasks}, Заработок: {pay:.2f}, Задачи:\n{task_info if task_info else 'Нет задач'}")

    def show_active_tasks(self):
        self.output_listbox.delete(0, tk.END)
        for task in self.tasks:
            assigned_employee = task.assigned_employee.name if task.assigned_employee else 'Не назначен'
            self.output_listbox.insert(tk.END, f"ID: {task.task_id}, Задача: {task.title}, Статус: {task.status}, Назначен: {assigned_employee}")

    def visualize_data(self):
        visualize_data(self.employees)  # Визуализация данных с помощью функции из analysis.py
