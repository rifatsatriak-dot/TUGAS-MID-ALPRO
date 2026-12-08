#nama:rifat satria kautsar
#nim:22615069
#kelas:b

# Masukan (contoh menggunakan Data Uji A)
antrean = ["Andi", "Budi", "Citra"]
nama_baru = "Dinda"
nama_prioritas = "Eko"

# 1. Tambahkan nama_baru di belakang antrean
antrean.append(nama_baru)

# 2. Sisipkan nama_prioritas di posisi paling depan (indeks 0)
antrean.insert(0, nama_prioritas)

# 3. Layani dan keluarkan orang pertama (indeks 0)
dilayani = antrean.pop(0)

# 4. Tampilkan hasil sesuai urutan flowchart
print("Nama yang dilayani :", dilayani)
print("Sisa antrean       :", antrean)
print("Jumlah tersisa     :", len(antrean))
print("Dua nama terdepan  :", antrean[:2])

