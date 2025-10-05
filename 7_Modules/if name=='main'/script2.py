from script1 import *

def fav_drink(drink):
    print(f"your favorite drink is{drink}")

def main():
    print("this is script 2")
    fav_Food("biriyani")
    fav_drink("sprite")
    print("Bye bye..")

''' from script 2 we can use the whatever function in script 1'''

if __name__ == '__main__':
    main()