from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.routes.auth_bp import login_required
from app.dao.categoria_dao import CategoriaDAO
from app.models import Categoria
from app.extensions import db
categorias_bp = Blueprint("categorias", __name__)


@categorias_bp.route("/")
@login_required
def listar():
    categorias = CategoriaDAO.listar_todas()
    return render_template("categorias/list.html", categorias=categorias)


@categorias_bp.route("/nueva", methods=["GET", "POST"])
@login_required
def crear():
    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        descripcion = request.form.get("descripcion", "").strip()
        if not nombre:
            flash("El nombre de la categoría es obligatorio.", "danger")
            return render_template("categorias/form.html", categoria=None)
        try:
            CategoriaDAO.guardar(Categoria(nombre=nombre, descripcion=descripcion))
            flash("Categoría creada correctamente.", "success")
            return redirect(url_for("categorias.listar"))
        except Exception:
            flash("No se pudo crear la categoría (posible nombre duplicado).", "danger")
    return render_template("categorias/form.html", categoria=None)


@categorias_bp.route("/<int:categoria_id>/editar", methods=["GET", "POST"])
@login_required
def editar(categoria_id: int):
    categoria = CategoriaDAO.obtener_por_id(categoria_id)
    if not categoria:
        flash("Categoría no encontrada.", "warning")
        return redirect(url_for("categorias.listar"))

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        if not nombre:
            flash("El nombre es obligatorio.", "danger")
            return render_template("categorias/form.html", categoria=categoria)
        categoria.nombre = nombre
        categoria.descripcion = request.form.get("descripcion", "").strip() 
        try:
            CategoriaDAO.guardar(categoria)
        except Exception:
            db.session.rollback()
            flash("Ya existe otra categoria con ese nombre.", "danger")
            return render_template("categorias/form.html", categoria=categoria)
        flash("Categoria actualizada.", "success")


@categorias_bp.route("/<int:categoria_id>/eliminar", methods=["POST"])
@login_required
def eliminar(categoria_id: int):
    categoria = CategoriaDAO.obtener_por_id(categoria_id)
    if categoria:
        if categoria.insumos:
            flash("No se puede eliminar una categoría que tiene insumos asociados.", "warning")
        else:
            CategoriaDAO.eliminar(categoria)
            flash("Categoría eliminada.", "info")
    return redirect(url_for("categorias.listar"))
