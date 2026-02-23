matematika = float(input("Masukkan nilai Matematika: "))
bhs_indonesia = float(input("Masukkan nilai Bahasa Indonesia: "))
ipa = float(input("Masukkan nilai IPA: "))

rata_rata = (matematika + bhs_indonesia + ipa) / 3

jumlah_di_bawah_70 = sum([
    matematika < 70,
    bhs_indonesia < 70,
    ipa < 70
])

if matematika > 85 and bhs_indonesia > 85 and ipa > 85:
    status = "Lulus dengan Predikat Istimewa"
elif jumlah_di_bawah_70 >= 2:
    status = "Tidak Lulus"
elif jumlah_di_bawah_70 == 1 and (matematika > 80 or bhs_indonesia > 80 or ipa > 80):
    status = "Lulus Bersyarat"
elif matematika >= 70 and bhs_indonesia >= 70 and ipa >= 70 and rata_rata >= 75:
    status = "Lulus"
else:
    status = "Tidak Lulus"

print("Status kelulusan:", status)