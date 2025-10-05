from operator import truediv

#                         >>> Shopping card program <<<

foods = []
price = []

while True:
    foodList = input("Enter your food to buy (q for Quit):")

    if foodList.lower() == "q":
        break
    else:
        priceList = float(input(f"Enter the price of a{foodList} : Rs"))
        foods.append(foodList)
        price.append(priceList)

print("-"*10 + " YOUR CART " + "-"*10)

for i in foods:
    print(i,end=" ")

total = 0

for j in price:
    total = total + j

print()
print("-"*25)

print(f"Your total price is Rs:{total}")




