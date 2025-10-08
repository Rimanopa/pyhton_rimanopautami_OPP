class Mahasiswa :
    
    # class variabel 
    jumlah_mahasiswa = 0 # untuk menghitung jumlah objek mahasiswa 

    # kontruktor dengan parameter
    def __init__(self , nama , nim , prodi) :
        # instance variabel / atribut objek
        self.nama = nama
        self.nim = nim
        self.prodi = prodi 
        # mengakses class variabel 
        Mahasiswa.jumlah_mahasiswa +=1 # jumlah_mahasiwa = jumlah_mahasiswa + 1
        print ("membuat objek mahasiswa ke -{Mahasiswa.jumlah_mahasiswa}, dengan nama{self.nama}")

# membuat objek 
mhs1 = Mahasiswa("ridho", "21020220", "PTI")
mhs2 = Mahasiswa("restu", "21212111", "PTI")

# menghitung total mahasiswa yang telah di buat
print("\ntotal mahasiswa : " + str(Mahasiswa.jumlah_mahasiswa))
