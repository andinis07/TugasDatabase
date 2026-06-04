from db_config import get_connection

try:
    conn = get_connection()
    if conn.is_connected():
        print("Koneksi ke database berhasil. Hore!")
    conn.close()
except Exception as e:
    print("Koneksi gagal, ada yang salah nih:", e)