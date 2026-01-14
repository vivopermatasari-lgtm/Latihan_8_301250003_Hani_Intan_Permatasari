def linear_search(data, target):
    """
    Linear Search: Mencari elemen secara berurutan dari awal hingga akhir
    
    Parameter:
    data (list): list data
    target: elemen yang dicari
    
    Return:
    dict: informasi hasil pencarian
    """
    hasil = {
        'ditemukan': False,
        'indeks': [],
        'jumlah_perbandingan': 0
    }
    
    print(f"\n--- Proses Linear Search untuk nilai {target} ---")
    
    for i in range(len(data)):
        hasil['jumlah_perbandingan'] += 1
        print(f"Langkah {i+1}: Membandingkan data[{i}] = {data[i]} dengan {target}", end="")
        
        if data[i] == target:
            hasil['ditemukan'] = True
            hasil['indeks'].append(i)
            print(" → COCOK! ✓")
        else:
            print(" → Tidak cocok")
    
    return hasil


def bubble_sort(data):
    """
    Bubble Sort: Mengurutkan data dengan membandingkan elemen bersebelahan
    
    Parameter:
    data (list): list data yang akan diurutkan
    
    Return:
    dict: informasi hasil pengurutan
    """
    n = len(data)
    data_copy = data.copy()
    jumlah_swap = 0
    jumlah_perbandingan = 0
    langkah = []
    
    print("\n--- Proses Bubble Sort ---")
    print(f"Data awal: {data_copy}\n")
    
    for i in range(n):
        ada_swap = False
        print(f"Iterasi {i+1}:")
        
        for j in range(0, n-i-1):
            jumlah_perbandingan += 1
            print(f"  Bandingkan {data_copy[j]} dengan {data_copy[j+1]}", end="")
            
            if data_copy[j] > data_copy[j+1]:
                # Tukar posisi
                data_copy[j], data_copy[j+1] = data_copy[j+1], data_copy[j]
                jumlah_swap += 1
                ada_swap = True
                print(f" → Tukar! {data_copy}")
            else:
                print(" → Tidak perlu tukar")
        
        langkah.append(data_copy.copy())
        print(f"  Hasil iterasi {i+1}: {data_copy}\n")
        
        # Jika tidak ada pertukaran, data sudah terurut
        if not ada_swap:
            print("  Data sudah terurut, proses dihentikan.")
            break
    
    hasil = {
        'data_terurut': data_copy,
        'jumlah_swap': jumlah_swap,
        'jumlah_perbandingan': jumlah_perbandingan,
        'langkah': langkah
    }
    
    return hasil


def tampilkan_data(data, judul="Data"):
    """Menampilkan data dengan format rapi"""
    print(f"\n{'='*60}")
    print(f"{judul}")
    print(f"{'='*60}")
    print(f"Isi data  : {data}")
    print(f"Jumlah    : {len(data)} elemen")
    if len(data) > 0:
        print(f"Nilai min : {min(data)}")
        print(f"Nilai max : {max(data)}")
        print(f"Rata-rata : {sum(data)/len(data):.2f}")
    print(f"{'='*60}")


def main():
    print("=" * 60)
    print(" PROGRAM LINEAR SEARCH & BUBBLE SORT")
    print(" Implementasi Algoritma Pencarian dan Pengurutan")
    print("=" * 60)
    
    # Input data nilai
    print("\n[1] INPUT DATA NILAI")
    print("-" * 60)
    print("Masukkan data nilai (pisahkan dengan spasi):")
    print("Contoh: 85 72 90 65 78 88 92 70")
    
    while True:
        try:
            input_data = input("\nInput nilai: ")
            data = [int(x) for x in input_data.split()]
            
            if len(data) == 0:
                print("Error: Data tidak boleh kosong!")
                continue
            
            break
        except ValueError:
            print("Error: Masukkan hanya angka yang dipisahkan spasi!")
    
    # Tampilkan data asli
    tampilkan_data(data, "DATA ASLI")
    
    # Pengurutan dengan Bubble Sort
    print("\n" + "=" * 60)
    print("[2] PENGURUTAN DATA DENGAN BUBBLE SORT")
    print("=" * 60)
    
    hasil_sort = bubble_sort(data)
    
    print("\n" + "-" * 60)
    print("RINGKASAN BUBBLE SORT:")
    print("-" * 60)
    print(f"Data asli        : {data}")
    print(f"Data terurut     : {hasil_sort['data_terurut']}")
    print(f"Jumlah swap      : {hasil_sort['jumlah_swap']}")
    print(f"Jumlah perbandingan: {hasil_sort['jumlah_perbandingan']}")
    print("-" * 60)
    
    # Tampilkan data terurut
    tampilkan_data(hasil_sort['data_terurut'], "DATA SETELAH DIURUTKAN")
    
    # Pencarian dengan Linear Search
    print("\n" + "=" * 60)
    print("[3] PENCARIAN DATA DENGAN LINEAR SEARCH")
    print("=" * 60)
    
    while True:
        print("\nMasukkan nilai yang ingin dicari (atau ketik 'selesai' untuk keluar):")
        cari = input("Cari nilai: ")
        
        if cari.lower() == 'selesai':
            break
        
        try:
            target = int(cari)
        except ValueError:
            print("Error: Masukkan angka yang valid!")
            continue
        
        # Lakukan pencarian pada data yang sudah terurut
        hasil_cari = linear_search(hasil_sort['data_terurut'], target)
        
        # Tampilkan hasil pencarian
        print("\n" + "-" * 60)
        print("HASIL PENCARIAN:")
        print("-" * 60)
        
        if hasil_cari['ditemukan']:
            print(f"Status           : ✓ DITEMUKAN")
            print(f"Nilai dicari     : {target}")
            print(f"Jumlah kemunculan: {len(hasil_cari['indeks'])}")
            print(f"Indeks           : {hasil_cari['indeks']}")
            print(f"Jumlah perbandingan: {hasil_cari['jumlah_perbandingan']}")
            
            print(f"\nDetail posisi:")
            for idx in hasil_cari['indeks']:
                print(f"  - Posisi ke-{idx}: nilai = {hasil_sort['data_terurut'][idx]}")
        else:
            print(f"Status           : ✗ TIDAK DITEMUKAN")
            print(f"Nilai dicari     : {target}")
            print(f"Jumlah perbandingan: {hasil_cari['jumlah_perbandingan']}")
            print(f"Keterangan       : Nilai {target} tidak ada dalam data")
        
        print("-" * 60)
    
    # Tampilan ringkasan akhir
    print("\n" + "=" * 60)
    print(" RINGKASAN PROGRAM")
    print("=" * 60)
    print(f"Total data        : {len(data)} nilai")
    print(f"Data asli         : {data}")
    print(f"Data terurut      : {hasil_sort['data_terurut']}")
    print(f"Algoritma sorting : Bubble Sort")
    print(f"Algoritma search  : Linear Search")
    print("=" * 60)
    print("Terima kasih telah menggunakan program ini!")
    print("=" * 60)


if __name__ == "__main__":
    main()