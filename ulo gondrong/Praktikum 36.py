import os

barang = []
pilihan = []
diskon_persen = 10.0
pajak_persen = 11.0

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def menu():
    while True :
        print('\n')
        print('========== MENU ==========')
        print('1.List & Input Barang')
        print('2.Struk Total')
        print('0.Keluar')

        try :
            angka = int(input('Pilih Angka : '))
        except ValueError :
            clear_screen()
            print('Harus Berupa angka')
            continue

        clear_screen()
        if angka == 1:
            input_barang()
        elif angka == 2:
            struk_total()
        elif angka == 0:
            print('Keluar')
            break 
        else :
            print('Input Invalid')
            continue


def input_barang():
    while True :
        print('\n\n\n========== LIST & INPUT BARANG ==========')
        if not barang :
            print('\n-----Kosong-----\n')
        
        for c,d in enumerate(barang,start=1):
            print(f'{c}.{d["Nama"]}\n Harga : Rp.{d["Harga"]:,.0f}')
        
        nama_barang = input('Masukkan Nama Barang(Kosongkan Input Untuk Kembali) : ')
        if nama_barang.strip() == "":
            clear_screen()
            return
        
        harga_barang = input('Masukkan Harga Barang : ')
        

        
        try:
            harga_barang=float(harga_barang)
            if harga_barang <= 0:
                print('Harga harus lebih dari 0')
                continue
        except ValueError:
            print('Harga Barang Harus Integer/Float')
            return
        
        barang.append({"Nama":nama_barang,"Harga":harga_barang})

        print(f'{nama_barang} - Rp.{harga_barang:,.0f},Sudah dimasukkan kedalam List Barang')
        clear_screen()


def struk_total():
    print('\n\n\n========== PILIH BARANG ==========')

    if not barang :
        print('\n-----Kosong-----\n')
    for c,d in enumerate(barang,start=1):
        print(f'{c}.{d["Nama"]}\n   Harga : {d["Harga"]:,.0f}')
    
    while True:
        
        try :
            pilih_barang = input('Pilih Nomor Barang(Enter untuk selesai) : ')
            if pilih_barang.strip() == "":
                break
            pilih_barang = int(pilih_barang)
            if pilih_barang < 1 or pilih_barang > len(barang):
                print('Nomor barang tidak valid')
                continue
        except ValueError:
            print('Masukkan angka yang valid')
            continue


        try :
            jumlah = int(input('Masukkan Jumlah Barang : '))
            if jumlah < 1 :
                print('Barang Minimal 1')
                continue
        except ValueError :
            print('Jumlah harus angka')
            continue



        pilih = barang[pilih_barang - 1]

        pilihan.append({
            "Nama":pilih["Nama"],
            "Harga":pilih["Harga"],
            "Jumlah":jumlah,
            "Subtotal":pilih["Harga"]*jumlah
        })

        print(f'|{pilih["Nama"]} x {jumlah}|Telah ditambahkan ke keranjang\n')

    clear_screen()

    if not pilihan:
        print('Tidak ada barang yang dipilih')
        return
    
    print('===== STRUK BELANJA =====\n')
    total = 0
    for pilih in pilihan :
        print(f'{pilih["Nama"]} x {pilih["Jumlah"]:,.0f} = Rp.{pilih["Subtotal"]:,.0f}')
        total += pilih["Subtotal"]
    diskon = (diskon_persen/100) * total
    pajak = (pajak_persen/100) * (total - diskon)
    total_bayar = total - diskon + pajak

    
    print("-"*40)
    print(f'Total belanja : Rp.{total:,.0f}')
    print(f'Diskon ({diskon_persen:.0f}%): Rp.{diskon:,.0f}')
    print(f'Pajak ({pajak_persen:.0f}%): Rp.{pajak:,.0f}')
    print(f'Total Setelah Diskon : Rp.{total_bayar:,.0f}')
    input('\n\nTekan Enter untuk kembali...')
    clear_screen()
    pilihan.clear()

clear_screen()
menu()