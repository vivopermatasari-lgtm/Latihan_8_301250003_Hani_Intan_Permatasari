def cari_elemen(data, target):
    """
    Mencari elemen dalam list
    
    Parameter:
    data (list): list data
    target: elemen yang dicari
    
    Return:
    int: indeks elemen jika ditemukan, -1 jika tidak ditemukan
    """
    try:
        indeks = data.index(target)
        return indeks
    except ValueError:
        return -1


def cari_elemen_semua(data, target):
    """
    Mencari semua kemunculan elemen dalam list
    
    Parameter:
    data (list): list data
    target: elemen yang dicari
    
    Return:
    list: list berisi semua indeks elemen yang ditemukan
    """
    indeks_list = []
    for i in range(len(data)):
        if data[i] == target:
            indeks_list.append(i)
    return indeks_list


def urutkan_data(data, ascending=True):
    """
    Mengurutkan data
    
    Parameter:
    data (list): list data yang akan diurutkan
    ascending (bool): True untuk ascending, False untuk descending
    
    Return:
    list: list yang sudah diurutkan
    """
    return sorted(data, reverse=not ascending)


def tampilkan_list(data, judul="List"):
    """
    Menampilkan isi list dengan format rapi
    """
    print(f"\n{judul}:")
    print(f"Isi: {data}")
    print(f"Jumlah elemen: {len(data)}")


def main():
    print("=" * 60)
    print("PROGRAM PENCARIAN DAN PENGURUTAN LIST")
    print("=" * 60)
    
    # Input data dari pengguna
    print("\nMasukkan data (pisahkan dengan spasi):")
    print("Contoh: 5 2 8 1 9 3 7")
    input_data = input("Input: ")
    
    # Konversi input ke list
    try:
        # Coba konversi ke angka terlebih dahulu
        data = [int(x) for x in input_data.split()]
    except ValueError:
        # Jika gagal, gunakan sebagai string
        data = input_data.split()
    
    # Tampilkan data asli
    tampilkan_list(data, "Data Asli")
    
    # Pengurutan data
    print("\n" + "-" * 60)
    print("PENGURUTAN DATA")
    print("-" * 60)
    print("Pilih jenis pengurutan:")
    print("1. Ascending (Kecil ke Besar)")
    print("2. Descending (Besar ke Kecil)")
    
    pilihan_urut = input("Pilihan (1/2): ")
    
    if pilihan_urut == "1":
        data_terurut = urutkan_data(data, ascending=True)
        tampilkan_list(data_terurut, "Data Terurut (Ascending)")
    elif pilihan_urut == "2":
        data_terurut = urutkan_data(data, ascending=False)
        tampilkan_list(data_terurut, "Data Terurut (Descending)")
    else:
        print("Pilihan tidak valid! Menggunakan ascending.")
        data_terurut = urutkan_data(data, ascending=True)
        tampilkan_list(data_terurut, "Data Terurut (Ascending)")
    
    # Pencarian elemen setelah pengurutan
    print("\n" + "-" * 60)
    print("PENCARIAN ELEMEN (Setelah Pengurutan)")
    print("-" * 60)
    
    while True:
        print("\nMasukkan elemen yang ingin dicari (ketik 'selesai' untuk keluar):")
        cari = input("Cari: ")
        
        if cari.lower() == 'selesai':
            break
        
        # Konversi ke tipe data yang sesuai
        try:
            if isinstance(data_terurut[0], int):
                target = int(cari)
            else:
                target = cari
        except (ValueError, IndexError):
            target = cari
        
        # Cari elemen
        indeks_list = cari_elemen_semua(data_terurut, target)
        
        if len(indeks_list) > 0:
            print(f"✓ Elemen '{target}' DITEMUKAN!")
            print(f"  Jumlah kemunculan: {len(indeks_list)}")
            print(f"  Indeks: {indeks_list}")
            
            # Tampilkan posisi dalam list
            for idx in indeks_list:
                print(f"  Posisi {idx}: {data_terurut[idx]}")
        else:
            print(f"✗ Elemen '{target}' TIDAK DITEMUKAN dalam list.")
    
    print("\n" + "=" * 60)
    print("Terima kasih telah menggunakan program ini!")
    print("=" * 60)


# Program 1: Pencarian Elemen Sederhana
def program_pencarian():
    print("\n=== PROGRAM 1: PENCARIAN ELEMEN ===\n")
    
    data = [5, 2, 8, 1, 9, 3, 7, 2, 6]
    print(f"Data: {data}")
    
    cari = int(input("Masukkan angka yang dicari: "))
    
    indeks = cari_elemen(data, cari)
    
    if indeks != -1:
        print(f"Elemen {cari} ditemukan di indeks {indeks}")
    else:
        print(f"Elemen {cari} tidak ditemukan")


# Program 2: Pengurutan Sederhana
def program_pengurutan():
    print("\n=== PROGRAM 2: PENGURUTAN DATA ===\n")
    
    print("Masukkan angka (pisahkan dengan spasi):")
    input_data = input("Input: ")
    data = [int(x) for x in input_data.split()]
    
    print(f"\nData asli: {data}")
    
    data_ascending = urutkan_data(data, ascending=True)
    print(f"Ascending: {data_ascending}")
    
    data_descending = urutkan_data(data, ascending=False)
    print(f"Descending: {data_descending}")


if __name__ == "__main__":
    print("Pilih program yang ingin dijalankan:")
    print("1. Pencarian Elemen (Sederhana)")
    print("2. Pengurutan Data (Sederhana)")
    print("3. Program Lengkap (Pengurutan + Pencarian)")
    
    pilihan = input("\nPilihan (1/2/3): ")
    
    if pilihan == "1":
        program_pencarian()
    elif pilihan == "2":
        program_pengurutan()
    elif pilihan == "3":
        main()
    else:
        print("Pilihan tidak valid! Menjalankan program lengkap.")
        main()