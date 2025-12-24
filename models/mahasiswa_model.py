from config.database import get_connection

class MahasiswaModel:

    @staticmethod
    def get_all():
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT m.*, k.nama_kelas
            FROM mahasiswa m
            LEFT JOIN kelas k ON m.kelas_id = k.id
        """)
        data = cursor.fetchall()
        cursor.close()
        conn.close()
        return data

    @staticmethod
    def insert(nim, nama, kelas_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO mahasiswa (nim, nama, kelas_id) VALUES (%s, %s, %s)",
            (nim, nama, kelas_id)
        )
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def update(id, nim, nama, kelas_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE mahasiswa SET nim=%s, nama=%s, kelas_id=%s WHERE id=%s",
            (nim, nama, kelas_id, id)
        )
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def delete(id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "DELETE FROM mahasiswa WHERE id=%s",
            (id,)
        )
        conn.commit()
        cursor.close()
        conn.close()
        
    @staticmethod
    def count_all():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM mahasiswa")
        total = cursor.fetchone()[0]
        conn.close()
        return total

    @staticmethod
    def get_with_absensi_today():
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT m.nim, m.nama, k.nama_kelas,
                   CASE WHEN a.status IS NULL THEN 'Alpha' ELSE a.status END as status
            FROM mahasiswa m
            LEFT JOIN kelas k ON m.kelas_id = k.id
            LEFT JOIN absensi a ON m.id = a.mahasiswa_id AND a.tanggal = CURDATE()
            ORDER BY m.nim
        """)
        data = cursor.fetchall()
        conn.close()
        return data

