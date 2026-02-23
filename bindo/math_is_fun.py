import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def menu():
    while True :
        print("\n")
        print("====== HITUNG BANGUN DATAR (DEMO) ======")
        print("1.Persegi")
        print("2.Persegi Panjang")
        print("3.Segitiga")
        print("4.Lingkaran")
        print("0.Keluar")

        try:
            angka = int(input("Pilih angka : "))
        except ValueError :
            clear_screen()
            print("Harus berupa angka!")
            continue

        clear_screen()
        if angka == 1:
            persegi()
        elif angka == 2:
            persegi_panjang()
        elif angka == 3:
            segitiga()
        elif angka == 4:
            lingkaran()
        elif angka == 0:
            print("Keluar")
            break
        else :
            print("Input tidak valid")
            continue







def persegi():
    while True :    
        print("\n")
        print("====== HITUNG BANGUN DATAR PERSEGI ======")
        print("1.Luas")
        print("2.Keliling")
        print("0.Back")

        try:
            pilih1 = int(input("Pilih angka : "))
        except ValueError :
            clear_screen()
            print("Harus berupa angka!")
            continue

        clear_screen()
        if pilih1 == 1:
            luas_persegi()
        elif pilih1 == 2:
            keliling_persegi()
        elif pilih1 == 0:
            return
        else :
            print("Input tidak valid")
            continue

def luas_persegi():
    input_luas_persegi = float(input("Masukkan nilai sisi : "))
    total_luas_persegi = input_luas_persegi * input_luas_persegi
    print(total_luas_persegi)

def keliling_persegi():
    input_keliling_persegi = float(input("Masukkan nilai sisi"))
    total_keliling_persegi = input_keliling_persegi * input_keliling_persegi
    print(total_keliling_persegi)







def persegi_panjang():
    while True :    
        print("\n")
        print("====== HITUNG BANGUN DATAR PERSEGI ======")
        print("1.Luas")
        print("2.Keliling")
        print("0.Back")

        try:
            pilih1 = int(input("Pilih angka : "))
        except ValueError :
            clear_screen()
            print("Harus berupa angka!")
            continue

        clear_screen()
        if pilih1 == 1:
            luas_persegi_panjang()
        elif pilih1 == 2:
            keliling_persegi_panjang()
        elif pilih1 == 0:
            return
        else :
            print("Input tidak valid")
            continue
def luas_persegi_panjang():
    p = float(input("Masukkan nilai panjang : "))
    l = float(input("Masukkan nilai lebar : "))
    total_luas_persegi_panjang = p * l
    print(total_luas_persegi_panjang)
def keliling_persegi_panjang():
    p = float(input("Masukkan nilai panjang : "))
    l = float(input("Masukkan nilai lebar : "))
    total_keliling_persegi_panjang = 2 * (p + l)
    print(total_keliling_persegi_panjang)


# def segitiga():



# def lingkaran():


clear_screen()
menu()