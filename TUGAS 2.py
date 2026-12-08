
# Program Menghitung Nota Pembelian

print("===== PILIH BARANG =====")
print("1. Paket Kabel")
print("2. Paket Sensor")
print("3. Keluar")


# Fungsi menghitung nota
def hitung_nota(produk, jumlah):
    nama = produk[0]
    harga = produk[1]

    # Validasi data
    if harga < 0:
        print("Harga tidak boleh negatif!")
        return

    while jumlah <= 0:
        print("Jumlah harus positif!")
        jumlah = int(input("Masukkan jumlah kembali: "))

    # Menghitung subtotal
    subtotal = harga * jumlah

    # Menghitung diskon
    if subtotal >= 150000:
        diskon = 0.10 * subtotal
    else:
        diskon = 0

    # Menghitung total pembayaran
    bayar = subtotal - diskon

    # Menampilkan nota
    print("\n========== NOTA PEMBELIAN ==========")
    print(f"Nama Produk : {nama}")
    print(f"Harga       : Rp {harga:.2f}")
    print(f"Jumlah      : {jumlah}")
    print("------------------------------------")
    print(f"Subtotal    : Rp {subtotal:.2f}")
    print(f"Diskon      : Rp {diskon:.2f}")
    print(f"Total Bayar : Rp {bayar:.2f}")
    print("====================================")


# Fungsi barang pertama
def barang1():
    produk = ("Paket Kabel", 25000)
    jumlah = int(input("Masukkan jumlah: "))
    hitung_nota(produk, jumlah)


# Fungsi barang kedua
def barang2():
    produk = ("Paket Sensor", 37500.50)
    jumlah = int(input("Masukkan jumlah: "))
    hitung_nota(produk, jumlah)


# Menu pilihan barang
while True:
    pilih_barang = int(input("\nPilih barang: "))

    if pilih_barang == 1:
        barang1()

    elif pilih_barang == 2:
        barang2()

    elif pilih_barang == 3:
        print("Terima kasih!")
        break

    else:
        print("Pilihan tidak tersedia!")
