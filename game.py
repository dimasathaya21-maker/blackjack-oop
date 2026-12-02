# Alur permainan blackjack
import os
import deck
import hand
import player
import dealer

def bersihkan_layar():
    os.system('cls')

def minta_taruhan(pemain):
    valid : bool = False
    while not valid:
        try:
            jumlah : int = int(input(f"Masukkan taruhan (saldo Rp {pemain['balance']:,}) : Rp "))
            valid, pesan = player.place_bet(pemain, jumlah)
            if not valid:
                print("Taruhan tidak valid :", pesan)
        except ValueError:
            print("Taruhan harus berupa angka bulat!")


def bagi_kartu_awal(dek, pemain, bandar):
    dek.clear()
    dek.extend(deck.reset())
    deck.shuffle(dek)
    hand.clear(pemain["hand"])
    hand.clear(bandar["hand"])
    for i in range(2):
        hand.add_card(pemain["hand"], deck.deal(dek))
        hand.add_card(bandar["hand"], deck.deal(dek))

def giliran_pemain(dek, pemain):
    selesai : bool = False
    while not selesai and not hand.is_bust(pemain["hand"]):
        print(f"\nKartu {pemain['name']}\t: {hand.to_string(pemain['hand'])}")
        keputusan = player.decide(pemain)
        match keputusan:
            case "hit":
                hand.add_card(pemain["hand"], deck.deal(dek))
            case _:
                selesai = True

def giliran_dealer(dek, bandar):
    while not hand.is_bust(bandar["hand"]) and dealer.decide(bandar) == "hit":
        kartu = deck.deal(dek)
        hand.add_card(bandar["hand"], kartu)
        print("Dealer mengambil kartu :", kartu[1], "of", kartu[0])

def tentukan_pemenang(pemain, bandar):
    tangan_pemain = pemain["hand"]
    tangan_dealer = bandar["hand"]
    print(f"\nKartu {pemain['name']}\t: {hand.to_string(tangan_pemain)}")
    print(f"Kartu Dealer\t: {hand.to_string(tangan_dealer)}")

    if hand.is_bust(tangan_pemain):
        print("Anda bust, Anda kalah!")
        player.lose(pemain)
    elif hand.is_bust(tangan_dealer):
        print("Dealer bust, Anda menang!")
        player.win(pemain)
    elif hand.is_blackjack(tangan_pemain) and not hand.is_blackjack(tangan_dealer):
        print("Blackjack, Anda menang!")
        player.win(pemain)
    elif hand.is_blackjack(tangan_dealer) and not hand.is_blackjack(tangan_pemain):
        print("Dealer blackjack, Anda kalah!")
        player.lose(pemain)
    elif hand.get_value(tangan_pemain) > hand.get_value(tangan_dealer):
        print("Anda menang!")
        player.win(pemain)
    elif hand.get_value(tangan_pemain) < hand.get_value(tangan_dealer):
        print("Anda kalah!")
        player.lose(pemain)
    else:
        print("Hasil seri (push)")
        player.push(pemain)

def play(player_name):
    dek : list = deck.reset()
    pemain : dict = player.buat_player(player_name)
    bandar : dict = dealer.buat_dealer()
    aktif : bool = True

    while aktif and pemain["balance"] > 0:
        bersihkan_layar()
        print("===== PERMAINAN BLACKJACK =====")
        print(f"Pemain\t: {pemain['name']}")
        print(f"Saldo\t: Rp {pemain['balance']:,}")
        minta_taruhan(pemain)
        bagi_kartu_awal(dek, pemain, bandar)

        kartu_dealer = bandar["hand"][0]
        print(f"\nKartu Dealer\t: {kartu_dealer[1]} of {kartu_dealer[0]}, [tersembunyi]")

        if not hand.is_blackjack(pemain["hand"]) and not hand.is_blackjack(bandar["hand"]):
            giliran_pemain(dek, pemain)
            if not hand.is_bust(pemain["hand"]):
                giliran_dealer(dek, bandar)

        tentukan_pemenang(pemain, bandar)
        print(f"Saldo sekarang\t: Rp {pemain['balance']:,}")

        if pemain["balance"] > 0:
            jawaban = input("\nMain lagi? (y/n) : ")
            if jawaban == "y" or jawaban == "Y":
                aktif = True
            else:
                aktif = False

    if pemain["balance"] <= 0:
        print("\nSaldo habis, permainan selesai!")
    else:
        print(f"\nTerima kasih sudah bermain! Saldo akhir : Rp {pemain['balance']:,}")

print("Nama Komputer\t: ", platform.node())