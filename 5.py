import random

def play_game():
    choices = ['snake', 'water', 'gun']
    computer_choice = random.choice(choices)

    print("Let's play Snake, Water, Gun!")
    user_choice = input("Enter your choice (snake, water, or gun): ").lower()

    while user_choice not in choices:
        print("Invalid choice. Please choose from snake, water, or gun.")
        user_choice = input("Enter your choice (snake, water, or gun): ").lower()

    print(f"You chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")

    if user_choice == computer_choice:
        print("It's a tie!")
    elif (
        (user_choice == 'snake' and computer_choice == 'water') or
        (user_choice == 'water' and computer_choice == 'gun') or
        (user_choice == 'gun' and computer_choice == 'snake')
    ):
        print("You win!")
    else:
        print("Computer wins!")

# Call the game function to play
play_game()
