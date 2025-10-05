# object = A "bundle" of related attributes(variables) and methods (functions)
#          ex: phone,cup,book,car
#          You need a "class" to create many objects.

# class = (bluprint) used to design the structure and layout of an object
#
# class Car:

#     def __init__(self,model,year, color, for_sale):
#         self.model = model
#         self.year = year
#         self.color = color
#         self.for_sale = for_sale

'''     this 5 line called constructor👆🏻'''

# car1 = Car("Mustag",1999,"red",False)
# car2 = Car("Aadi",2010, "blue", True)
# car3 = Car("GT4",2025,"black",False)

'''                     Access                                          '''

# print(car1.model)
# print(car1.year)
# print(car1.color)
# print(car1.for_sale)
#
# print("------------------")
#
# print(car2.model)
# print(car2.year)
# print(car2.color)
# print(car2.for_sale)
#
# print("--------------------")
#
# print(car3.model)
# print(car3.year)
# print(car3.color)
# print(car3.for_sale)


'''                 >> Access function <<                           '''

class Car:
    def __init__(self,model,year, color, for_sale):
        self.model = model
        self.year = year
        self.color = color
        self.for_sale = for_sale

    def drive(self):
        print(f"You drive the {self.color} color {self.model}")

    def stop(self):
        print(f"You stop the {self.color} color {self.model}")

    def describe(self):
        print(f"{self.model} {self.color} {self.year} {self.for_sale}")

car1 = Car("Mustag",1999,"red",False)
car2 = Car("Aadi",2010, "blue", True)
car3 = Car("GT4",2025,"black",False)

'''access function'''

car1.drive()
car1.stop()
car1.describe()

print("-------------------------")

car2.drive()
car2.stop()
car2.describe()

print("-------------------------")

car3.drive()
car3.stop()
car3.describe()
