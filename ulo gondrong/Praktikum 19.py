print("=====Selamat Datang=====")
username  = str(input("Masukkan Username: "))

if username == "admin" or username == "Admin":
    print("=====Selamat datang, Admin!=====")
else :
    print(f"=====Hi {username},Kamu Bukan Admin!=====")