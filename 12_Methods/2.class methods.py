# Class methods = Allow operations related to the class itself
#                 Take(cls) as the first parameter, which represents the class itself
#
# Class methods = Best for class-level data or require access to the class itself


class Student:
    count = 0
    total_cgpa = 0

    def __init__(self, name, cgpa):
        self.name = name
        self.cgpa = cgpa
        Student.count += 1
        Student.total_cgpa += 1

    # INSTANCE METHOD
    def get_info(self):
        return f"{self.name} - {self.cgpa}"

    @classmethod
    def get_count(cls):
        return f"Total no of students is {cls.count}"

    @classmethod
    def get_average_cpga(cls):
        return f"Total average is {cls.total_cgpa} / {cls.count:.2f}"

s1 = Student("alan", 3.9)
s2 = Student("dravid", 3.1)
s3 = Student("sid", 4.0)
s4 = Student("john", 4.2)

students = [s1,s2,s3,s4]
for student in students:
    print(student.get_info())

print(Student.get_count())
print(Student.get_average_cpga())