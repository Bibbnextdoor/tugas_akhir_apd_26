# Modul transaksi: diskon, transaksi penjualan, dan laporan
from data import barang, riwayat, ATURAN_DISKON
from utils import input_angka
from crud_barang import tampil_barang


def hitung_diskon(total):
    for batas, persen in ATURAN_DISKON:
        if total >= batas:
            return int(total * persen)
    return 0


def transaksi_penjualan():
    tampil_barang(list(barang.items()))
    keranjang = []
    while True:
        kode = input("\nID barang (0 = selesai): ")
        if kode == "0":
            break
        if kode not in barang:
            print("ID tidak ditemukan!")
            continue
        jumlah = input_angka("Jumlah: ")

        # hitung jumlah barang yang sama yang sudah ada di keranjang
        sudah = 0
        for item in keranjang:
            if item["id"] == kode:
                sudah += item["jumlah"]
        if jumlah <= 0:
            print("Jumlah harus lebih dari 0!")
        elif jumlah + sudah > barang[kode]["stok"]:
            print(f"Stok tidak cukup! Sisa stok: {barang[kode]['stok'] - sudah}")
        else:
            ada = False
            for item in keranjang:
                if item["id"] == kode:
                    item["jumlah"] += jumlah
                    ada = True
            if not ada:
                keranjang.append({
                    "id": kode,
                    "nama": barang[kode]["nama"],
                    "harga": barang[kode]["harga"],
                    "jumlah": jumlah,
                })
            print("Masuk keranjang")

    if len(keranjang) == 0:
        print("Keranjang kosong, transaksi dibatalkan")
        return

    total = 0
    print("\n--- RINCIAN BELANJA ---")
    for item in keranjang:
        subtotal = item["harga"] * item["jumlah"]
        total += subtotal
        print(f"{item['nama']:<18}{item['jumlah']} x {item['harga']} = {subtotal}")
    diskon = hitung_diskon(total)
    total_bayar = total - diskon
    print(f"Total       : Rp{total}")
    print(f"Diskon      : Rp{diskon}")
    print(f"Total bayar : Rp{total_bayar}")

    while True:
        uang = input_angka("Uang bayar (0 = batal): ")
        if uang == 0:
            print("Transaksi dibatalkan")
            return
        if uang < total_bayar:
            print(f"Uang kurang Rp{total_bayar - uang}")
        else:
            break
    kembalian = uang - total_bayar

    # stok dikurangi setelah pembayaran berhasil
    for item in keranjang:
        barang[item["id"]]["stok"] -= item["jumlah"]

    riwayat.append({
        "no": len(riwayat) + 1,
        "item": keranjang,
        "total": total,
        "diskon": diskon,
        "bayar": total_bayar,
    })
    print(f"Kembalian   : Rp{kembalian}")
    print("Transaksi berhasil!")


def laporan_penjualan():
    if len(riwayat) == 0:
        print("Belum ada transaksi")
        return
    total_pendapatan = 0
    total_diskon = 0
    total_unit = 0
    terjual = set()  # set: nama barang unik yang pernah terjual
    print(f"{'No':<5}{'Unit':<7}{'Diskon':<10}{'Total Bayar'}")
    for t in riwayat:
        unit = 0
        for item in t["item"]:
            unit += item["jumlah"]
            terjual.add(item["nama"])
        total_unit += unit
        total_diskon += t["diskon"]
        total_pendapatan += t["bayar"]
        print(f"{t['no']:<5}{unit:<7}{t['diskon']:<10}{t['bayar']}")
    print("-" * 37)
    print(f"Jumlah transaksi : {len(riwayat)}")
    print(f"Total unit       : {total_unit}")
    print(f"Jenis barang     : {len(terjual)}")
    print(f"Total diskon     : Rp{total_diskon}")
    print(f"Total pendapatan : Rp{total_pendapatan}")