
# Program Menghitung Nilai Akhir Mahasiswa

print("===== MENU DATA NILAI =====")
print("1. Data Uji A")
print("2. Data Uji B")
print("3. Keluar")


# Data pengujian
data_a = [
    ("Ayu", 80, 90),
    ("Budi", 75, 85),
    ("Citra", 90, 88)
]

data_b = [
    ("Dinda", 100, 90),
    ("Eko", 60, 70),
    ("Fani", 85, 75)
]


# Fungsi menghitung nilai
def hitung_nilai(data):

    total = 0

    print("\n========== TABEL NILAI ==========")
    print(f"{'Nama':<12}{'Tugas':>10}{'Kuis':>10}{'Nilai Akhir':>15}")
    print("-----------------------------------------------")

    for mahasiswa in data:

        nama = mahasiswa[0]
        tugas = mahasiswa[1]
        kuis = mahasiswa[2]

        # Menghitung nilai akhir
        akhir = 0.60 * tugas + 0.40 * kuis

        # Menjumlahkan nilai akhir
        total = total + akhir

        # Menampilkan nilai mahasiswa
        print(f"{nama:<12}{tugas:>10.2f}{kuis:>10.2f}{akhir:>15.2f}")

    # Menghitung rata-rata kelas
    rata = total / len(data)

    print("-----------------------------------------------")
    print(f"{'Rata-rata kelas':<32}{rata:>15.2f}")
    print("===============================================")


# Memilih data
pilih = input("\nPilih data: ")

if pilih == "1":
    hitung_nilai(data_a)

elif pilih == "2":
    hitung_nilai(data_b)

elif pilih == "3":
    print("Program selesai.")

else:
    print("Pilihan tidak tersedia!")
