import os

# Data dan diskon
barang = []
pilihan = []
diskon = 0.1  # 10%

# Fungsi membersihkan layar
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# Menu utama
def menu():
    while True:
        print('\n========== MENU ==========')
        print('1. List Barang')
        print('2. Input Harga & Produk')
        print('3. Struk Total')
        print('0. Keluar')
        input_angka = input('Pilih Angka: ')

        if input_angka.strip() == '':
            clear_screen()
            print("Input kosong, kembali ke menu.\n")
            continue

        try:
            angka = int(input_angka)
        except ValueError:
            clear_screen()
            print("Input harus berupa angka!\n")
            continue

        clear_screen()
        if angka == 1:
            list_barang()
        elif angka == 2:
            input_barang()
        elif angka == 3:
            struk_total()
        elif angka == 0:
            print("Terima kasih! Program selesai.")
            break
        else:
            print("Input invalid!\n")

# Menampilkan daftar barang
def list_barang():
    print('========== LIST BARANG ==========')
    if not barang:
        print("Belum ada barang.")
    else:
        for c, d in enumerate(barang, start=1):
            print(f'{c}. {d["Nama"]} - Harga: {d["Harga"]}')
    input('\nTekan Enter untuk kembali...')
    clear_screen()

# Menambahkan barang baru
def input_barang():
    print('========== INPUT BARANG ==========')
    while True:
        nama_barang = input('Masukkan Nama Barang (kosong untuk kembali): ')
        if nama_barang.strip() == "":
            clear_screen()
            return

        harga_barang = input('Masukkan Harga Barang: ')
        try:
            harga_barang = float(harga_barang)
        except ValueError:
            print("Harga harus berupa angka!\n")
            continue

        barang.append({"Nama": nama_barang, "Harga": harga_barang})
        print(f'{nama_barang} dengan harga {harga_barang} telah ditambahkan.\n')

# Menampilkan dan menghitung struk total
def struk_total():
    global pilihan
    pilihan.clear()  # Reset pilihan setiap kali buka struk

    if not barang:
        print("Belum ada barang di daftar.\n")
        input("Tekan Enter untuk kembali...")
        clear_screen()
        return

    print('========== PILIH BARANG ==========')
    for c, d in enumerate(barang, start=1):
        print(f'{c}. {d["Nama"]} - Harga: {d["Harga"]}')

    while True:
        input_pilihan = input('Pilih nomor barang (Enter untuk selesai): ')
        if input_pilihan.strip() == "":
            break

        try:
            pilih_barang = int(input_pilihan)
            if pilih_barang < 1 or pilih_barang > len(barang):
                print("Nomor barang tidak valid!\n")
                continue
        except ValueError:
            print("Masukkan nomor yang valid!\n")
            continue

        try:
            jumlah = int(input('Masukkan Jumlah Barang: '))
            if jumlah <= 0:
                print("Jumlah harus lebih dari 0!\n")
                continue
        except ValueError:
            print("Jumlah harus berupa angka!\n")
            continue

        item = barang[pilih_barang - 1]
        subtotal = float(item["Harga"]) * jumlah

        pilihan.append({
            "Nama": item["Nama"],
            "Harga": item["Harga"],
            "Jumlah": jumlah,
            "Subtotal": subtotal
        })

        print(f'{item["Nama"]} x {jumlah} ditambahkan ke keranjang.\n')

    clear_screen()

    # Tampilkan struk
    if not pilihan:
        print("Tidak ada barang yang dipilih.")
        return

    print('========== STRUK BELANJA ==========')
    total = 0
    for item in pilihan:
        print(f'{item["Nama"]} x {item["Jumlah"]} = Rp{item["Subtotal"]}')
        total += item["Subtotal"]

    print(f'\nTotal Sebelum Diskon : Rp{total}')
    print(f'Diskon ({diskon*100}%)       : Rp{total * diskon}')
    print(f'Total Setelah Diskon : Rp{total - (total * diskon)}\n')
    input("Tekan Enter untuk kembali ke menu...")
    clear_screen()

# Jalankan program
clear_screen()
menu()
