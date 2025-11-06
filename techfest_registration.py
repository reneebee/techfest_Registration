print("Welcome to SMIT TechFest!")
print("Event organized by Renee Bersamin of APPDAET BTCS2")

try:
    num_participants = int(input("How many participants will register? "))
except ValueError:
    print("Invalid input. Please enter a number.")
    exit()

if num_participants <= 0:
    print("Invalid number of participants.")
    exit()

participants = []   # list to hold participant data for later tasks
