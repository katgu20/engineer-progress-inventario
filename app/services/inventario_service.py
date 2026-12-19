from decimal import Decimal, InvalidOperation
from app.dao.insumo_dao import InsumoDAO
from app.models import InsumoTI


class InventarioService:
    @staticmethod
    def validar_y_construir_insumo(data: dict, insumo_existente: InsumoTI | None = None) -> tuple[InsumoTI | None, str | None]:
        sku = data.get("codigo_sku", "").strip().upper()
        marca = data.get("marca", "").strip()
        modelo = data.get("modelo", "").strip()
        nombre = data.get("nombre", "").strip()
        descripcion = data.get("descripcion", "").strip()
        ubicacion = data.get("ubicacion", "").strip() or "Depósito Central"

        if not sku or not marca or not modelo or not nombre:
            return None, "SKU, marca, modelo y nombre son obligatorios."

        existente_sku = InsumoDAO.obtener_por_sku(sku)
        if existente_sku and (insumo_existente is None or existente_sku.id != insumo_existente.id):
            return None, f"Ya existe un insumo con el SKU '{sku}'."

        try:
            precio = Decimal(str(data.get("precio_gs", "0")).replace(",", "."))
            if precio < 0:
                return None, "El precio no puede ser negativo."
        except InvalidOperation:
            return None, "El precio ingresado no es válido."

        try:
            stock = int(data.get("stock", 0))
            stock_minimo = int(data.get("stock_minimo", 3))
            if stock < 0 or stock_minimo < 0:
                return None, "El stock y el stock mínimo deben ser mayores o iguales a 0."
        except ValueError:
            return None, "El stock y el stock mínimo deben ser números enteros."

        try:
            categoria_id = int(data.get("categoria_id"))
            proveedor_id = int(data.get("proveedor_id"))
        except (TypeError, ValueError):
            return None, "Debe seleccionar una categoría y un proveedor válidos."

        insumo = insumo_existente or InsumoTI()
        insumo.codigo_sku = sku
        insumo.marca = marca
        insumo.modelo = modelo
        insumo.nombre = nombre
        insumo.descripcion = descripcion
        insumo.ubicacion = ubicacion
        insumo.precio_gs = precio
        insumo.stock = stock
        insumo.stock_minimo = stock_minimo
        insumo.categoria_id = categoria_id
        insumo.proveedor_id = proveedor_id
        insumo.activo = data.get("activo") in ("on", "true", "True", True, "1")

        return insumo, None
