#Menginput nilai
nama1 = input("Masukkan nama = ")
nilai1 = float(input("Masukkan nilai 1 = "))
print()
nama2 = input("Masukkan nama = ")
nilai2 = float(input("Masukkan nilai 2 = "))
print()
nama3 = input("Masukkan nama = ")
nilai3 = float(input("Masukkan nilai 3 = "))
print("\n\n\n")

#Mencari nilai tertinggi berdasarkan input dari user
if nilai1 >= nilai2 and nilai1 >= nilai3 :
    print(f"Siswa bernama {nama1},Mendapat nilai tertinggi")
elif nilai2 >= nilai1 and nilai2 >= nilai3:
    print(f"Siswa bernama {nama2},Mendapat nilai tertinggi")
else :
    print(f"Siswa bernama {nama3},Mendapat nilai tertinggi")
