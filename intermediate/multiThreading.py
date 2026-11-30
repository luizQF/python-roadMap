# Multi Threading = Used to perform multiple tasks concurrently (multitasking)
# Good for I/O bound tasks like reading files or fetching data from APIs
# threading.Thread(target=my_function)

import threading
import time
def walk_dog(first):
    time.sleep(10)
    print(f"You finish walking the dog {first}")

def doing_fetch():
    time.sleep(4)
    print("data found")

def pressing_q_key():
    time.sleep(1)
    print("key q pressed")

# walk_dog()
# doing_fetch() # this function will execute only if the first function is finished (without multithreading)
# pressing_q_key() # same rule here

# these functions are inside our main Thread, the python program.
# Calling them like that executes them synch (one after another)

# With Threading:
# They're going to be executed "at the same time", the first task finished is going to be the first printed.

chore1 = threading.Thread(target=walk_dog, args=("Scooby",)) # you can pass tupples as arguments into a function 
chore1.start()

chore2 = threading.Thread(target=doing_fetch)
chore2.start()

chore3 = threading.Thread(target=pressing_q_key)
chore3.start()

# We'll wait these chores finish before continuing with the rest of the program.
chore1.join()
chore2.join()
chore3.join()
print("all chores are done") # this is going to be printed first than others without a join method.