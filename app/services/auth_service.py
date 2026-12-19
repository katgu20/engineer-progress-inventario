from werkzeug.security import generate_password_hash, check_password_hash
from app.dao.usuario_dao import UsuarioDAO
from app.models import Usuario


class AuthService:
    @staticmethod
    def registrar(username: str, email: str, password: str) -> tuple[bool, str]:
        username = username.strip()
        email = email.strip().lower()
        if not username or not email or not password:
            return False, "Todos los campos son obligatorios."
        if len(password) < 6:
            return False, "La contraseña debe tener al menos 6 caracteres."
        if UsuarioDAO.obtener_por_username_o_email(username, email):
            return False, "El usuario o correo ya está registrado."

        nuevo = Usuario(
            username=username,
            email=email,
            password_hash=generate_password_hash(password),
            rol="operador",
        )
        UsuarioDAO.crear(nuevo)
        return True, "Usuario registrado con éxito."

    @staticmethod
    def autenticar(username: str, password: str) -> Usuario | None:
        usuario = UsuarioDAO.obtener_por_username(username.strip())
        if usuario and check_password_hash(usuario.password_hash, password):
            return usuario
        return None
