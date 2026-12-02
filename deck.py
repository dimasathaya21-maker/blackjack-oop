from random import randint

SUITS = ("Hearts", "Diamonds", "Clubs", "Spades")
RANKS = ("2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A")

def reset():
    dek : list = []
    for suit in SUITS:
        for rank in RANKS:
            dek.append((suit, rank))
    return dek


def shuffle(dek):
    for i in range(len(dek) - 1, 0, -1):
        j = randint(0, i)
        sementara = dek[i]
        dek[i] = dek[j]
        dek[j] = sementara

def deal(dek):
    if len(dek) == 0:
        dek.extend(reset())
        shuffle(dek)
    return dek.pop()