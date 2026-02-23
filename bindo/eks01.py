game = []
harga = []

while True :
    nama_game = input("Nama game : ")

    if nama_game == "":
        break
    harga_game = input("Harga game : ")

    game.append(nama_game)
    harga.append(harga_game)

print("\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n")
print("="*50)
print("LIST GAME")
print("="*50)
for i in range(len(game)):
    print(f"{i+1}.Nama game : {game[i]}\n  Harga game : ${harga[i]}")