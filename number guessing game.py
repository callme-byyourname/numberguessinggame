# number guessing game

import random

print("Welcome to Number Guessing Game!")

# allows replay
while True:
    # ask player name
    player_name = input("\nEnter your name: ")

    # step 2: Choose difficulty level
    print("\nChoose level: ")
    print("1. Easy (1 - 20)")
    print("2. Medium (1 - 50)")
    print("3. Hard (1 - 100)")

    # get level safely
    while True:
        try:
            choice = int(input("\nEnter 1, 2 or 3: "))
            if choice in [1, 2, 3]:
                break
            else:
                print("Please enter 1, 2, or 3")
        except ValueError:
            print("Please enter a valid number")

    # set difficulty range
    if choice == 1:
        level = "Easy"
        max_num = 20
    elif choice == 2:
        level = "Medium"
        max_num = 50
    else:
        level = "Hard"
        max_num = 100

    print(f"\nYou choose {level} mode")
    print(f"Your guess is between 1 and {max_num}")

    # generate random number
    secret_number = random.randint(1, max_num)
    attempts = 0

    print(f"\nOkay {player_name}! Guess a number between 1 and {max_num}.")

    # game loop
    while True:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        attempts += 1

        if guess < secret_number:
            print("Your guess is lower than the secret number.")
        elif guess > secret_number:
            print("Your guess is higher than the secret number.")
        else:
            print(f"\nCorrect! The number was {secret_number}.")
            print(f"You guessed in {attempts} attempts.")
            break

    # ask if player wants to play again
    play_again = input("\nDo you want to play again? (yes/ no): ").lower()
    if play_again != "yes":
        print("\nThank you for playing! Goodbye.")
        break