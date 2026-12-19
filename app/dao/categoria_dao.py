from sqlalchemy import select
from app.extensions import db
from app.models import Categoria


class CategoriaDAO:
    @staticmethod
    def listar_todas() -> list[Categoria]:
        return list(db.session.scalars(select(Categoria).order_by(Categoria.nombre)).all())

    @staticmethod
    def obtener_por_id(categoria_id: int) -> Categoria | None:
        return db.session.get(Categoria, categoria_id)

    @staticmethod
    def guardar(categoria: Categoria) -> Categoria:
        db.session.add(categoria)
        db.session.commit()
        return categoria

    @staticmethod
    def eliminar(categoria: Categoria) -> None:
        db.session.delete(categoria)
        db.session.commit()
