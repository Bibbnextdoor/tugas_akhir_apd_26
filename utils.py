# Modul utilitas: input, validasi, dan tampilan umum
import os


def input_angka(pesan):
    try:
        return int(input(pesan))
    except ValueError:
        print("Input harus berupa angka!")
        return input_angka(pesan)


def header(judul):
    os.system("cls" if os.name == "nt" else "clear")
    print("-" * 37)
    print(f"{judul:^37}")
    print("-" * 37)
