# main.py

from RPS_game import play, quincy, abbey, kris, mrugesh
from RPS import player

# Play matches
print("Quincy:", play(player, quincy, 1000))
print("Abbey:", play(player, abbey, 1000))
print("Kris:", play(player, kris, 1000))
print("Mrugesh:", play(player, mrugesh, 1000))

# Uncomment the next line to run FCC unit tests automatically
# import test_module
