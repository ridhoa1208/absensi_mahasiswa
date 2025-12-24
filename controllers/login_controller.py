from models.user_model import UserModel

class LoginController:
    def authenticate(self, username, password):
        if not username or not password:
            return None, "Username dan password wajib diisi"

        user = UserModel.login(username, password)

        if user:
            return user, None
        else:
            return None, "Username atau password salah"
