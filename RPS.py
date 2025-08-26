# RPS.py

import random

def player(prev_play, opponent_history=[]):
    # Track opponent moves
    if prev_play != "":
        opponent_history.append(prev_play)

    # If not enough history, play random
    if len(opponent_history) < 5:
        return random.choice(["R", "P", "S"])

    # Build a frequency dictionary of opponent patterns
    n = 3  # length of sequence to check
    recent_moves = "".join(opponent_history[-n:])

    # Collect possible next moves after this sequence
    sequences = {}
    for i in range(len(opponent_history) - n):
        seq = "".join(opponent_history[i:i+n])
        next_move = opponent_history[i+n]
        if seq == recent_moves:
            sequences[next_move] = sequences.get(next_move, 0) + 1

    # Predict the most likely opponent next move
    if sequences:
        prediction = max(sequences, key=sequences.get)
    else:
        prediction = random.choice(["R", "P", "S"])

    # Define counter moves
    counter = {"R": "P", "P": "S", "S": "R"}
    return counter[prediction]
