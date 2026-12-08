#NIM : 22615069
#Nama : RIFAT SATRIA KAUTSAR
#kelas : 1/B

nama = input("Nama :")
nim = input(str("nim:"))
kelas = input("Kelas :")

nama = nama.upper().title()
kelas = kelas.strip().upper()

kode = kelas + "-" + nim[-3:]

print("\n=== KARTU PESERTA ===")
print(f"{'Nama':<14}: {nama}")
print(f"{'NIM':<14}: {nim}")
print(f"{'Kelas':<14}: {kelas}")
print(f"{'Kode Peserta':<14}: {kode}")