import random

def number_guessing_game():
    print("Welcome to the Number Guessing Game!")
    
    # Difficulty settings
    difficulty = input("Choose level (1=Easy, 2=Medium, 3=Hard): ")
    
    if difficulty == "1":
        max_num = 50
        attempts = 15
        print("Easy: Guess 1-50, 15 attempts")
    elif difficulty == "2":
        max_num = 100
        attempts = 10
        print("Medium: Guess 1-100, 10 attempts")
    else:
        max_num = 100
        attempts = 5
        print("Hard: Guess 1-100, 5 attempts")
    
    secret = random.randint(1, max_num)
    guess_count = 0
    
    while guess_count < attempts:
        try:
            guess = int(input("Your guess: "))
            guess_count += 1
            
            if guess < secret:
                print("Too low!")
            elif guess > secret:
                print("Too high!")
            else:
                print(f"🎉 Correct! You won in {guess_count} guesses!")
                return
            
            print(f"Attempts left: {attempts - guess_count}")
            
        except:
            print("Please enter a number!")
    
    print(f"Game over! The number was {secret}")

# Start the game
number_guessing_game()