sabun = 7500
pasta = 12000
shampoo = 18500

print("=== Harga Barang ===")
print(f"Harga sabun : Rp.{sabun:,.0f}\nHarga pasta : Rp.{pasta:,.0f}\nHarga shampoo : Rp.{shampoo:,.0f}")

jumlah_sabun = int(input("\nJumlah sabun yang dibeli : "))
jumlah_pasta = int(input("Jumlah pasta yang dibeli : "))
jumlah_shampoo = int(input("Jumlah shampoo yang dibeli : "))

total_sabun = sabun * jumlah_sabun
total_pasta = pasta * jumlah_pasta
total_shampoo = shampoo * jumlah_shampoo

total_belanja = total_sabun + total_pasta + total_shampoo

print(f"\n=== Total belanja ===\nSabun : {jumlah_sabun}\nPasta : {jumlah_pasta}\nShampoo : {jumlah_shampoo}")
print(f"\nTotal belanja anda : Rp.{total_belanja:,.0f}\n")