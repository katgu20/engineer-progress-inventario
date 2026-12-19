from decimal import Decimal
from sqlalchemy import String, Integer, Numeric, Boolean, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.extensions import db


class Usuario(db.Model):
    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String(80), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(String(150), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    rol: Mapped[str] = mapped_column(String(20), nullable=False, default="operador")


class Categoria(db.Model):
    __tablename__ = "categorias"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    nombre: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    descripcion: Mapped[str] = mapped_column(Text, nullable=True)

    insumos: Mapped[list["InsumoTI"]] = relationship(
        back_populates="categoria", cascade="all, delete-orphan"
    )


class Proveedor(db.Model):
    __tablename__ = "proveedores"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    nombre: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    contacto: Mapped[str] = mapped_column(String(100), nullable=True)
    telefono: Mapped[str] = mapped_column(String(40), nullable=True)
    email: Mapped[str] = mapped_column(String(150), nullable=True)
    direccion: Mapped[str] = mapped_column(String(200), nullable=True)

    insumos: Mapped[list["InsumoTI"]] = relationship(back_populates="proveedor")


class InsumoTI(db.Model):
    __tablename__ = "insumos_ti"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    codigo_sku: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    marca: Mapped[str] = mapped_column(String(80), nullable=False)
    modelo: Mapped[str] = mapped_column(String(100), nullable=False)
    nombre: Mapped[str] = mapped_column(String(150), nullable=False)
    descripcion: Mapped[str] = mapped_column(Text, nullable=True)
    ubicacion: Mapped[str] = mapped_column(String(80), nullable=True, default="Depósito Central")
    precio_gs: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)
    stock: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    stock_minimo: Mapped[int] = mapped_column(Integer, nullable=False, default=3)
    activo: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    categoria_id: Mapped[int] = mapped_column(ForeignKey("categorias.id"), nullable=False)
    proveedor_id: Mapped[int] = mapped_column(ForeignKey("proveedores.id"), nullable=False)

    categoria: Mapped["Categoria"] = relationship(back_populates="insumos")
    proveedor: Mapped["Proveedor"] = relationship(back_populates="insumos")
