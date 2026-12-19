from sqlalchemy import select, or_
from app.extensions import db
from app.models import Usuario


class UsuarioDAO:
    @staticmethod
    def obtener_por_username(username: str) -> Usuario | None:
        return db.session.scalar(select(Usuario).where(Usuario.username == username))

    @staticmethod
    def obtener_por_username_o_email(username: str, email: str) -> Usuario | None:
        return db.session.scalar(
            select(Usuario).where(or_(Usuario.username == username, Usuario.email == email))
        )

    @staticmethod
    def crear(usuario: Usuario) -> Usuario:
        db.session.add(usuario)
        db.session.commit()
        return usuario
