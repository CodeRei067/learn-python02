angka = [5, 10, 15, 20, 25]

total = 10

for i, x in enumerate(angka): # VERSI DIJUMLAH TOTAL
    total += x + (i * 100)

print(total)

#-------------------------------------

print("**PEMBATAS**")

angka2 = [5, 10, 15, 20, 25]

for i, y in enumerate(angka): # VERSI HASIL YANG DIURUTKAN SESUAI INDEX
    hasil = y + (i * 100)
    print(hasil)

#--------------------------------------
print("Pengurutan")

for i, x in enumerate(angka):
    print(i, x)
