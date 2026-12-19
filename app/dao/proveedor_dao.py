from sqlalchemy import select
from app.extensions import db
from app.models import Proveedor


class ProveedorDAO:
    @staticmethod
    def listar_todos() -> list[Proveedor]:
        return list(db.session.scalars(select(Proveedor).order_by(Proveedor.nombre)).all())

    @staticmethod
    def obtener_por_id(proveedor_id: int) -> Proveedor | None:
        return db.session.get(Proveedor, proveedor_id)

    @staticmethod
    def guardar(proveedor: Proveedor) -> Proveedor:
        db.session.add(proveedor)
        db.session.commit()
        return proveedor

    @staticmethod
    def eliminar(proveedor: Proveedor) -> None:
        db.session.delete(proveedor)
        db.session.commit()
