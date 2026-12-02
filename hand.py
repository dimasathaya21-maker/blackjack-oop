import card


def add_card(tangan, kartu):
    tangan.append(kartu)

def get_value(tangan):
    total : int = 0
    jumlah_ace : int = 0
    for kartu in tangan:
        total += card.get_value(kartu)
        if kartu[1] == "A":
            jumlah_ace += 1
    while total > 21 and jumlah_ace > 0:
        total -= 10
        jumlah_ace -= 1
    return total

def is_blackjack(tangan):
    return len(tangan) == 2 and get_value(tangan) == 21

def is_bust(tangan):
    return get_value(tangan) > 21

def clear(tangan):
    tangan.clear()

def to_string(tangan):
    teks : str = ""
    for i in range(len(tangan)):
        if i > 0:
            teks = teks + ", "
        teks = teks + card.to_string(tangan[i])
    return f"{teks} (total : {get_value(tangan)})"