import os
from datetime import datetime

list_tugas = []
tugas_selesai = []

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def menu():
    while True :
        print('\n')
        print('========== MENU ==========')
        print('1.List & Tambah Tugas')
        print('2.Tugas Selesai')
        print('0.Keluar')

        try :
            angka = int(input('Pilih Angka : '))
        except ValueError :
            clear_screen()
            print('Harus Berupa angka')
            continue

        clear_screen()
        if angka == 1:
            tambah_tugas()
        elif angka == 2:
            selesai()
        elif angka == 0:
            print('Keluar')
            break 
        else :
            print('Input Invalid')
            continue

def tambah_tugas():
    global list_tugas

    while True :
        print('\n\n\n========== LIST & TAMBAH TUGAS ==========')
        if not list_tugas :
            print('\n-----Kosong-----\n')
        else:
            for c,d in enumerate(list_tugas,start=1):
                print(f'{c}.Tugas : {d["Nama"]}\n  Deadline : {d["Tanggal"].strftime("%d-%m-%Y")}\n')
        
        
        nama_tugas = input('Masukkan Nama Tugas(Kosongkan Input Untuk Kembali) : ')
        if nama_tugas.strip() == "":
            clear_screen()
            return
        
        deadline_input = input('Masukkan Deadline ("dd-mm-yyyy"): ')
        try:
            tanggal = datetime.strptime(deadline_input, "%d-%m-%Y")
        except ValueError:
            print("Format tanggal tidak valid.")
            continue

        
        list_tugas.append({"Nama":nama_tugas,"Tanggal":tanggal})

        print(f'Tugas "{nama_tugas}" / {tanggal.strftime("%d %B %Y")},Sudah dimasukkan kedalam List Tugas')
        clear_screen()

def selesai():
    global list_tugas

    while True :
        print('\n\n\n========== LIST & TAMBAH TUGAS ==========')
        if not list_tugas :
            print('\n-----Kosong-----\n')
        else:
            for c,d in enumerate(list_tugas,start=1):
                print(f'{c}.Tugas : {d["Nama"]}\n  Deadline : {d["Tanggal"].strftime("%d-%m-%Y")}\n')

        angka_tugas = input('Masukkan Nomor Tugas(Kosongkan Input Untuk Kembali) : ')
        if angka_tugas.strip() == "":
            clear_screen()
            return

clear_screen()
menu()
