from datetime import datetime

tanggal_input = input("Masukkan tanggal (dd-mm-yyyy): ")
try:
    tanggal = datetime.strptime(tanggal_input, "%d-%m-%Y")
    print("Tanggal valid:", tanggal.strftime("%d %B %Y"))
except ValueError:
    print("Format tanggal tidak valid.")
