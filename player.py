# Fungsi untuk membuat pemain baru dengan nama dan saldo awal
def buat_player(name, balance=1000):
    pemain : dict = {"name": name, "balance": balance, "bet": 0, "hand": []}
    return pemain

# Fungsi untuk memasang taruhan, mengembalikan
def place_bet(pemain, amount):
    if amount <= 0:
        return False, "Taruhan harus lebih dari 0"
    elif amount > pemain["balance"]:
        return False, "Taruhan melebihi saldo"
    else:
        pemain["bet"] = amount
        return True, "Taruhan berhasil dipasang"

# Fungsi jika pemain menang: saldo bertambah sebesar taruhan
def win(pemain):
    pemain["balance"] += pemain["bet"]
    pemain["bet"] = 0

# Fungsi jika pemain kalah: saldo berkurang sebesar taruhan
def lose(pemain):
    pemain["balance"] -= pemain["bet"]
    pemain["bet"] = 0

# Fungsi jika seri: saldo tidak berkurang sama sekali
def push(pemain):
    pemain["bet"] = 0

# Fungsi untuk memilih "hit" atau "stand" dari input pemain
def decide(pemain):
    pilihan_sah : tuple = ("h", "H", "s", "S")
    pilihan = input("Pilihan Anda h=hit/s=stand? : ")
    while pilihan not in pilihan_sah:
        print("Pilihan tidak valid, ketik h atau s")
        pilihan = input("Pilihan Anda h=hit/s=stand? : ")
    if pilihan == "h" or pilihan == "H":
        return "hit"
    else:
        return "stand"