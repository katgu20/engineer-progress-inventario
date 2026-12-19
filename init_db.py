from decimal import Decimal
from werkzeug.security import generate_password_hash
from app import create_app
from app.extensions import db
from app.models import Usuario, Categoria, Proveedor, InsumoTI

app = create_app() 

with app.app_context():
    db.create_all()

    if not db.session.query(Usuario).filter_by(username="kgutierrez").first():
        admin = Usuario(
            username="kgutierrez",
            email="katymica1@gmail.com",
            password_hash=generate_password_hash("Admin123!"),
            rol="admin",
        )

        cat_routers = Categoria(nombre="Routers", descripcion="Enrutadores empresariales y de borde")
        cat_switches = Categoria(nombre="Switches", descripcion="Switches administrables L2/L3 y PoE")
        cat_ap = Categoria(nombre="Access Points", descripcion="Puntos de acceso inalámbricos Wi-Fi 6")
        cat_cableado = Categoria(nombre="Cableado y Racks", descripcion="UTP Cat6, fibra óptica, patch panels y racks")

        prov_cisco = Proveedor(
            nombre="Cisco Partner PY",
            contacto="Departamento Comercial",
            telefono="021-555-0101",
            email="ventas@ciscopy.local",
            direccion="Asunción, Paraguay",
        )
        prov_ubnt = Proveedor(
            nombre="Ubiquiti / MikroTik Mayorista",
            contacto="Área de Distribución",
            telefono="021-555-0202",
            email="distribucion@netpy.local",
            direccion="Asunción, Paraguay",
        )

        db.session.add_all([admin, cat_routers, cat_switches, cat_ap, cat_cableado, prov_cisco, prov_ubnt])
        db.session.flush()

        insumos = [
            InsumoTI(
                codigo_sku="EP-RTR-001",
                marca="MikroTik",
                modelo="RB4011iGS+RM",
                nombre="Router Gigabit 10 Puertos + SFP+",
                descripcion="Enrutador de alto rendimiento para redes corporativas",
                ubicacion="Estante A-1",
                precio_gs=Decimal("1850000.00"),
                stock=6,
                stock_minimo=2,
                categoria_id=cat_routers.id,
                proveedor_id=prov_ubnt.id,
            ),
            InsumoTI(
                codigo_sku="EP-SW-001",
                marca="Cisco",
                modelo="CBS350-24P-4G",
                nombre="Switch Administrable 24p PoE+ Gigabit",
                descripcion="Switch capa 2/3 con 24 puertos PoE+ y 4 uplinks SFP",
                ubicacion="Estante B-2",
                precio_gs=Decimal("4200000.00"),
                stock=4,
                stock_minimo=2,
                categoria_id=cat_switches.id,
                proveedor_id=prov_cisco.id,
            ),
            InsumoTI(
                codigo_sku="EP-AP-001",
                marca="Cisco",
                modelo="Catalyst 9115AXI",
                nombre="Access Point Wi-Fi 6 Empresarial",
                descripcion="Punto de acceso dual-band de alta densidad",
                ubicacion="Estante C-1",
                precio_gs=Decimal("3100000.00"),
                stock=2,
                stock_minimo=3,
                categoria_id=cat_ap.id,
                proveedor_id=prov_cisco.id,
            ),
            InsumoTI(
                codigo_sku="EP-CAB-001",
                marca="Furukawa",
                modelo="SOHOPlus Cat6 305m",
                nombre="Bobina de Cable UTP Cat6 305m",
                descripcion="Cable de cobre sólido para cableado estructurado",
                ubicacion="Zona Piso-1",
                precio_gs=Decimal("980000.00"),
                stock=10,
                stock_minimo=4,
                categoria_id=cat_cableado.id,
                proveedor_id=prov_ubnt.id,
            ),
        ]
        db.session.add_all(insumos)
        db.session.commit()
        print("Base de datos de Engineer Progress inicializada correctamente.")
    else:
        print("La base de datos ya contiene datos.")
