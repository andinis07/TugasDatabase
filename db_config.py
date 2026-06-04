import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",       # Username bawaan XAMPP biasanya root
        password="",       # Password bawaan XAMPP biasanya kosong
        database="dbakademik" # Nama database yang kita buat tadi
    )