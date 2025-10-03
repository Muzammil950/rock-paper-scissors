
import random

def play():
    user = input("Choose Rock, Paper or Scissors: ").lower()
    choices = ["rock", "paper", "scissors"]
    computer = random.choice(choices)

    print(f"\nYou chose: {user}")
    print(f"Computer chose: {computer}")

    if user not in choices:
        return "Invalid choice! Please choose Rock, Paper or Scissors."

    if user == computer:
        return "It's a tie!"
    
    # Game rules
    if (user == "rock" and computer == "scissors") or \
       (user == "scissors" and computer == "paper") or \
       (user == "paper" and computer == "rock"):
        return "You win!"
    else:
        return "You lose!"

# Run the game
print(play())
