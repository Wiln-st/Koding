# # Menentukan jumlah baris
# n = 5

# # Loop untuk mencetak angka pada setiap baris
# for i in range(1, n + 1):
#     for j in range(1, i + 1):
#         print(j, end=" ")
#     print()  # Untuk baris baru setelah setiap set angka


n = 5

for i in range(1,n+1):
    print(" " * (n-i) + "*" * (2*i-1))


# n = 5

# for i in range(1,n+1,-1):
#     print("*")