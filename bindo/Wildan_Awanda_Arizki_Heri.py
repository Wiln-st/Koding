harga = 2000000
unit = int(input("Masukkan jumlah unit yang ingin dibeli : "))
pajak = 0.05
jumlah = harga * unit
harga_setelah_pajak = jumlah * pajak
total = 0

if unit > 2 :
    total = jumlah + harga_setelah_pajak
    print("Pajak 5% dikenakan pada pembelian anda")
    print(f"Jumlah unit yang dibeli = {unit} unit")
    print(f"Jumlah total = {unit} x {harga}")
    print(f"Pajak = Rp.{harga_setelah_pajak:,.0f}")
    print(f"Total = Rp.{jumlah:,.0f} + Rp.{harga_setelah_pajak:,.0f}")
    print(f"Total = Rp.{total:,.0f}")
elif unit < 1 :
    print("Input harus lebih dari 1")
else:
    total = jumlah 
    print("Tidak dikenakan pajak")
    print(f"Jumlah unit yang dibeli = {unit} unit")
    print(f"Pajak = Rp.0")
    print(f"Total = {unit:,.0f} x {harga:,.0f}")
    print(f"Total = Rp.{total:,.0f}")