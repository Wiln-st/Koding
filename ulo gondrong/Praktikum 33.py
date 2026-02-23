#Menginput nama dan harga produk
nama_produk = input("Masukkan nama produk : ")
print()
harga_produk = int(input("Masukkan harga produk : "))
print()

#Menentukan kategori produk
if harga_produk > 500000 :
    print("Produk termasuk kategori premium")
elif harga_produk <= 500000 and harga_produk >= 100000 :
    print("Produk termasuk kategori standar")
else :
    print("Produk termasuk kategori murah")
    