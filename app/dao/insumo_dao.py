from sqlalchemy import select, or_, func
from app.extensions import db
from app.models import InsumoTI


class InsumoDAO:
    @staticmethod
    def buscar(q: str = "", categoria_id: int | None = None, proveedor_id: int | None = None, bajo_stock: bool = False) -> list[InsumoTI]:
        stmt = select(InsumoTI)
        if q:
            patron = f"%{q}%"
            stmt = stmt.where(
                or_(
                    InsumoTI.codigo_sku.ilike(patron),
                    InsumoTI.nombre.ilike(patron),
                    InsumoTI.marca.ilike(patron),
                    InsumoTI.modelo.ilike(patron),
                )
            )
        if categoria_id:
            stmt = stmt.where(InsumoTI.categoria_id == categoria_id)
        if proveedor_id:
            stmt = stmt.where(InsumoTI.proveedor_id == proveedor_id)
        if bajo_stock:
            stmt = stmt.where(InsumoTI.stock <= InsumoTI.stock_minimo)
        return list(db.session.scalars(stmt.order_by(InsumoTI.nombre)).all())

    @staticmethod
    def obtener_por_id(insumo_id: int) -> InsumoTI | None:
        return db.session.get(InsumoTI, insumo_id)

    @staticmethod
    def obtener_por_sku(sku: str) -> InsumoTI | None:
        return db.session.scalar(select(InsumoTI).where(InsumoTI.codigo_sku == sku))

    @staticmethod
    def guardar(insumo: InsumoTI) -> InsumoTI:
        db.session.add(insumo)
        db.session.commit()
        return insumo

    @staticmethod
    def eliminar(insumo: InsumoTI) -> None:
        db.session.delete(insumo)
        db.session.commit()

    @staticmethod
    def resumen_kpis() -> dict:
        total_insumos = db.session.scalar(select(func.count(InsumoTI.id))) or 0
        valor_total = db.session.scalar(select(func.sum(InsumoTI.precio_gs * InsumoTI.stock))) or 0
        bajo_stock = list(
            db.session.scalars(
                select(InsumoTI).where(InsumoTI.stock <= InsumoTI.stock_minimo).order_by(InsumoTI.stock)
            ).all()
        )
        return {
            "total_insumos": total_insumos,
            "valor_total": float(valor_total),
            "alertas_bajo_stock": bajo_stock,
        }
