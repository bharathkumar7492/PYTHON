# Multithreading = Used to perform multiple tasks concurrently (multitasking)
#                  Good for input/output tasks like reading files or fetching data from APIs
#                  threading.Thread(target = my_function)


import threading
import time



def walk_dog(first, last):
    time.sleep(8)
    print(f"You finish walking {first} {last}..")

def takeout_trash():
    time.sleep(2)
    print("You take out the trash..")

def get_mail():
    time.sleep(6)
    print("You get the mail..")

# thread1 = threading.Thread(target=walk_dog,args=("Scooby"))   # interpreted as a string enclosed in parentheses
# thread1.start()                                            #if i don't use "," it will take each letter as separate arguments So use ","
                                                        #TypeError: walk_dog() takes 1 positional argument but 6 were given

thread1 = threading.Thread(target=walk_dog,args=("Scooby","Doo"))
thread1.start()

thread2 = threading.Thread(target=takeout_trash)
thread2.start()

thread3 = threading.Thread(target=get_mail)
thread3.start()

thread1.join()                          # join() - helps to execute at same time & step by step printing statement
thread2.join()
thread3.join()

print("All threads are complete!")