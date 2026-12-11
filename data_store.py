# Penyimpanan pusat untuk Sistem Pengelolaan Pesanan Pelanggan.
# Data contoh dipakai jika database_pesanan.txt belum ada.

daftar_produk = [
    {"id": "P01", "nama": "Buku Tulis", "harga": 15000, "stok": 10},
    {"id": "P02", "nama": "Pulpen", "harga": 5000, "stok": 20},
]

daftar_pelanggan = [
    {"id": "C01", "nama": "Andi", "hp": "08123456789"},
    {"id": "C02", "nama": "Sari", "hp": "08234567890"},
]

daftar_pesanan = [
    {
        "id_pesanan": "ORD-001",
        "id_pelanggan": "C01",
        "nama_pelanggan": "Andi",
        "items": [
            {"id_produk": "P01", "nama_produk": "Buku Tulis", "qty": 2, "subtotal": 30000},
        ],
        "total_bayar": 30000,
        "status": "Diproses",
    },
    {
        "id_pesanan": "ORD-002",
        "id_pelanggan": "C02",
        "nama_pelanggan": "Sari",
        "items": [
            {"id_produk": "P01", "nama_produk": "Buku Tulis", "qty": 1, "subtotal": 15000},
            {"id_produk": "P02", "nama_produk": "Pulpen", "qty": 3, "subtotal": 15000},
        ],
        "total_bayar": 30000,
        "status": "Selesai",
    },
]


def simpan_data():
    # Mode "w" menulis ulang seluruh data agar baris lama tidak menumpuk.
    # Kolom pertama menandai jenis baris. Setiap ITEM ditulis tepat setelah
    # PESANAN yang memilikinya, sebelum data pesanan berikutnya.
    with open("database_pesanan.txt", "w", encoding="utf-8") as file:
        for produk in daftar_produk:
            file.write(f"PRODUK|{produk['id']}|{produk['nama']}|{produk['harga']}|{produk['stok']}\n")

        for pelanggan in daftar_pelanggan:
            file.write(f"PELANGGAN|{pelanggan['id']}|{pelanggan['nama']}|{pelanggan['hp']}\n")

        for pesanan in daftar_pesanan:
            file.write(
                f"PESANAN|{pesanan['id_pesanan']}|{pesanan['id_pelanggan']}|"
                f"{pesanan['nama_pelanggan']}|{pesanan['total_bayar']}|{pesanan['status']}\n"
            )
            for item in pesanan["items"]:
                file.write(
                    f"ITEM|{item['id_produk']}|{item['nama_produk']}|"
                    f"{item['qty']}|{item['subtotal']}\n"
                )


def muat_data():
    # Baca ke list sementara. List pusat baru diperbarui setelah pembacaan selesai.
    produk_dari_file = []
    pelanggan_dari_file = []
    pesanan_dari_file = []

    try:
        with open("database_pesanan.txt", "r", encoding="utf-8") as file:
            for baris in file:
                kolom = baris.rstrip("\r\n").split("|")

                # Kolom angka dikembalikan menjadi int. Nomor HP tetap string
                # supaya angka nol di bagian depan tidak hilang.
                if kolom[0] == "PRODUK":
                    produk_dari_file.append({
                        "id": kolom[1], "nama": kolom[2],
                        "harga": int(kolom[3]), "stok": int(kolom[4]),
                    })
                elif kolom[0] == "PELANGGAN":
                    pelanggan_dari_file.append({
                        "id": kolom[1], "nama": kolom[2], "hp": kolom[3],
                    })
                elif kolom[0] == "PESANAN":
                    pesanan_dari_file.append({
                        "id_pesanan": kolom[1], "id_pelanggan": kolom[2],
                        "nama_pelanggan": kolom[3], "items": [],
                        "total_bayar": int(kolom[4]), "status": kolom[5],
                    })
                elif kolom[0] == "ITEM":
                    # Indeks -1 menunjuk pesanan terakhir yang dibaca.
                    pesanan_dari_file[-1]["items"].append({
                        "id_produk": kolom[1], "nama_produk": kolom[2],
                        "qty": int(kolom[3]), "subtotal": int(kolom[4]),
                    })
    except FileNotFoundError:
        # Saat pertama kali dijalankan, jangan menghapus data contoh.
        return

    # Ganti isi list tanpa membuat list pusat baru. Modul yang sudah memakai
    # list tersebut tetap melihat data terbaru, dan pemuatan ulang tidak menggandakan data.
    daftar_produk[:] = produk_dari_file
    daftar_pelanggan[:] = pelanggan_dari_file
    daftar_pesanan[:] = pesanan_dari_file


# Baca database saat data_store dijalankan atau pertama kali diimpor.
muat_data()


# ================================================================
# KONTRAK STRUKTUR DATA
# ================================================================
# Semua modul menggunakan list yang sama dari data_store. Ubah isi list,
# bukan mengganti variabel list dengan list baru. Panggil simpan_data()
# setelah penambahan, perubahan, atau penghapusan data.
#
# modul_produk.py - daftar_produk:
#   id (str), nama (str), harga (int), stok (int).
# modul_pelanggan.py - daftar_pelanggan:
#   id (str), nama (str), hp (str; simpan nol di depan).
# modul_transaksi.py - daftar_pesanan:
#   id_pesanan (str), id_pelanggan (str; merujuk id di daftar_pelanggan),
#   nama_pelanggan (str), items (list), total_bayar (int), status (str).
#   Setiap dictionary dalam items berisi id_produk (str; merujuk id di
#   daftar_produk), nama_produk (str), qty (int), dan subtotal (int).
#   subtotal = harga per unit x qty; total_bayar = jumlah semua subtotal.
# modul_laporan.py - baca daftar_pesanan untuk laporan transaksi; gunakan
#   daftar_produk dan daftar_pelanggan jika perlu melihat data induk.
#
# Nilai teks tidak boleh mengandung karakter | atau baris baru (\r, \n)
# karena karakter tersebut dipakai untuk memisahkan kolom dan baris.
# database_pesanan.txt dibaca dan ditulis di folder kerja program.
