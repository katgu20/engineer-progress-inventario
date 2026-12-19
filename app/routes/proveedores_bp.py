from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.routes.auth_bp import login_required
from app.dao.proveedor_dao import ProveedorDAO
from app.models import Proveedor
from app.extensions import db
proveedores_bp = Blueprint("proveedores", __name__)


@proveedores_bp.route("/")
@login_required
def listar():
    proveedores = ProveedorDAO.listar_todos()
    return render_template("proveedores/list.html", proveedores=proveedores)


@proveedores_bp.route("/nuevo", methods=["GET", "POST"])
@login_required
def crear():
    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        if not nombre:
            flash("El nombre del proveedor es obligatorio.", "danger")
            return render_template("proveedores/form.html", proveedor=None)
        prov = Proveedor(
            nombre=nombre,
            contacto=request.form.get("contacto", "").strip(),
            telefono=request.form.get("telefono", "").strip(),
            email=request.form.get("email", "").strip(),
            direccion=request.form.get("direccion", "").strip(),
        )
        try:
            ProveedorDAO.guardar(prov)
            flash("Proveedor registrado correctamente.", "success")
            return redirect(url_for("proveedores.listar"))
        except Exception:
            flash("No se pudo registrar el proveedor (posible nombre duplicado).", "danger")
    return render_template("proveedores/form.html", proveedor=None)


@proveedores_bp.route("/<int:proveedor_id>/editar", methods=["GET", "POST"])
@login_required
def editar(proveedor_id: int):
    proveedor = ProveedorDAO.obtener_por_id(proveedor_id)
    if not proveedor:
        flash("Proveedor no encontrado.", "warning")
        return redirect(url_for("proveedores.listar"))

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        if not nombre:
            flash("El nombre es obligatorio.", "danger")
            return render_template("proveedores/form.html", proveedor=proveedor)
        proveedor.nombre = nombre
        proveedor.contacto = request.form.get("contacto", "").strip()
        proveedor.telefono = request.form.get("telefono", "").strip()
        proveedor.email = request.form.get("email", "").strip()
        proveedor.direccion = request.form.get("direccion", "").strip()
        try:
            ProveedorDAO.guardar(proveedor)
        except Exception: 
            db.session.rollback()
            flash("Ya existe otro proveedor con ese nombre.", "danger")
            return render_template("proveedores/form.html", proveedor=proveedor)
        flash("Proveedor actualizado.", "success")
        return redirect(url_for("proveedores.listar"))
    return render_template("proveedores/form.html", proveedor=proveedor)


@proveedores_bp.route("/<int:proveedor_id>/eliminar", methods=["POST"])
@login_required
def eliminar(proveedor_id: int):
    proveedor = ProveedorDAO.obtener_por_id(proveedor_id)
    if proveedor:
        if proveedor.insumos:
            flash("No se puede eliminar un proveedor con insumos asociados.", "warning")
        else:
            ProveedorDAO.eliminar(proveedor)
            flash("Proveedor eliminado.", "info")
    return redirect(url_for("proveedores.listar"))
