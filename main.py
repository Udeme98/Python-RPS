import random

def get_choice():
    player_choice=input("Enter your choice (rock, paper, scissors): ") # get user input for player's choice
    options=["rock", "paper", "scissors"]
    computer_choice=random.choice(options) # randomly select computer's choice from the options list
    choices={"player": player_choice, "computer": computer_choice}
    return choices

def check_win(player, computer):
    print(f"Player choice: {player}, Computer choice: {computer}")
    if player == computer:
        return "it's a tie!"

    elif player == "rock":
        if computer == "scissors":
            return "you win!"
        else:
            return "you lose!"

    elif player == "paper":
        if computer == "rock":
            return "you win!"
        else:
            return "you lose!"

    elif player == "scissors":
        if computer == "paper":
            return "you win!"
        else:
            return "you lose!"

choices = get_choice()
result = check_win(choices["player"], choices["computer"])
print(result)


# lists - store multiple items in a single variable
#food = ["pizza", "carrots", "eggs"]
#dinner = random.choice(food) # randomly select an item from the food list
#print("Tonight's dinner is:", dinner)