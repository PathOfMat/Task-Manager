import unittest
from task_manager import Employee, Task  # Импортируйте классы из вашего основного файла

class TestEmployee(unittest.TestCase):

    def setUp(self):
        self.employee = Employee(1, "Иван", "Разработчик", 80000)

    def test_add_hours(self):
        self.employee.add_hours(8)
        self.assertEqual(self.employee.hours_worked, 8)

    def test_calculate_pay(self):
        self.employee.add_hours(160)
        self.assertEqual(self.employee.calculate_pay(), 80000)

    def test_reset_statistics(self):
        self.employee.add_hours(8)
        self.employee.completed_tasks = 5
        self.employee.reset_statistics()
        self.assertEqual(self.employee.hours_worked, 0)
        self.assertEqual(self.employee.completed_tasks, 0)


class TestTask(unittest.TestCase):

    def setUp(self):
        self.task = Task(1, "Задача 1", "Описание задачи 1")

    def test_assign_employee(self):
        employee = Employee(1, "Иван", "Разработчик", 80000)
        self.task.assign_employee(employee)
        self.assertEqual(self.task.assigned_employee, employee)

    def test_mark_complete(self):
        self.task.mark_complete()
        self.assertEqual(self.task.status, "Завершено")


if __name__ == "__main__":
    unittest.main()
