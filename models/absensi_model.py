from config.database import get_connection


class AbsensiModel:

    @staticmethod
    def sudah_absen(nim, tanggal):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM absensi a JOIN mahasiswa m ON a.mahasiswa_id = m.id WHERE m.nim=%s AND a.tanggal=%s",
            (nim, tanggal)
        )
        data = cursor.fetchone()
        conn.close()
        return data is not None

    @staticmethod
    def simpan_absensi(nim, tanggal):
        conn = get_connection()
        cursor = conn.cursor()
        # Get mahasiswa_id from nim
        cursor.execute("SELECT id FROM mahasiswa WHERE nim=%s", (nim,))
        mahasiswa = cursor.fetchone()
        if not mahasiswa:
            conn.close()
            raise ValueError("Mahasiswa dengan NIM tersebut tidak ditemukan")
        mahasiswa_id = mahasiswa[0]
        cursor.execute(
            "INSERT INTO absensi (mahasiswa_id, tanggal, waktu) VALUES (%s, %s, CURTIME())",
            (mahasiswa_id, tanggal)
        )
        conn.commit()
        conn.close()

    @staticmethod
    def simpan_absensi_manual(nim, tanggal, status):
        """
        Simpan absensi manual dengan status tertentu (Izin/Sakit)
        """
        if status not in ['Izin', 'Sakit']:
            raise ValueError("Status harus 'Izin' atau 'Sakit'")

        conn = get_connection()
        cursor = conn.cursor()

        # Check if student already has attendance for today
        cursor.execute("SELECT id FROM mahasiswa WHERE nim=%s", (nim,))
        mahasiswa = cursor.fetchone()
        if not mahasiswa:
            conn.close()
            raise ValueError("Mahasiswa dengan NIM tersebut tidak ditemukan")

        mahasiswa_id = mahasiswa[0]

        # Check if already has attendance today
        cursor.execute(
            "SELECT id FROM absensi WHERE mahasiswa_id=%s AND tanggal=%s",
            (mahasiswa_id, tanggal)
        )
        existing = cursor.fetchone()

        if existing:
            # Update existing record
            cursor.execute(
                "UPDATE absensi SET status=%s, waktu=CURTIME(), metode='Manual' WHERE id=%s",
                (status, existing[0])
            )
        else:
            # Insert new record
            cursor.execute(
                "INSERT INTO absensi (mahasiswa_id, tanggal, waktu, status, metode) VALUES (%s, %s, CURTIME(), %s, 'Manual')",
                (mahasiswa_id, tanggal, status)
            )

        conn.commit()
        conn.close()

    @staticmethod
    def get_all():
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT m.nim, a.tanggal, a.status, a.waktu
            FROM absensi a
            JOIN mahasiswa m ON a.mahasiswa_id = m.id
            ORDER BY a.tanggal DESC
        """)
        data = cursor.fetchall()
        conn.close()
        return data

    @staticmethod
    def statistik_hari_ini():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT COUNT(*)
            FROM absensi
            WHERE tanggal = CURDATE()
        """)
        total = cursor.fetchone()[0]
        conn.close()
        return total

    @staticmethod
    def total_absensi():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM absensi")
        total = cursor.fetchone()[0]
        conn.close()
        return total

    @staticmethod
    def absensi_per_hari():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT tanggal, COUNT(*) as jumlah
            FROM absensi
            GROUP BY tanggal
            ORDER BY tanggal
        """)
        data = cursor.fetchall()
        conn.close()
        return data

    @staticmethod
    def distribusi_status():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT status, COUNT(*)
            FROM absensi
            GROUP BY status
        """)
        data = cursor.fetchall()
        conn.close()
        return data

    @staticmethod
    def absensi_hari_ini():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT COUNT(*) FROM absensi
            WHERE tanggal = CURDATE()
        """)
        total = cursor.fetchone()[0]
        conn.close()
        return total

