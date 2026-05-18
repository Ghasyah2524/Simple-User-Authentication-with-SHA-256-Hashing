import hashlib
import hmac

# Database sederhana
database_user = {}   # format: {username: hash_password}

# Fungsi hashing SHA-256
def hitung_hash(password):
    return hashlib.sha256(password.encode('utf-8')).hexdigest()

# Registrasi
def registrasi_user():
    print("\n=== MENU REGISTRASI USER ===")
    username = input("Masukkan Username Baru: ").strip()

    if not username or username in database_user:
        print("Status: Registrasi Gagal! Username kosong atau sudah terdaftar.")
        return

    password = input("Masukkan Password Baru: ")

    if not password:
        print("Status: Registrasi Gagal! Password tidak boleh kosong.")
        return

    password_hash = hitung_hash(password)

    # Simpan username dan hash
    database_user[username] = password_hash

    print("\n--- DATA REGISTRASI ---")
    print(f"Username     : {username}")
    print(f"Hash SHA-256 : {password_hash}")
    print("-----------------------")
    print("Status: Registrasi Berhasil!")

# Login
def login_user():
    print("\n=== MENU LOGIN USER ===")
    username = input("Masukkan Username: ").strip()
    password = input("Masukkan Password: ")

    if username not in database_user:
        print("Status Login: GAGAL! Username tidak ditemukan.")
        return

    input_hash = hitung_hash(password)
    hash_tersimpan = database_user[username]

    print("\n--- PROSES VERIFIKASI ---")
    print(f"Hash Input    : {input_hash}")
    print(f"Hash Database : {hash_tersimpan}")
    print("-------------------------")

    if hmac.compare_digest(input_hash, hash_tersimpan):
        print(f"Status Login: BERHASIL! Selamat datang, {username}.")
    else:
        print("Status Login: GAGAL! Password salah.")

# Program utama
if __name__ == "__main__":
    while True:
        print("\n======================")
        print(" SISTEM LOGIN SHA-256 ")
        print("======================")
        print("1. Registrasi")
        print("2. Login")
        print("3. Keluar")

        pilihan = input("Pilih menu (1-3): ").strip()

        if pilihan == "1":
            registrasi_user()

        elif pilihan == "2":
            login_user()

        elif pilihan == "3":
            print("Program selesai.")
            break

        else:
            print("Pilihan tidak valid.")
