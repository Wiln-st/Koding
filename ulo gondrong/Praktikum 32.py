nasabah = input("Masukkan nama nasabah = ")
print()
status = int(input("Status Pembayaran = "))
print()

if (status == 1) :
    print(f"Nasabah bernama : {nasabah} \nStatus pembayaran : lunas")
else :
    print(f"Nasabah bernama : {nasabah} \nStatus pembayaran : belum lunas")