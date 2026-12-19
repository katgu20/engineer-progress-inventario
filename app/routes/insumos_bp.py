from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.routes.auth_bp import login_required
from app.dao.insumo_dao import InsumoDAO
from app.dao.categoria_dao import CategoriaDAO
from app.dao.proveedor_dao import ProveedorDAO
from app.services.inventario_service import InventarioService

insumos_bp = Blueprint("insumos", __name__)


@insumos_bp.route("/")
@login_required
def listar():
    q = request.args.get("q", "").strip()
    cat_id = request.args.get("categoria_id", type=int)
    prov_id = request.args.get("proveedor_id", type=int)
    bajo_stock = request.args.get("bajo_stock") == "1"

    insumos = InsumoDAO.buscar(q=q, categoria_id=cat_id, proveedor_id=prov_id, bajo_stock=bajo_stock)
    categorias = CategoriaDAO.listar_todas()
    proveedores = ProveedorDAO.listar_todos()

    return render_template(
        "insumos/list.html",
        insumos=insumos,
        categorias=categorias,
        proveedores=proveedores,
        q=q,
        categoria_id=cat_id,
        proveedor_id=prov_id,
        bajo_stock=bajo_stock,
    )


@insumos_bp.route("/nuevo", methods=["GET", "POST"])
@login_required
def crear():
    categorias = CategoriaDAO.listar_todas()
    proveedores = ProveedorDAO.listar_todos()
    if request.method == "POST":
        insumo, error = InventarioService.validar_y_construir_insumo(request.form)
        if error:
            flash(error, "danger")
            return render_template("insumos/form.html", insumo=None, categorias=categorias, proveedores=proveedores)
        InsumoDAO.guardar(insumo)
        flash("Insumo registrado correctamente.", "success")
        return redirect(url_for("insumos.listar"))
    return render_template("insumos/form.html", insumo=None, categorias=categorias, proveedores=proveedores)


@insumos_bp.route("/<int:insumo_id>/editar", methods=["GET", "POST"])
@login_required
def editar(insumo_id: int):
    insumo = InsumoDAO.obtener_por_id(insumo_id)
    if not insumo:
        flash("Insumo no encontrado.", "warning")
        return redirect(url_for("insumos.listar"))

    categorias = CategoriaDAO.listar_todas()
    proveedores = ProveedorDAO.listar_todos()
    if request.method == "POST":
        insumo_actualizado, error = InventarioService.validar_y_construir_insumo(request.form, insumo)
        if error:
            flash(error, "danger")
            return render_template("insumos/form.html", insumo=insumo, categorias=categorias, proveedores=proveedores)
        InsumoDAO.guardar(insumo_actualizado)
        flash("Insumo actualizado correctamente.", "success")
        return redirect(url_for("insumos.listar"))
    return render_template("insumos/form.html", insumo=insumo, categorias=categorias, proveedores=proveedores)


@insumos_bp.route("/<int:insumo_id>/eliminar", methods=["POST"])
@login_required
def eliminar(insumo_id: int):
    insumo = InsumoDAO.obtener_por_id(insumo_id)
    if insumo:
        InsumoDAO.eliminar(insumo)
        flash("Insumo eliminado.", "info")
    return redirect(url_for("insumos.listar"))
