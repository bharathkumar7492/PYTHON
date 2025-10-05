
#                   >>> Concession stand program <<<

menu ={"dosa": 20,
       "masal dosa": 30,
       "idly": 10,
       "chapati": 20,
       "poori": 15,
       "pongal": 30,
       "vada": 10,
       "tea": 10,
       "coffee": 15,
       "milk": 10
       }

cart = []
total = 0


print("---------  MENU  ---------")
for keys, values in menu.items():
    print(f"{keys:10}:{values:02} rs")
print("---------------------------")

while True:
       food = input("Enter your food (q to quit): ").lower()
       if food == "q":
              break
       elif menu.get(food) is not None:
              cart.append(food)

print("-"*8+" YOUR CART "+"-"*8)
for food in cart:
       total = total + menu.get(food)
       print(total, end=" ")

print()
print(f"total is Rs.{total}:2f")