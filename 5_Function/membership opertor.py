# membership operator = used to check whether a value or variable is found in a sequence
#                         (string, tuple, list, set, dictionary)
#                          1) in    2) not in

'''                                 STRING '''
# word = "ORANGE"
#
# letter = input("Guess a letter in the sequence:")

''' IN '''

# if letter in word:
#     print(f"Yes, There is a {letter}")
# else:
#     print(f"{letter} is not found")

''' NOT IN '''

# if letter not in word:
#     print(f"{letter} is not found")
# else:
#     print(f"Yes, There is a {letter}")
# ---------------------------------------------
'''                                     SET{}                                                   '''

# students = {"bharath", "sandy", "harish"}
#
# student = input("Enter student name:")

'''IN'''

# if student in students:
#     print(f"{student} is present")
# else:
#     print(f"{student} is absent")

'''NOT IN'''

# if student not in students:
#     print(f"{student} is absent")
# else:
#     print(f"{student} is present")


'''                                         DICTIONARY '''

# grades = {"bharath":"A",
#           "sandy":"B",
#           "harish":"C",
#           "prabu":"D"}
#
# student = input("Enter student name:")

# if student in grades:
#     print(f"{student} is grade {grades[student]}")
# else:
#     print(f"{student} was not found")

# if student not in grades:
#     print(f"{student} was not found")
# else:
#     print(f"{student} is grade {grades[student]}")



email = "bharath@gamil.com"

if "@" in email and "," in email:
    print("valid email")
else:
    print("email is invalid")