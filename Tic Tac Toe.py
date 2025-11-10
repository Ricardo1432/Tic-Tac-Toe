import random

def winner(sym):
    if sym.upper() == "X":
        print("computer wins")
    else:
        print("Player wins")

def game_move(game_postions):
    global game_round
    valid = ""

    for i in game_postions:
        if i != "X" and i != "O":
            valid += i

    if game_round % 2 == 0:
        x = random.choice(valid)
        index = game_postions.index(x)
        game_postions[index] = "X"
        game_round += 1
        return game_postions

    else:
        o = player_move()
        index = game_postions.index(o)
        game_postions[index] = "O"
        game_round += 1
        return game_postions


def game_verdict(list):
    if game_round == 9:
        print("GAME OVER")
        print("TIE")
        return True

    for i in range(0,7,3):
        if list[i] == list[i+1] and list[i+1] == list[i+2]:
            print("GAME OVER")
            winner(list[i])
            return True

    for i in range(0,3):
        if list[i] == list[i+3] and list[i+3] == list[i+6]:
            print("GAME OVER")
            winner(list[i])
            return True

    if list[0] == list[4] and list[4] == list[8]:
        print("GAME OVERY")
        winner(list[0])
        return True

    if list[2] == list[4] and list[4] == list[6]:
        print("GAME OVERY")
        winner(list[2])
        return True

def print_game(list):
    for i in range(0, (len(list)-1) , 3 ):
        print(("+" + "-" *7) * 3 , end="+\n")
        print(("|" + " " * 7) * 3, end="|\n")
        for k in range(3):
            print(("|" + " " * 3 + list[i+k] + " " * 3 ), end="")
        print("|\n", end="")
        print(("|" + " " * 7) * 3, end="|\n")
    else:
        print(("+" + "-" * 7) * 3, end="+\n")

def player_move():
    move = ""
    while not(move in game_postions) or move.lower() == "x" or move.lower() == "o":
        move = input("Enter your move: ")
    return move

game_postions = ["1","2","3","4","X","6","7","8","9"]
game_round = 1
print("TICTACTOE")
while True:
    print_game(game_postions)
    if game_verdict(game_postions) is True:
        break
    game_postion = game_move(game_postions)
    if game_verdict(game_postions) is True:
        break
    game_postion = game_move(game_postions)






