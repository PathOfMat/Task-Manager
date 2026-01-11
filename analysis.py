import matplotlib.pyplot as plt
from models import Employee

def visualize_data(employees):
    employee_names = [employee.name for employee in employees]
    completed_tasks = [employee.completed_tasks for employee in employees]
    hours_worked = [employee.hours_worked for employee in employees]
    salaries = [employee.calculate_pay() for employee in employees]

    # Создаем график
    fig, ax = plt.subplots(3, 1, figsize=(10, 15))

    # График выполненных задач
    ax[0].bar(employee_names, completed_tasks, color='blue')
    ax[0].set_title('Количество выполненных задач')
    ax[0].set_ylabel('Выполненные задачи')
    ax[0].set_xticklabels(employee_names, rotation=45)

    # График отработанного времени
    ax[1].bar(employee_names, hours_worked, color='green')
    ax[1].set_title('Отработанное время (часы)')
    ax[1].set_ylabel('Часы')
    ax[1].set_xticklabels(employee_names, rotation=45)

    # График заработка
    ax[2].bar(employee_names, salaries, color='orange')
    ax[2].set_title('Заработок')
    ax[2].set_ylabel('Заработок')
    ax[2].set_xticklabels(employee_names, rotation=45)

    plt.tight_layout()
    plt.show()
