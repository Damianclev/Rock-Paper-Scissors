import random

options = ("rock", "paper", "scissors")
wins = 0
losses = 0
running = True

def determine_winner(player, computer):
  if player == computer:
    return "tie"
  elif player == "rock" and computer == "scissors":
    return "user"
  elif player == "paper" and computer == "rock":
    return "user"
  elif player == "scissors" and computer == "paper":
    return "user"
  else:
    return "computer"

if __name__ == "__main__":
  # Test all nine possible combinations
  assert determine_winner("rock", "rock") == "tie"
  assert determine_winner("rock", "paper") == "computer"
  assert determine_winner("rock", "scissors") == "user"

  assert determine_winner("paper", "rock") == "user"
  assert determine_winner("paper", "paper") == "tie"
  assert determine_winner("paper", "scissors") == "computer"

  assert determine_winner("scissors", "rock") == "computer"
  assert determine_winner("scissors", "paper") == "user"
  assert determine_winner("scissors", "scissors") == "tie"

  print("All nine tests passed!")

  while running:
    computer = random.choice(options)
    player = input("Pick a choice! (rock, paper, or scissors) ")

    print (f"Player {player}")
    print (f"Computer {computer}")

    winner = determine_winner(player, computer)

    if winner == "tie":
      print ("It's a tie!")
    elif winner == "user":
      print ("You win!")
      wins += 1
    else:
      print ("You lose!")
      losses += 1

    print (f"You {wins} - Computer {losses} ")
    play_again = input("Play again? (y/n) ")
    if not play_again == ("y"):
      running = False

  print ("Thanks for playing!")
