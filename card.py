def get_value(kartu):
    rank = kartu[1]
    if rank in ("J", "Q", "K"):
        return 10
    elif rank == "A":
        return 11
    else:
        return int(rank)

def to_string(kartu):
    return f"{kartu[1]} of {kartu[0]}"