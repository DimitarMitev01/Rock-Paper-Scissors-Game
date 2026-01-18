import random
win_count = 0
loss_count = 0
computers_move_str = ""
while True:
    play_again = False
    rock = "r"
    paper = "p"
    scissors = "s"
    computers_move = random.randint(1,3)
    players_move = ""
    result = ""
    if computers_move == 1:
        computers_move = rock
        computers_move_str = "rock"
    elif computers_move == 2:
        computers_move = paper
        computers_move_str = "paper"
    elif computers_move == 3:
        computers_move = scissors
        computers_move_str = "scissors"
    move = input("Choose your move. [r]ock, [p]aper or [s]cissors: ")
    if move == "r":
        players_move = rock
    elif move == "p":
        players_move = paper
    elif move == "s":
        players_move = scissors
    else:
        raise SystemExit("Invalid input. Try again...")
    if players_move == computers_move:
        result = "Draw"
    elif (players_move == rock and computers_move == paper) or\
            (players_move == scissors and computers_move == rock) or\
            (players_move == paper and computers_move == scissors):
        result = "You loose!"
        loss_count += 1
    elif (players_move == rock and computers_move == scissors) or\
            (players_move == scissors and computers_move == paper) or\
            (players_move == paper and computers_move == rock):
        result = "You win!"
        win_count += 1
    current_score = f"Current score is: {win_count} wins and {loss_count} losses against the computer"

    print(result)
    print(f"The computer chose: {computers_move_str}")
    print(current_score)
    print("Would like to play again? [yes/no]")
    while True:
        again = input()
        if again == "yes":
            print("Let's play!")
            play_again = True
            break
        elif again == "no":
            print("Thank you for playing!")
            break
        else:
            print("Please enter a valid input.")
            continue
    if play_again:
        continue
    else:
        break


