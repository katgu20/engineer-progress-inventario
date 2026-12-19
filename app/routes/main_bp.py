from flask import Blueprint, render_template
from app.routes.auth_bp import login_required
from app.dao.insumo_dao import InsumoDAO
from app.dao.categoria_dao import CategoriaDAO
from app.dao.proveedor_dao import ProveedorDAO

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
@login_required
def dashboard():
    kpis = InsumoDAO.resumen_kpis()
    total_categorias = len(CategoriaDAO.listar_todas())
    total_proveedores = len(ProveedorDAO.listar_todos())
    return render_template(
        "main/dashboard.html",
        kpis=kpis,
        total_categorias=total_categorias,
        total_proveedores=total_proveedores,
    )
