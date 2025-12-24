from config.database import get_connection

class KelasModel:

    @staticmethod
    def get_all():
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM kelas")
        data = cursor.fetchall()
        cursor.close()
        conn.close()
        return data
