import random

random_num = random.randint(1, 10)

print("Welcome to the guess game...!")

while True:
    num = int(input("Enter your number: "))
    if num < random_num:
        print("It's too low number. Try again")
    elif num > random_num:
        print("It's too high number. Try again")
    else:
        print(f"Congress. You guess the right number")
        break