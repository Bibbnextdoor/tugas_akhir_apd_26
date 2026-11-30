# Modul crud barang: tampil, tambah, ubah, hapus, plus cari dan urutkan
from prettytable import PrettyTable
from data import barang, buat_id_baru
from utils import input_angka


def tampil_barang(daftar):
    # daftar berisi tuple (id, data) agar bisa dipakai untuk tampil, cari, dan urut
    tabel = PrettyTable()
    tabel.field_names = ["ID", "Nama", "Harga", "Stok"]
    tabel.align["Nama"] = "l"
    for id_b, data in daftar:
        tabel.add_row([id_b, data["nama"], data["harga"], data["stok"]])
    print(tabel)
    print(f"Total barang: {len(daftar)}")


def tambah_barang():
    nama = input("Nama barang: ").title()
    try:
        assert nama != "", "Nama tidak boleh kosong!"
    except AssertionError as e:
        print(e)
        return
    harga = input_angka("Harga: ")
    stok = input_angka("Stok: ")
    try:
        assert harga > 0, "Harga harus lebih dari 0!"
        assert stok >= 0, "Stok tidak boleh negatif!"
    except AssertionError as e:
        print(e)
        return
    barang[buat_id_baru()] = {"nama": nama, "harga": harga, "stok": stok}
    print("Barang berhasil ditambahkan")


def ubah_barang():
    id_user = input("Masukkan ID barang: ")
    try:
        data = barang[id_user]
    except KeyError:
        print("ID tidak ditemukan!")
        return
    print("Kosongkan data yang tidak ingin diubah")
    nama = input("Nama baru: ").title()
    harga = input("Harga baru: ")
    stok = input("Stok baru: ")
    try:
        if harga != "":
            data["harga"] = int(harga)
        if stok != "":
            data["stok"] = int(stok)
    except ValueError:
        print("Harga dan stok harus angka!")
        return
    if nama != "":
        data["nama"] = nama
    print("Data berhasil diubah")


def hapus_barang():
    hapus_id = input("Masukkan ID barang: ")
    try:
        del barang[hapus_id]
        print("Barang berhasil dihapus")
    except KeyError:
        print("ID tidak ditemukan!")


def cari_barang():
    kata = input("Cari berdasarkan ID atau nama: ").lower()
    hasil = []
    ketemu = False
    for id_b, data in barang.items():
        if kata == id_b or kata in data["nama"].lower():
            hasil.append((id_b, data))
            ketemu = True
    if ketemu:
        tampil_barang(hasil)
    else:
        print("Barang tidak ditemukan!")


def urutkan_barang():
    print("Urutkan berdasarkan:")
    print("1. Nama")
    print("2. Harga")
    print("3. Stok")
    pilih = input("Pilih: ")
    if pilih == "1":
        kunci = "nama"
    elif pilih == "2":
        kunci = "harga"
    elif pilih == "3":
        kunci = "stok"
    else:
        print("Pilihan tidak valid!")
        return
    naik = input("1. Naik  2. Turun : ") != "2"

    daftar = list(barang.items())
    # Bubble sort
    for i in range(len(daftar)):
        for j in range(len(daftar) - i - 1):
            a = daftar[j][1][kunci]
            b = daftar[j + 1][1][kunci]
            if kunci == "nama":
                a = a.lower()
                b = b.lower()
            tukar = a > b if naik else a < b
            if tukar:
                daftar[j], daftar[j + 1] = daftar[j + 1], daftar[j]
    tampil_barang(daftar)