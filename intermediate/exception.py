# exception = an event that interrupts the flow of a program


# 1 / 0 # ZeroDivisionError: division by zero

# number = int(input("inter a number"))
# print(1 / number) # the user can type anything we must handle it.

try:
    number = int(input("inter a number: "))
    print(1 / number)
except ZeroDivisionError:
    print("You can't divide by zero IDIOT!")
except ValueError:
    print("Only numbers, please!")
except Exception: # Generic exception 
    print("Something went wrong")
finally: # what you gonna do when the code finish, for example, you are opening and writing a file at the try block then you finally close it
    print("Do some cleanup here")
