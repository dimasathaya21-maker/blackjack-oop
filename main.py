#Program utama Blackjack
import platform
import game

nama = input("Masukkan nama pemain : ")
game.play(nama)

print("Nama Komputer\t: ", platform.node())