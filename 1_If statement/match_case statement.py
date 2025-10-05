# Match_case statement (switch) = An alternative to using many 'elif' statement,
#                                Execute some code if a value matches a 'case'
#                                Benefits: clear and syntax is more readable & it is a new feature added in python 3

'''elif state'''

# def day_of_week(day):
#     if day == 1:
#         return "Sunday"
#     elif day == 2:
#         return "Monday"
#     elif day == 3:
#         return "Tuesday"
#     elif day == 4:
#         return "Wednesday"
#     elif day == 5:
#         return "Thursday"
#     elif day == 6:
#         return "Friday"
#     elif day == 7:
#         return "Saturday"
#     else:
#         return "Invalid day entered..."
#
# print(day_of_week())


'''         >>> match-case <<<              '''

def day_of_week(day):
    match day:
        case 1:
            return "Sunday"
        case 2:
            return "Monday"
        case 3:
            return "Tuesday"
        case 4:
            return "Wednesday"
        case 5:
            return "Thursday"
        case 6:
            return "Friday"
        case 7:
            return "Saturday"
        case _:
            return "Invalid day entered..."

''' here we use "case _" instead of "else state" '''

print(day_of_week(4))

