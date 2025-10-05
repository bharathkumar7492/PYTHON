# multiple inheritance = sub class inherit properties from more than one parent class
#                       ex: C(A,B) 'C can access properties from A,B)

# class Prey:
#     def flee(self):
#         print("this animal is fleeing")
# class Predator:
#     def hunt(self):
#         print("this animal is hunting")
# class Rabbit(Prey):
#     pass
# class Hawk(Predator):
#     pass
# class Fish(Prey,Predator):
#     pass
#
# rabbit = Rabbit()
# hawk = Hawk()
# fish = Fish()
#
# rabbit.flee()
# # rabbit.hunt()
# # AttributeError: 'Rabbit' object has no attribute 'hunt'/ Bcaz Here rabbit can't inherit from hunt()
#
# hawk.hunt()
# # hawk.flee()
# # AttributeError: 'Hawk' object has no attribute 'flee' / Bcaz Here hawk can't inherit from flee()
#
# fish.flee()
# fish.hunt()
# # but here fish can inherit from flee(), hunt() / this is multiple inheritance

'''----------------------------------------------------------------------------------------------'''

class Father:
    def house(self):
        print(" 50 acre of  houses ")
class Mother:
    def gold(self):
        print(" 5kg of gold")
class Son(Father,Mother):
    def bike(self):
        print("KTM 250")

'''Here father & mother class are can't inherit from others bcaz don't have a attributes
    But son can'''

son = Son()
father = Father()
mother = Mother()

# father.gold()
#AttributeError: 'Father' object has no attribute 'gold'

# mother.house()
# AttributeError: 'Mother' object has no attribute 'house'

son.house()
son.gold()
son.bike()