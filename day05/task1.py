import random

def get_guess():
    """takes a number guess from the user"""
    guess = int(input("Guess the number: "))
    return guess

def check_guess(guess, ran_num, attempt):
    """checks if the guessed number is greater than or smaller than or equal to the randomly generated number"""
    if guess > ran_num:
        print("Too high")
        return False
    elif guess < ran_num:
        print("Too low")
        return False
    else:
        print(f"Congrats! You have guessed the number in {attempt} chances")
        return True
            
def play_game():
    """starts the game and gives the user only 5 chances"""
    ran_num = random.randint(1,20)
    attempt = 0

    while attempt < 5:
        try:
            guess = get_guess()
            attempt += 1
            con = check_guess(guess, ran_num, attempt)
            if con: break
        except ValueError:
            print("only numbers are allowed")

play_game()
