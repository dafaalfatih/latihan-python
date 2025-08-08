def tampilkan_header():
    print("=") * 30
    print("  HASIL BELANJA")
    print("=" * 30)

def hitung_subtotal(harga, jumlah):
    subtotal = 0
    for _ in range(jumlah):
        subtotal += harga
    return subtotal

def hitung_diskon(subtotal):
    if subtotal >= 500000:
        return 0.10  # 10%
    elif subtotal >= 200000:
        return 0.05  # 5%
    else:
        return 0.0

def tampilkan_struk(daftar_belanja):
    print("\n=== STRUK BELANJA ===")
    total = 0
    for item in daftar_belanja:
        nama, harga, jumlah, subtotal = item
        print(f"{nama:15} Rp{harga:<8} x {jumlah:<3} = Rp{subtotal}")
        total += subtotal

    diskon_persen = hitung_diskon(total)
    jumlah_diskon = int(total * diskon_persen)
    total_bayar = total - jumlah_diskon

    print("-" * 40)
    print(f"TOTAL               : Rp{total}")
    print(f"DISKON {int(diskon_persen*100)}%         : -Rp{jumlah_diskon}")
    print(f"TOTAL BAYAR         : Rp{total_bayar}")
    print("Terima kasih telah berbelanja!")

def kasir_cerdas_versi_fungsi():
    tampilkan_header()
    daftar_belanja = []

    while True:
        nama_barang = input("Nama barang (atau 'selesai'): ")
        if nama_barang.lower() == 'selesai':
            break

        try:
            harga = int(input("Harga satuan  : Rp"))
            jumlah = int(input("Jumlah beli   : "))
        except ValueError:
            print("Input harus angka. Coba lagi.\n")
            continue

        subtotal = hitung_subtotal(harga, jumlah)
        daftar_belanja.append((nama_barang, harga, jumlah, subtotal))
        print(f"Subtotal barang ini: Rp{subtotal}\n")

    if daftar_belanja:
        tampilkan_struk(daftar_belanja)
    else:
        print("Tidak ada barang yang dibeli.")

# Jalankan program
kasir_cerdas_versi_fungsi()    