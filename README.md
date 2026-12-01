# Blackjack OOP

Game Blackjack berbasis Python untuk tugas kelompok mata kuliah Pemrograman Berbasis Objek (PBO).

## Pembagian Tugas

Semua file berada di folder `blackjack/`.

| Anggota | File | Branch |
|---|---|---|
| Muhammad Aliy Ar Ridho | card.py, deck.py | fitur-card-deck |
| Muhammad Rahman Firdaus | hand.py | fitur-hand |
| Yoel Mulia Hutahayan | player.py | fitur-player |
| Rahmat Fadillah | dealer.py | fitur-dealer |
| Dimas Adji Ryansyah1 | game.py, main.py | fitur-game |

## Kesepakatan Class

- **Card(suit, rank)**: atribut `suit`, `rank`; properti `value` (2-10 sesuai angka, J/Q/K = 10, Ace = 11); `__str__`.
- **Deck()**: atribut `cards`; method `reset()`, `shuffle()`, `deal()` yang mengembalikan satu Card.
- **Hand()**: atribut `cards`; method `add_card(card)`, `get_value()`, `is_blackjack()`, `is_bust()`, `clear()`; `__str__`. Ace berubah dari 11 menjadi 1 jika total lebih dari 21.
- **Player(name, balance=1000)**: atribut `name`, `balance`, `bet`, `hand`; method `place_bet(amount)` (raise ValueError jika tidak valid), `win()`, `lose()`, `push()`, `decide()` yang mengembalikan "hit" atau "stand".
- **Dealer()**: turunan Player; `decide()` hit jika total di bawah 17.
- **Game(player_name)**: atribut `deck`, `player`, `dealer`; method `play()`.

## Aturan Kerja

- Setiap anggota menulis kode sendiri di branch masing-masing.
- Commit per method, lalu push dari akun GitHub masing-masing.
- Gabungkan ke `main` lewat Pull Request.