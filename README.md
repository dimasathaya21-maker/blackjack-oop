# Blackjack (Python) - Tugas Kelompok PBO

Game Blackjack berbasis teks (terminal) untuk mata kuliah Pemrograman Berorientasi Objek.
Program dibuat dengan materi Bab 1-3: sintaks dasar dan struktur kontrol, fungsi dan modul, serta struktur data.

## Anggota dan pembagian tugas

| Anggota | Username GitHub | File yang dikerjakan | Issue |
|---|---|---|---|
| Muhammad Aliy Ar Ridho | mhmmdaliyarridho | card.py, deck.py | #1 |
| Muhammad Rahman Firdaus | RahmanFirdaus10 | hand.py | #2 |
| Yoel Mulia Hutahayan | yoelhebat | player.py | #3 |
| Rahmat Fadillah | rfadillah1734-tech | dealer.py | #4 |
| Dimas Adji Ryansyah | dimasathaya21-maker | game.py, main.py | #5 |

Setiap tugas dibuat sebagai Issue dan di-assign ke pemiliknya. Setiap perubahan dikerjakan di branch sendiri dan digabung lewat Pull Request.

## Struktur proyek

Semua file berada dalam satu folder agar bisa saling `import` (seperti Latihan-11 dan Latihan-12 Bab 2).

```
blackjack-oop/
├── README.md
├── main.py      # program utama
├── game.py      # alur permainan
├── card.py      # satu kartu
├── deck.py      # dek 52 kartu
├── hand.py      # tangan (kumpulan kartu)
├── player.py    # pemain: saldo, taruhan, keputusan
└── dealer.py    # dealer
```

## Bentuk data

| Data | Bentuk |
|---|---|
| Satu kartu | tuple `(suit, rank)`, contoh `("Hearts", "K")` |
| Dek dan tangan | list berisi kartu |
| Pemain dan dealer | dictionary `{"name", "balance", "bet", "hand"}` |

## Daftar fungsi per file

**card.py**: `get_value(kartu)`, `to_string(kartu)`

**deck.py**: `SUITS`, `RANKS` (tuple), `reset()`, `shuffle(dek)`, `deal(dek)`

**hand.py**: `add_card(tangan, kartu)`, `get_value(tangan)`, `is_blackjack(tangan)`, `is_bust(tangan)`, `clear(tangan)`, `to_string(tangan)`

**player.py**: `buat_player(name, balance)`, `place_bet(pemain, amount)`, `win(pemain)`, `lose(pemain)`, `push(pemain)`, `decide(pemain)`

**dealer.py**: `buat_dealer()`, `decide(bandar)`

**game.py**: `bersihkan_layar()`, `minta_taruhan(pemain)`, `bagi_kartu_awal(dek, pemain, bandar)`, `giliran_pemain(dek, pemain)`, `giliran_dealer(dek, bandar)`, `tentukan_pemenang(pemain, bandar)`, `play(player_name)`

**main.py**: meminta nama pemain lalu memanggil `game.play(nama)`

## Materi modul yang dipakai

- Bab 1: input/print, if-elif-else, match-case, for, while
- Bab 2: fungsi (parameter, default, return, return lebih dari satu nilai), modul (`import`), komentar di tiap fungsi
- Bab 3: list (dek dan tangan), tuple (kartu, SUITS, RANKS, pilihan sah), dictionary (data pemain), validasi input dengan try-except

## Cara menjalankan

```
python main.py
```

## Aturan kerja Git

1. `git pull` sebelum mulai bekerja.
2. Buat branch sendiri, misalnya `fitur-hand`.
3. Commit kecil dan sering, dengan pesan yang jelas, dari akun GitHub sendiri.
4. Push, lalu buat Pull Request. Tulis `Closes #nomor-issue` di deskripsi PR.
5. Jangan mengedit file milik anggota lain.

## Versi Web (Django)

Selain versi terminal (`python main.py`), game ini punya versi web dengan Django.

### Cara menjalankan
```
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
Buka http://127.0.0.1:8000/ di browser. Untuk melihat riwayat ronde, buat akun admin dengan `python manage.py createsuperuser`, lalu buka `/admin/`.

### Halaman
| Alamat | Fungsi |
|---|---|
| `/` | Form nama pemain |
| `/taruhan/` | Form taruhan, lalu bagi kartu |
| `/main/` | Tampilan kartu dan tombol Hit/Stand |
| `/aksi/hit/`, `/aksi/stand/` | Proses pilihan pemain |
| `/admin/` | Riwayat ronde |

### Struktur
- `card.py`, `deck.py`, `hand.py`, `player.py`, `dealer.py`: modul game (dipakai ulang)
- `blackjack/logika.py`: pengganti `game.py` untuk web
- `blackjack/models.py`: model Pemain dan RiwayatRonde
- `blackjack/views_awal.py`, `blackjack/views_aksi.py`: view
- `blackjack/templates/blackjack/`: template Bootstrap