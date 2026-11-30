# Program utama: menu dan alur aplikasi (jalankan file ini)
import pwinput
from data import barang
from utils import header
from auth import cek_login, register
from crud_barang import (tampil_barang, tambah_barang, ubah_barang,
                         hapus_barang, cari_barang, urutkan_barang)
from transaksi import transaksi_penjualan, laporan_penjualan


def menu_pengguna(role):
    while True:
        header("Menu " + role)
        print("1. Tampilkan barang")
        print("2. Cari barang")
        print("3. Urutkan barang")
        print("4. Transaksi penjualan")
        if role == "admin":
            print("5. Laporan penjualan")
            print("6. Tambah barang")
            print("7. Ubah barang")
            print("8. Hapus barang")
        print("0. Logout")
        menu = input("Pilih menu: ")

        if menu == "0":
            break
        elif menu == "1":
            tampil_barang(list(barang.items()))
        elif menu == "2":
            cari_barang()
        elif menu == "3":
            urutkan_barang()
        elif menu == "4":
            transaksi_penjualan()
        elif menu == "5" and role == "admin":
            laporan_penjualan()
        elif menu == "6" and role == "admin":
            tambah_barang()
        elif menu == "7" and role == "admin":
            ubah_barang()
        elif menu == "8" and role == "admin":
            hapus_barang()
        else:
            print("Pilihan tidak valid!")
        input("Kembali ke menu, tekan enter")


def menu_utama():
    while True:
        header("SISTEM KASIR SEDERHANA")
        print("1. Login")
        print("2. Register")
        print("3. Keluar")
        pilih = input("Pilih menu: ")

        if pilih == "1":
            username = input("Username: ")
            password = pwinput.pwinput("Password: ", mask="*")
            role = cek_login(username, password)
            if role == "":
                print("Username atau password salah, silahkan coba lagi")
                input("Kembali ke menu, tekan enter")
            else:
                menu_pengguna(role)
        elif pilih == "2":
            register()
            input("Kembali ke menu, tekan enter")
        elif pilih == "3":
            print("Terima kasih!")
            break
        else:
            print("Pilihan tidak valid!")
            input("Kembali ke menu, tekan enter")


if __name__ == "__main__":
    menu_utama()