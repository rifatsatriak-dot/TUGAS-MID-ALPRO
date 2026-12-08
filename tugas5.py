peserta_awal = ["Ayu", "Budi", "Citra"]
peserta_baru = "Dinda"

teks_awal = "\n".join(peserta_awal) + "\n"

with open("peserta_praktikum.txt", "w", encoding="utf-8") as file:
    file.write(teks_awal)

with open("peserta_praktikum.txt", "a", encoding="utf-8") as file:
    file.write(peserta_baru + "\n")

with open("peserta_praktikum.txt", "r", encoding="utf-8") as file:
    isi = file.read()

print(isi, end="")
