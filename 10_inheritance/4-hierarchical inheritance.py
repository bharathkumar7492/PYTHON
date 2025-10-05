# hierarchical inheritance = a super class getting inherit by more than one subclass
#                            A(C) , B(C)

# class Water:
#     def __init__(self,name):
#         self.name = name
#     def drink(self):
#         print(f"{self.name} is drinking the water")
#
# class Lion(Water):
#     def sleep(self):
#         print(f"{self.name} is sleeping")
#
# class Tiger(Water):
#     def hunt(self):
#         print(f"{self.name} is hunting")
#
# lion = Lion("mufasa")
# tiger = Tiger("scar")
#
# lion.sleep()
# lion.drink()
#
# tiger.hunt()
# tiger.drink()

# ==================================================================================================


class Father:
    def house(self):
        print("3BHK house")

class Son(Father):
    def bike(self):
        print("KTM bike")

class Daughter(Father):
    def scooty(self):
        print("Activa scooty")

father = Father()
son = Son()
daughter = Daughter()

son.bike()
son.house()

daughter.scooty()
daughter.house()

father.house()
