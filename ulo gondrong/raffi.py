
keyword = {

    "bensin1" : 10000,
    "bensin2" : 15000,
    "bensin3" : 100000
}

data = ["Bensin1","Bensin2","Bensin3"]
harga = [10000,15000,100000]

for nama,nomor in enumerate(zip(data,harga),start=1):
    harga_nama = list(nomor)
    
    print(f"[{nama}].{harga_nama[0]} : {harga_nama[1]}")



