from flask import Flask, render_template
from config import Config
from app.extensions import db


def create_app() -> Flask:
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    from app.routes.auth_bp import auth_bp
    from app.routes.main_bp import main_bp
    from app.routes.categorias_bp import categorias_bp
    from app.routes.proveedores_bp import proveedores_bp
    from app.routes.insumos_bp import insumos_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(categorias_bp, url_prefix="/categorias")
    app.register_blueprint(proveedores_bp, url_prefix="/proveedores")
    app.register_blueprint(insumos_bp, url_prefix="/insumos")

    @app.errorhandler(404)
    def page_not_found(e):
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def internal_error(e):
        db.session.rollback()
        return render_template("errors/500.html"), 500

    return app
