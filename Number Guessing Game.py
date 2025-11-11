import random

secret_number = random.randint(10, 30)
guess = ""
attempts = 0

while guess != secret_number:
    try:
        guess =int(input("Guess a number between 10 and 30: "))
        attempts += 1
        if guess > secret_number:
            print("Too High")
        elif guess < secret_number:
            print("Too low")
        else:
            print(f"Correct, you attempted {attempts} Times")
    except ValueError: 
        print("Enter a Valid number")



    
   