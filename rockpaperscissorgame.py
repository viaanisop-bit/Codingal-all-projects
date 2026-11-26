import random 
while True:
    user_action = input("enter a choice(rock, paper, scissors): ")
    possible_action = ["rock", "paper", "scissors"]
    computer_action = random.choice(possible_action)
    print(f"\n You choose {user_action}, computer choose{computer_action}.\n")
    if user_action == computer_action:
        print(f"both players selected {user_action}. Its a tie")
    elif user_action == "rock":
        if computer_action == "scissors":
            print("rock smashes scissors , you win!!!!!")
        else:
            print("paper covers rock!!, you lose.")
    elif user_action == "paper":
            if computer_action == "scissors":
                print("scissors cut paper, you lose!!!!")
            else:
                print("scissors cut paper.you win!!!!!!")
    elif user_action == "rock":
            if computer_action == "scissors":
                print("rock smashes scissors , you win!!!!!")
            else:
                print("paper covers rock!!, you lose.")