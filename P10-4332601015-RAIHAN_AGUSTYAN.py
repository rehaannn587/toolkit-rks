# Nama = Raihan Agustyan | NIM = 4332601015 | Kelas = RKS 1A Pagi

# Soal No. 1 - Tambahkan pilihan "3. Cek integritas berkas" ke menu, memakai fungsi hash berkas dari pekan IX.
# Jawab :

from pathlib import Path
import hashlib
import os.path

# Menentukan lokasi folder program
BASE_DIR = Path(__file__).resolve().parent

# ===== Memuat data ports.txt =====

def muat_ports():
    """Membaca ports.txt. Jika berkas tidak ada, kembalikan list kosong."""
    lokasi_ports = BASE_DIR / "ports.txt"

    try:
        with open(lokasi_ports, "r") as file:
            return [baris.strip() for baris in file if baris.strip()]

    except FileNotFoundError:
        print("ports.txt tidak ada, mulai dengan data kosong.")
        return []


# ===== FUNGSI 1 - VALIDASI PORT =====

def validasi_port(daftar_port):
    if not daftar_port:
        print("Belum ada port untuk dicek.")
        return

    port_valid = []
    lokasi_valid = BASE_DIR / "valid.txt"

    for teks in daftar_port:
        try:
            port = int(teks)

            if 1 <= port <= 65535:
                port_valid.append(port)
            else:
                print("Dilewati:", teks)

        except ValueError:
            print("Dilewati:", teks)

    with open(lokasi_valid, "w") as file:
        for port in port_valid:
            file.write(str(port) + "\n")

    print("Ditulis ke valid.txt:", port_valid)


# ===== FUNGSI 2 - MENAMPILKAN OS.PATH =====

def tampilkan_os_path():
    semua_nama = dir(os.path)
    hasil = []

    for nama in semua_nama:
        if "is" in nama:
            hasil.append(nama)

    hasil.sort()

    print("Nama os.path yang mengandung 'is':")
    print(hasil)


# =====================================
# FUNGSI HASH SHA-256
# =====================================

def hash_berkas(lokasi): # (lokasi) merupakan parameter yang berisi lokasi file
    """Menghitung hash SHA-256 dari sebuah berkas."""

    with open(lokasi, "rb") as file: # "rb" berarti membaca file dalam mode binary
        data = file.read() # 'file.read()' membaca seluruh isi file

    return hashlib.sha256(data).hexdigest() # 'hashlib.sha256()' melakukan proses hashing
                                            # '.hexdigest()' mengubah hasil hash menjadi teks hexadecimal


# ===== FUNGSI 3 - CEK INTEGRITAS BERKAS =====

def cek_integritas_berkas():
    lokasi_config = BASE_DIR / "config.txt"
    lokasi_baseline = BASE_DIR / "baseline.txt"

    try:
        hash_sekarang = hash_berkas(lokasi_config)

        if not lokasi_baseline.exists():
            with open(lokasi_baseline, "w") as file:
                file.write(hash_sekarang)

            print("Baseline berhasil dibuat.")
            print("SHA-256:", hash_sekarang[:16])

        else:
            with open(lokasi_baseline, "r") as file:
                hash_awal = file.read().strip()

            print("Baseline:", hash_awal[:16])
            print("Sekarang:", hash_sekarang[:16])

            if hash_awal != hash_sekarang:
                print("PERINGATAN: config.txt berubah!")
            else:
                print("config.txt tidak berubah.")

    except FileNotFoundError:
        print("Peringatan: config.txt tidak ditemukan!")


# =====================================
# MENU UTAMA
# =====================================

ports = muat_ports()   # data dimuat sekali saat program mulai

while True:
    print("\n========== TOOLKIT RKS ==========")
    print("1. Validasi port")
    print("2. Tampilkan nama modul os.path")
    print("3. Cek integritas berkas")
    print("0. Keluar")
    print("=================================")

    pilihan = input("Pilih [1/2/3/0]: ")

    if pilihan == "1":
        validasi_port(ports)

    elif pilihan == "2":
        tampilkan_os_path()

    elif pilihan == "3":
        cek_integritas_berkas()

    elif pilihan == "0":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak tersedia!")


# Soal No. 3 - Cari di cheat sheet cara menangani berkas yang tidak ada, lalu terapkan saat program memuat data (ports.txt).
# Jawab :

# Saya menerapkan penanganan kesalahan menggunakan try-except FileNotFoundError pada proses pembacaan berkas ports.txt dan config.txt.
# Dengan penanganan tersebut, apabila berkas tidak ditemukan, program akan menampilkan pesan peringatan sehingga tidak langsung berhenti akibat kesalahan tersebut.
