# Informe Técnico — Sistema de Gestión de Inventario TI (Engineer Progress)

## 1. Descripción del problema
Engineer Progress comercializa insumos para soluciones de tecnología de la información (routers, switches, access points, cableado estructurado y racks). Sin un sistema centralizado, el control de existencias, ubicaciones en depósito y alertas de reposición resulta propenso a errores y duplicidades.

## 2. Objetivos del sistema
Desarrollar una aplicación web en Python y Flask que permita registrar, consultar, modificar, filtrar y controlar el inventario de insumos TI mediante una base de datos relacional con autenticación segura.

## 3. Funcionalidades implementadas
- Autenticación con contraseñas cifradas (`werkzeug.security`) y sesiones.
- Dashboard con KPIs y alertas automáticas de stock bajo (`stock <= stock_minimo`).
- Operaciones CRUD completas para **Insumos TI**, **Categorías** y **Proveedores**.
- Búsqueda por SKU, marca, modelo o nombre y filtros por categoría, proveedor y bajo stock.
- Manejo de errores HTTP (404/500) y validaciones de negocio en la capa de servicios.

## 4. Modelo de datos y relaciones
- `usuarios` (PK: `id`)
- `categorias` (PK: `id`) 1:N `insumos_ti`
- `proveedores` (PK: `id`) 1:N `insumos_ti`
- `insumos_ti` (PK: `id`, FK: `categoria_id`, `proveedor_id`)

## 5. Tecnologías utilizadas
Python, Flask, Blueprints, Jinja2, Bootstrap 5, SQLAlchemy 2.x ORM, SQLite, `python-dotenv`, `werkzeug.security` y Git.
