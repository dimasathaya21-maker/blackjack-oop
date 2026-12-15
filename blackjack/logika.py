# Logika permainan untuk versi web.
# Fungsi di sini mengambil alih tugas game.py, tapi tanpa input() dan print().
# Keadaan permainan disimpan di session (request.session["g"]) karena web
# tidak mengingat apa-apa antar klik.
import card
import dealer
import deck
import hand
import player

from .models import Pemain, RiwayatRonde


def ambil_state(request):
    return request.session.get("g")


def simpan_state(request, g):
    request.session["g"] = g
    request.session.modified = True  # wajib, kalau lupa perubahan tidak tersimpan


def mulai_state(pemain_db):
    return {
        "pemain": player.buat_player(pemain_db.nama, pemain_db.saldo),
        "bandar": dealer.buat_dealer(),
        "dek": deck.reset(),
        "pemain_id": pemain_db.id,
        "tahap": "taruhan",  # taruhan -> main -> selesai
        "hasil": "",
        "pesan": "",
    }


def bagi_kartu_awal(g):
    dek = g["dek"]
    pemain = g["pemain"]
    bandar = g["bandar"]
    dek.clear()
    dek.extend(deck.reset())
    deck.shuffle(dek)
    hand.clear(pemain["hand"])
    hand.clear(bandar["hand"])
    for i in range(2):
        hand.add_card(pemain["hand"], deck.deal(dek))
        hand.add_card(bandar["hand"], deck.deal(dek))


def giliran_dealer(g):
    dek = g["dek"]
    bandar = g["bandar"]
    while not hand.is_bust(bandar["hand"]) and dealer.decide(bandar) == "hit":
        hand.add_card(bandar["hand"], deck.deal(dek))


def tentukan_pemenang(pemain, bandar):
    # Aturannya sama persis dengan tentukan_pemenang di game.py,
    # tapi mengembalikan (hasil, pesan) alih-alih print().
    tangan_pemain = pemain["hand"]
    tangan_dealer = bandar["hand"]

    if hand.is_bust(tangan_pemain):
        player.lose(pemain)
        return "kalah", "Anda bust, Anda kalah!"
    elif hand.is_bust(tangan_dealer):
        player.win(pemain)
        return "menang", "Dealer bust, Anda menang!"
    elif hand.is_blackjack(tangan_pemain) and not hand.is_blackjack(tangan_dealer):
        player.win(pemain)
        return "menang", "Blackjack, Anda menang!"
    elif hand.is_blackjack(tangan_dealer) and not hand.is_blackjack(tangan_pemain):
        player.lose(pemain)
        return "kalah", "Dealer blackjack, Anda kalah!"
    elif hand.get_value(tangan_pemain) > hand.get_value(tangan_dealer):
        player.win(pemain)
        return "menang", "Anda menang!"
    elif hand.get_value(tangan_pemain) < hand.get_value(tangan_dealer):
        player.lose(pemain)
        return "kalah", "Anda kalah!"
    else:
        player.push(pemain)
        return "seri", "Hasil seri (push)"


def selesaikan_ronde(g):
    pemain = g["pemain"]
    taruhan = pemain["bet"]  # dicatat dulu, karena win/lose/push mengosongkan bet
    hasil, pesan = tentukan_pemenang(pemain, g["bandar"])
    g["tahap"] = "selesai"
    g["hasil"] = hasil
    g["pesan"] = pesan

    # simpan ke database supaya muncul di /admin/
    pemain_db = Pemain.objects.get(id=g["pemain_id"])
    pemain_db.saldo = pemain["balance"]
    pemain_db.save()
    RiwayatRonde.objects.create(pemain=pemain_db, taruhan=taruhan, hasil=hasil)


def buat_context(g):
    pemain = g["pemain"]
    bandar = g["bandar"]
    selesai = g["tahap"] == "selesai"

    kartu_pemain = [card.to_string(k) for k in pemain["hand"]]
    if selesai:
        kartu_dealer = [card.to_string(k) for k in bandar["hand"]]
        total_dealer = hand.get_value(bandar["hand"])
    else:
        # kartu kedua dealer disembunyikan sampai ronde selesai
        kartu_dealer = [card.to_string(bandar["hand"][0]), "[tersembunyi]"]
        total_dealer = None

    return {
        "nama": pemain["name"],
        "saldo": pemain["balance"],
        "taruhan": pemain["bet"],
        "kartu_pemain": kartu_pemain,
        "total_pemain": hand.get_value(pemain["hand"]),
        "kartu_dealer": kartu_dealer,
        "total_dealer": total_dealer,
        "selesai": selesai,
        "hasil": g["hasil"],
        "pesan": g["pesan"],
        "saldo_habis": selesai and pemain["balance"] <= 0,
    }
