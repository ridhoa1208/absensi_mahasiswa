from config.database import get_connection

class UserModel:
    @staticmethod
    def login(username, password):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM users WHERE username=%s AND password=%s",
            (username, password)
        )
        user = cursor.fetchone()

        cursor.close()
        conn.close()
        return user

    @staticmethod
    def count_dosen():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM users WHERE role='dosen'")
        total = cursor.fetchone()[0]
        conn.close()
        return total
