from config.database import get_connection

class DosenModel:
    @staticmethod
    def get_all():
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT d.id, d.nidn, d.nama, u.username
            FROM dosen d
            LEFT JOIN users u ON u.username = d.nidn
        """)
        data = cursor.fetchall()
        conn.close()
        return data

    @staticmethod
    def get_by_id(id):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT d.id, d.nidn, d.nama, u.username, u.password
            FROM dosen d
            LEFT JOIN users u ON u.username = d.nidn
            WHERE d.id = %s
        """, (id,))
        data = cursor.fetchone()
        conn.close()
        return data

    @staticmethod
    def create(nidn, nama, username, password):
        conn = get_connection()
        cursor = conn.cursor()
        try:
            # Insert into dosen
            cursor.execute("INSERT INTO dosen (nidn, nama) VALUES (%s, %s)", (nidn, nama))
            dosen_id = cursor.lastrowid
            # Insert into users
            cursor.execute("INSERT INTO users (username, password, role) VALUES (%s, %s, 'dosen')", (username, password))
            conn.commit()
            return True, "Dosen berhasil ditambahkan"
        except Exception as e:
            conn.rollback()
            return False, str(e)
        finally:
            conn.close()

    @staticmethod
    def update(id, nidn, nama, username, password):
        conn = get_connection()
        cursor = conn.cursor()
        try:
            # Update dosen
            cursor.execute("UPDATE dosen SET nidn=%s, nama=%s WHERE id=%s", (nidn, nama, id))
            # Update users
            cursor.execute("UPDATE users SET username=%s, password=%s WHERE username=(SELECT nidn FROM dosen WHERE id=%s)", (username, password, id))
            conn.commit()
            return True, "Dosen berhasil diupdate"
        except Exception as e:
            conn.rollback()
            return False, str(e)
        finally:
            conn.close()

    @staticmethod
    def delete(id):
        conn = get_connection()
        cursor = conn.cursor()
        try:
            # Get nidn
            cursor.execute("SELECT nidn FROM dosen WHERE id=%s", (id,))
            nidn = cursor.fetchone()[0]
            # Delete from users
            cursor.execute("DELETE FROM users WHERE username=%s", (nidn,))
            # Delete from dosen
            cursor.execute("DELETE FROM dosen WHERE id=%s", (id,))
            conn.commit()
            return True, "Dosen berhasil dihapus"
        except Exception as e:
            conn.rollback()
            return False, str(e)
        finally:
            conn.close()
