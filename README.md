# Blackjack (Python) - Tugas Kelompok PBO
 
Game Blackjack berbasis teks (terminal) untuk mata kuliah Pemrograman Berorientasi Objek.
Program dibuat dengan materi Bab 1-3: sintaks dasar dan struktur kontrol, fungsi dan modul, serta struktur data.
 
## Anggota dan pembagian tugas
 
| Anggota | Username GitHub | File yang dikerjakan | Issue |
|---|---|---|---|
| Muhammad Aliy Ar Ridho | mhmmdaliyarridho | kartu.py | #1 |
| Muhammad Rahman Firdaus | RahmanFirdaus10 | tangan.py | #2 |
| Yoel Mulia Hutahayan | yoelhebat | pemain.py | #3 |
| Rahmat Fadillah | rfadillah1734-tech | dealer.py | #4 |
| Dimas Adji Ryansyah | dimasathaya21-maker | main.py | #5 |
 
Setiap tugas dibuat sebagai Issue dan di-assign ke pemiliknya. Setiap perubahan dikerjakan di branch sendiri dan digabung lewat Pull Request.
 
## Struktur proyek
 
```
blackjack-oop/
├── README.md
├── main.py      # menu dan alur permainan
├── kartu.py     # dek dan kartu
├── tangan.py    # menghitung nilai tangan
├── pemain.py    # saldo, taruhan, aksi pemain
└── dealer.py    # giliran dealer dan penentuan pemenang
```
 
## Kesepakatan modul dan fungsi
 
Nama fungsi, parameter, dan nilai kembalian di bawah ini disepakati bersama. Jangan diubah tanpa kabar ke grup, karena file lain memanggilnya.
 
**kartu.py**
- `NILAI_KARTU`: dictionary nilai tiap kartu ("2" sampai "10" sesuai angka, "J", "Q", "K" bernilai 10, "A" bernilai 11)
- `buat_dek()`: mengembalikan list berisi 52 kartu, tiap kartu berupa tuple `(rank, jenis)`
- `kocok_dek(dek)`: mengocok dek memakai modul `random`
- `ambil_kartu(dek)`: mengambil satu kartu dari dek dan mengembalikannya
**tangan.py**
- `hitung_nilai(tangan)`: mengembalikan total nilai (int). Ace berubah dari 11 menjadi 1 jika total lebih dari 21
- `cek_blackjack(tangan)`: True jika 2 kartu dengan total 21
- `cek_bust(tangan)`: True jika total lebih dari 21
- `tampilkan_tangan(nama, tangan, sembunyikan_kedua=False)`: mencetak kartu di tangan
**pemain.py**
- `buat_pemain(nama, saldo=1000)`: mengembalikan dictionary `{"nama", "saldo", "taruhan"}`
- `pasang_taruhan(pemain)`: meminta taruhan, divalidasi dengan try-except
- `terapkan_hasil(pemain, hasil)`: mengubah saldo untuk hasil "menang", "kalah", atau "seri"
- `tanya_aksi()`: mengembalikan "hit" atau "stand"
**dealer.py**
- `giliran_dealer(dek, tangan_dealer)`: dealer menarik kartu sampai total minimal 17
- `tentukan_pemenang(tangan_pemain, tangan_dealer)`: mengembalikan "menang", "kalah", atau "seri" (dari sisi pemain)
**main.py**
- `main_satu_ronde(pemain, dek)`: alur satu ronde permainan
- `main()`: menu berulang (Main, Cek saldo, Aturan, Keluar)
## Materi modul yang dipakai
 
- Bab 1: input/print, if-elif-else, match-case, for, while
- Bab 2: fungsi (parameter, default, return), modul (import dan from-import), komentar di tiap fungsi
- Bab 3: list (dek dan tangan), tuple (kartu), dictionary (data pemain dan nilai kartu), validasi input dengan try-except
## Cara menjalankan
 
```
python main.py
```
 
## Aturan kerja Git
 
1. `git pull` sebelum mulai bekerja.
2. Buat branch sendiri, misalnya `fitur-kartu`.
3. Commit kecil dan sering, dengan pesan yang jelas, dari akun GitHub sendiri.
4. Push, lalu buat Pull Request. Tulis `Closes #nomor-issue` di deskripsi PR.
5. Jangan mengedit file milik anggota lain.
 