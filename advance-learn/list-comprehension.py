print("Loop")

angka = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

hasil = [x + 10 for x in angka] #AMBIL SETIAP ANGKA LALU TAMBAHKAN 10, LAKUKAN UNTUK SEMUA ANGKA DI DALAM ARRAY "ANGKA"

print(hasil)

# [x**2 for x in anga] UBAH SEMUA ANGKA JADI KUADRAT
# [x for x in angka if x % 2 == 0] HAPUS YANG TIDAK PERLU (HANYA AMBIL ANGKA GENAP)
# [x*2 for x in angka if x > 5] AMBIL YANG LEBIH DARI 5 LALU KALKIKAN 2

#-----------------------------------------------------------------------

print("Cleaning Data")

data = ["1", "2", "3", "4", "5"] # DATA BUKAN INTEGER

clean = [int(x) for x in data] # BUAT DATA MENJADI INTEGER

print(clean)

#-----------------------------------------------------------------------

print("Cleaning Data Advance")

data2 = ["10", "20", "30", "abc", "40", "?", "50"] # DATA BERCAMPUR DAN BENTUKNYA STRING SEMUA

cleans = []

for y in data2:
    try: # PAKAI INI KALAU DATA SUPER "KOTOR"
        cleans.append(int(y))
    except ValueError:
        pass # ABAIKAN SELAIN ANGKA / ABAIKAN ERROR KARNA DATA NON INTEGER 

print(cleans)

#------------------------------------------------------------------------

print("Advance Cleaning Simple")

clean2 = [int(x) for x in data2 if x.isdigit()] # PAKAI INI KALAU DATA DI LIST ANGKA BULAT SEMUA (TANPA DESIMAL ATAU NEGATIF)

print(clean2)

print("Matrix / List Dalam List")

matrix = [
    [1, 2, 3],
    [4, 5, 6]
]

print(matrix[1][2]) # AMBIL BARIS SATU KE DUA, INGAT ARRAY MULAI DARI 0, 1, 2 DAN SETERUSNYA

print("**BATAS**")

for row in matrix:
    for x in row:
        print(x)

print("**BATAS**")

flat = [x for row in matrix for x in row] # HASIL (ADALAH x PALING KIRI), SISANYA URUTKAN FUNGSI FOR IN-NYA

print(flat) 

#---------------------------------------------------------------------------

print("List Comprehension Serius")

suka = ["10", "20", "abc", "-5", "10.5"]

clear = [float(x) for x in suka if x.replace(".", "", 1).lstrip("-").isdigit()] # PIPELINE, REPLACE (GANTI TITIK JADI KOSONG, HANYA 1 TITIK JIKA DESIMAL JIKA BANYAK TITIK MAKA TANPA ANGKA) LSTRIP HAPUS STRIP "-" LALU ISDIGIT UNTUK MERAPIHKAN DATA

