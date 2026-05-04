nama = ["Asep", "Budi", "Cici", "Dedi"]
umur = ["20", "21", "abc", "23"]
nilai = ["80", "90", "??", "85"]

for i, (n, u, v) in enumerate(zip(nama, umur, nilai)):
    try:
        u = int(u)
        v = int(v)
    except:
        continue

    skor = v + (i * 10)
    print(i, n, u, v, skor)