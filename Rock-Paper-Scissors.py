
import random

CHOICES = ["rock", "paper", "scissors"]

def get_winner(user, computer):
    if user == computer:
        return "tie"

    if (
        (user == "rock" and computer == "scissors") or
        (user == "paper" and computer == "rock") or
        (user == "scissors" and computer == "paper")
    ):
        return "user"

    return "computer"


def play_game():
    user_score = 0
    computer_score = 0

    print("\n ROCK PAPER SCISSORS GAME ")
    print(" !! Enter rock, paper or scissors !!")
    print("Type 'exit' to quit\n")

    while True:
        user = input("Your choice: ").strip().lower()

        if user == "exit":
            break

        if user not in CHOICES:
            print("Invalid choice! Try again.")
            continue

        computer = random.choice(CHOICES)

        print("Computer : ",computer)

        winner = get_winner(user,computer)

        if winner == "tie":
            print("It's a tie!")
        elif winner == "user":
            print("You win!")
            user_score += 1
        else:
            print("Computer wins!")
            computer_score += 1

        print(f"Score: You {user_score} - {computer_score} Computer")
        print("-" * 35)

    print("\nFINAL SCORE")
    print(f"You: {user_score}")
    print(f"Computer: {computer_score}")
    print("Thanks for playing!")


if __name__ == "__main__":
    play_game()
