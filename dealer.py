import hand
from player import buat_player


def buat_dealer():
    return buat_player("Dealer", 0)

def decide(bandar):
    if hand.get_value(bandar["hand"]) < 17:
        return "hit"
    else:
        return "stand"
    