from django.shortcuts import redirect, render

import deck
import hand

from . import logika


def main(request):
    g = logika.ambil_state(request)
    if g is None:
        return redirect("index")
    if g["tahap"] == "taruhan":
        return redirect("taruhan")
    return render(request, "blackjack/main.html", logika.buat_context(g))


def hit(request):
    g = logika.ambil_state(request)
    if g is None:
        return redirect("index")
    if request.method == "POST" and g["tahap"] == "main":
        pemain = g["pemain"]
        hand.add_card(pemain["hand"], deck.deal(g["dek"]))
        if hand.is_bust(pemain["hand"]):
            logika.selesaikan_ronde(g)
        logika.simpan_state(request, g)
    return redirect("main")


def stand(request):
    g = logika.ambil_state(request)
    if g is None:
        return redirect("index")
    if request.method == "POST" and g["tahap"] == "main":
        logika.giliran_dealer(g)
        logika.selesaikan_ronde(g)
        logika.simpan_state(request, g)
    return redirect("main")