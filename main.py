from calculator import tambah, kurang, kali, bagi


def main():
    print("================================")
    print("       KALKULATOR SEDERHANA")
    print("================================")
    print("1. Penjumlahan (+)")
    print("2. Pengurangan (-)")
    print("3. Perkalian (*)")
    print("4. Pembagian (/)")
    print("5. Keluar")

    while True:
        pilihan = input("\nPilih operasi (1-5): ")

        if pilihan == "5":
            print("Terima kasih telah menggunakan kalkulator.")
            break

        if pilihan not in ["1", "2", "3", "4"]:
            print("Pilihan tidak valid!")
            continue

        try:
            angka1 = float(input("Masukkan angka pertama: "))
            angka2 = float(input("Masukkan angka kedua: "))

            if pilihan == "1":
                hasil = tambah(angka1, angka2)
            elif pilihan == "2":
                hasil = kurang(angka1, angka2)
            elif pilihan == "3":
                hasil = kali(angka1, angka2)
            elif pilihan == "4":
                hasil = bagi(angka1, angka2)

            print("Hasil perhitungan:", hasil)

        except ValueError as error:
            print("Terjadi kesalahan:", error)


if __name__ == "__main__":
    main()
