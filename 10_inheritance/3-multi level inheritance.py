# multi level inheritance =



# class Animal:
#
#     def __init__(self,name):
#         self.name = name
#     def eat(self):
#         print(f"{self.name} is eating")
#     def sleep(self):
#         print(f"{self.name} is sleeping")
#
# class Prey(Animal):
#
#     def flee(self):
#         print(f"{self.name} is fleeing")
#
# class Predator(Animal):
#
#     def hunt(self):
#         print(f"{self.name} is hunting")
#
# class Rabbit(Prey):
#     pass
#
# class Hawk(Predator):
#     pass
#
# class Fish(Prey, Predator):
#     pass
#
# rabbit = Rabbit("sonic")
# hawk = Hawk("spike")
# fish = Fish("nemo")

# rabbit.flee()
# rabbit.eat()
# rabbit.sleep()

# hawk.hunt()
# hawk.eat()
# hawk.sleep()

# fish.flee()
# fish.hunt()
# fish.eat()
# fish.sleep()

''' Here (rabbit,hawk,fish)child object & (Prey, Predator)parent object & (Animal)grand parent
        here also lexical scoping in js '''

# =====================================================================================================

class Grandfather:
    def land(self):
        print("10 acres of land")

class Father(Grandfather):
    def house(self):
        print("2 own houses")

    def car(self):
        print("Audi car")

class Son(Father):
    def bike(self):
        print("KTM 250 bike")

grandpa = Grandfather()
father = Father()
son = Son()

print("--grandpa--")
grandpa.land()

print("--father--")

father.house()
father.land()
father.car()

print("--son--")

son.bike()
son.house()
son.car()
son.land()


