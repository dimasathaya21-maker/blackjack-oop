from django.shortcuts import redirect, render

import hand
import player

from . import logika
from .models import Pemain


def index(request):
    if request.method == "POST":
        nama = request.POST.get("nama", "").strip()
        if nama == "":
            return render(request, "blackjack/index.html", {"error": "Nama tidak boleh kosong"})

        pemain_db, dibuat = Pemain.objects.get_or_create(nama=nama, defaults={"saldo": 1000})
        if pemain_db.saldo <= 0:
            pemain_db.saldo = 1000
            pemain_db.save()

        g = logika.mulai_state(pemain_db)
        logika.simpan_state(request, g)
        return redirect("taruhan")

    return render(request, "blackjack/index.html")


def taruhan(request):
    g = logika.ambil_state(request)
    if g is None:
        return redirect("index")
    if g["tahap"] == "main":
        return redirect("main")
    if g["tahap"] == "selesai":
        if g["pemain"]["balance"] <= 0:
            return redirect("main")
        g["tahap"] = "taruhan"
        logika.simpan_state(request, g)

    pemain = g["pemain"]
    context = {"nama": pemain["name"], "saldo": pemain["balance"]}

    if request.method == "POST":
        try:
            jumlah = int(request.POST.get("jumlah", ""))
        except ValueError:
            context["error"] = "Taruhan harus berupa angka bulat!"
            return render(request, "blackjack/taruhan.html", context)

        valid, pesan = player.place_bet(pemain, jumlah)
        if not valid:
            context["error"] = "Taruhan tidak valid : " + pesan
            return render(request, "blackjack/taruhan.html", context)

        logika.bagi_kartu_awal(g)
        g["tahap"] = "main"
        if hand.is_blackjack(pemain["hand"]) or hand.is_blackjack(g["bandar"]["hand"]):
            logika.selesaikan_ronde(g)
        logika.simpan_state(request, g)
        return redirect("main")

    return render(request, "blackjack/taruhan.html", context)