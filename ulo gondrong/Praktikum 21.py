deret = int(input("Masukkan Jumlah Dari Penjumlahan Deret Bilangan : "))
mulai = 1
jumlah = 0

while mulai <= deret:
    jumlah += mulai
    mulai += 1

print("Hasil Penjumlahan Deret Bilangan adalah : ", jumlah)