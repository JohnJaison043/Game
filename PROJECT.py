import random

CHOICES = ["rock", "paper", "scissors"]

def get_computer_choice():
    return random.choice(CHOICES)

def decide_winner(player, comp):
    if player == comp:
        return "tie"
    # rock beats scissors, scissors beats paper, paper beats rock
    if (player == "rock" and comp == "scissors") or \
       (player == "scissors" and comp == "paper") or \
       (player == "paper" and comp == "rock"):
        return "player"
    return "computer"

def normalize_input(s):
    return s.strip().lower()

def main():
    print("Rock, Paper, Scissors — Console Edition")
    print("Enter 'rock', 'paper', or 'scissors'. Enter 'quit' to exit.")
    player_score = 0
    comp_score = 0
    rounds = 0

    while True:
        player = normalize_input(input("\nYour choice: "))
        if player in ("quit", "exit"):
            print("Exiting game. Thanks for playing!")
            break
        if player not in CHOICES:
            print("Invalid choice. Please type rock, paper, or scissors.")
            continue

        comp = get_computer_choice()
        result = decide_winner(player, comp)
        rounds += 1

        print(f"You chose: {player}")
        print(f"Computer chose: {comp}")

        if result == "tie":
            print("Result: It's a tie!")
        elif result == "player":
            print("Result: You win this round!")
            player_score += 1
        else:
            print("Result: Computer wins this round.")
            comp_score += 1

        print(f"Score -> You: {player_score} | Computer: {comp_score} | Rounds: {rounds}")

    # Final scoreboard
    print("\nFinal Scoreboard")
    print(f"You: {player_score} | Computer: {comp_score} | Rounds played: {rounds}")
    if player_score > comp_score:
        print("Overall: You won the game. Congratulations!")
    elif player_score < comp_score:
        print("Overall: Computer won. Better luck next time.")
    else:
        print("Overall: It's a tie!")

if __name__ == "__main__":
    main()
