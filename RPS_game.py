# RPS_game.py

import random

def play(player1, player2, num_games, verbose=False):
    player1_wins = 0
    player2_wins = 0

    player1_prev_play = ""
    player2_prev_play = ""

    for i in range(num_games):
        player1_move = player1(player2_prev_play)
        player2_move = player2(player1_prev_play)

        if verbose:
            print(f"Game {i+1}:")
            print(f"    Player 1: {player1_move} | Player 2: {player2_move}")

        if player1_move == player2_move:
            if verbose:
                print("    Tie!\n")
        elif beats(player1_move, player2_move):
            player1_wins += 1
            if verbose:
                print("    Player 1 wins!\n")
        else:
            player2_wins += 1
            if verbose:
                print("    Player 2 wins!\n")

        player1_prev_play = player1_move
        player2_prev_play = player2_move

    return (player1_wins, player2_wins)


def beats(one, two):
    return (
        (one == "R" and two == "S")
        or (one == "S" and two == "P")
        or (one == "P" and two == "R")
    )


# Built-in bots

def quincy(prev_play, counter=[0]):
    # Quincy follows a repeating pattern
    choices = ["R", "P", "S", "R", "P"]
    counter[0] += 1
    return choices[counter[0] % len(choices)]


def abbey(prev_play, counter=[0]):
    # Abbey uses a simple reactive strategy
    counter[0] += 1
    if prev_play == "":
        return "R"
    if prev_play == "R":
        return "P"
    if prev_play == "P":
        return "S"
    if prev_play == "S":
        return "R"


def kris(prev_play, counter=[0]):
    # Kris tries to mirror your last move
    if prev_play == "":
        return "S"
    return prev_play


def mrugesh(prev_play, opponent_history=[]):
    # Mrugesh predicts based on opponent's most frequent move
    if prev_play != "":
        opponent_history.append(prev_play)
    if len(opponent_history) == 0:
        return "S"
    most_frequent = max(set(opponent_history), key=opponent_history.count)
    counter = {"R": "P", "P": "S", "S": "R"}
    return counter[most_frequent]
