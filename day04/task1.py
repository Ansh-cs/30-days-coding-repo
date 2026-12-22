import random

ran_num = random.randint(1,20)
guess = None
attempt = 0

while attempt < 5:
    try:
        guess = int(input("Guess the number: "))
        attempt += 1
        if guess > ran_num:
            print("Too high")
        elif guess < ran_num:
            print("Too low")
        else:
            print(f"Congrats! You have guessed the number in {attempt} chances")
            break
    except ValueError:
        print("only numbers are allowed")