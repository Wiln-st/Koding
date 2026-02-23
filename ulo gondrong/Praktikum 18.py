total_belanja = int(input("Masukkan Total Belanja: Rp."))
diskon = 0.1


if total_belanja > 100000:
    harga_setelah_diskon = (total_belanja-(total_belanja*diskon))
    print("=====Selamat,Anda Mendapatkan Diskon 10%!!!=====")
    print(f"Total Belanja Anda Setelah Diskon: Rp.{harga_setelah_diskon:,.0f}")
else:
    print(f"Total Belanja Anda: Rp.{total_belanja:,.0f}")