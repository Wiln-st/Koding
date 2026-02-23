karyawan = input("Masukkan nama karyawan : ")
golongan = int(input("Masukkan golongan : "))
jumlah_hari_kerja = int(input("Masukkan jumlah hari kerja bulan ini : "))
print()

if golongan < 0 and golongan > 3 :
    print("Anda bukan golongan kami")
elif golongan == 1 :
    gaji = 3000000
elif golongan == 2 : 
    gaji = 4500000 
elif golongan == 3 :
    gaji = 7000000

if jumlah_hari_kerja > 20 :
    bonus = 0.1 * gaji
else :
    bonus = 0

total_gaji = gaji + bonus 

print(f"\nNama Karyawan = {karyawan}")
print(f"Golongan = {golongan}")
print(f"Jumlah hari kerja = {jumlah_hari_kerja}")
print(f"Gaji pokok = {gaji:,.0f}")
print(f"Bonus = {bonus:,.0f}")
print(f"Total Gaji = {total_gaji:,.0f}")