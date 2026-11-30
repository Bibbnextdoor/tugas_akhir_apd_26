# Modul data: penyimpanan data dan konstanta yang dipakai bersama

users = {
    "adam": {"password": "adam123", "role": "admin"},
    "abiyyi": {"password": "abiyyi123", "role": "user"},
    "habib": {"password": "habib123", "role": "user"},
}

# Dictionary bertingkat: id -> data barang
barang = {
    "1": {"nama": "Beras 5 Kg", "harga": 68000, "stok": 20},
    "2": {"nama": "Minyak Goreng", "harga": 18500, "stok": 30},
    "3": {"nama": "Teh Botol", "harga": 5000, "stok": 48},
    "4": {"nama": "Buku Tulis", "harga": 4500, "stok": 40},
    "5": {"nama": "Pulpen", "harga": 3000, "stok": 10},
}
id_terakhir = 5

# List untuk menyimpan semua transaksi
riwayat = []

# Tuple: aturan diskon (minimal belanja, persen diskon) - tidak berubah
ATURAN_DISKON = ((200000, 0.10), (100000, 0.05), (50000, 0.02))


def buat_id_baru():
    global id_terakhir
    id_terakhir += 1
    return str(id_terakhir)


def hitung_barang():
    return len(barang)
