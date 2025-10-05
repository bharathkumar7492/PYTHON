# Static methods = A method that belong to a class rather than any object from that class(instance)
#                  Usually used for general utility function

# Instance methods = Best for operations on instances of the class (objects)
# Static methods = Best for utility function that do not need access to class data.


class Employee:

    def __init__(self, name, job):
        self.name = name
        self.job = job

    def get_info(self):
        return f"{self.name} - {self.job}"

    @staticmethod
    def is_validJob(job):
        valid_job = ["Manager", "Developer", "TE", "HR", "BA"]
        return job in valid_job

print(Employee.is_validJob("chef"))
print(Employee.is_validJob("HR"))

emp1 = Employee(name="Scott", job="HR")
emp2 = Employee("Adam", "Developer")
emp3 = Employee("Smith", "TE")
emp4 = Employee("Devid", "BA")
emp5 = Employee("Alice", "Manager")

# print(emp1.get_info())
# print(emp2.get_info())
# print(emp3.get_info())
# print(emp4.get_info())
# print(emp5.get_info())

employees = [emp1, emp2, emp3, emp4, emp5]

for employee in employees:
    print(employee.get_info())

