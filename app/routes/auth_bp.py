from functools import wraps
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from app.services.auth_service import AuthService

auth_bp = Blueprint("auth", __name__)


def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if "usuario_id" not in session:
            flash("Debes iniciar sesión para acceder a esta sección.", "warning")
            return redirect(url_for("auth.login"))
        return f(*args, **kwargs)
    return decorated


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        usuario = AuthService.autenticar(username, password)
        if usuario:
            session["usuario_id"] = usuario.id
            session["username"] = usuario.username
            session["rol"] = usuario.rol
            session.permanent = True
            flash(f"Bienvenido/a, {usuario.username}.", "success")
            return redirect(url_for("main.dashboard"))
        flash("Usuario o contraseña incorrectos.", "danger")
    return render_template("auth/login.html")


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        ok, msg = AuthService.registrar(
            request.form.get("username", ""),
            request.form.get("email", ""),
            request.form.get("password", ""),
        )
        flash(msg, "success" if ok else "danger")
        if ok:
            return redirect(url_for("auth.login"))
    return render_template("auth/register.html")


@auth_bp.route("/logout")
def logout():
    session.clear()
    flash("Sesión cerrada correctamente.", "info")
    return redirect(url_for("auth.login"))
