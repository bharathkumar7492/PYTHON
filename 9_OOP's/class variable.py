# class variables = Shared among all instance(object) of a class
#                   Defined outside the constructor
#                   Allow you to share data all objects created from that class

class Student:


    student_year = 2024
    num_student =0

    def __init__(self,name,age):
        self.name = name
        self.age = age
        Student.num_student = Student.num_student + 1
'''these name and age instance variable
    instance variables present inside constructor'''

student1 = Student("varum",23)
student2 = Student("sandy", 25)
student3 = Student("arun",33)
student4 = Student("scott", 44)
student5 = Student("alice", 32)

# print(student1.name)
# print(student1.age)
# # print(Student.student_year)
# print(student1.student_year)
# print("-----------------")
#
# print(student2.name)
# print(student2.age)
# print(student2.student_year)

# print(Student.num_student)

print(f"My graduating of {Student.student_year} have {Student.num_student}")
print(student1.name)
print(student2.name)
print(student3.name)
print(student4.name)
print(student5.name)