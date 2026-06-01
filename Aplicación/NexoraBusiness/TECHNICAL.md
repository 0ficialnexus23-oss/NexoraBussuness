# DOCUMENTACIÓN TÉCNICA - NEXORA BUSINESS

## 🏗️ Arquitectura

La aplicación sigue una arquitectura en capas:

```
┌─────────────────────────────────┐
│    Interfaz Gráfica (GUI)       │ ← CustomTkinter
│  login, dashboard, módulos      │
├─────────────────────────────────┤
│    Capa de Negocio              │ ← Lógica de aplicación
│  operaciones, validaciones      │
├─────────────────────────────────┤
│    Capa de Datos                │ ← Base de datos
│  database, modelos              │
├─────────────────────────────────┤
│    Utilidades                   │ ← Helpers, export
│  export, backup, logger         │
└─────────────────────────────────┘
```

## 📁 Descripción de Archivos

### database/
- **db.py**: Clase Database principal, gestiona conexión SQLite
- **usuarios_db.py**: UsuariosDB - CRUD de usuarios
- **productos_db.py**: ProductosDB - CRUD de productos
- **clientes_db.py**: ClientesDB - CRUD de clientes
- **ventas_db.py**: VentasDB - CRUD de ventas y detalles

### modules/
- **login.py**: LoginWindow - Ventana de autenticación
- **dashboard.py**: DashboardWindow - Panel principal
- **productos.py**: ProductosWindow - Gestión de productos
- **clientes.py**: ClientesWindow - Gestión de clientes
- **ventas.py**: VentasWindow - Sistema de ventas
- **reportes.py**: ReportesWindow - Generación de reportes
- **configuracion.py**: ConfiguracionWindow - Configuración

### utils/
- **helpers.py**: Clases auxiliares (Validadores, Formatos, Calculos, Logger)
- **export_pdf.py**: ExportarPDF - Generación de facturas y reportes PDF
- **export_excel.py**: ExportarExcel - Exportación a Excel
- **backup.py**: Backup - Gestión de copias de seguridad

## 🗄️ Base de Datos

### Tabla: usuarios
```sql
CREATE TABLE usuarios (
    id INTEGER PRIMARY KEY,
    usuario TEXT UNIQUE NOT NULL,
    contrasena TEXT NOT NULL,  -- SHA256
    nombre TEXT NOT NULL,
    rol TEXT NOT NULL,  -- 'Administrador' o 'Empleado'
    activo INTEGER DEFAULT 1,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    ultima_conexion TIMESTAMP
)
```

### Tabla: productos
```sql
CREATE TABLE productos (
    id INTEGER PRIMARY KEY,
    codigo TEXT UNIQUE NOT NULL,
    nombre TEXT NOT NULL,
    descripcion TEXT,
    categoria TEXT NOT NULL,
    precio REAL NOT NULL,
    stock INTEGER NOT NULL,
    stock_minimo INTEGER DEFAULT 10,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    fecha_actualizacion TIMESTAMP
)
```

### Tabla: clientes
```sql
CREATE TABLE clientes (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    apellido TEXT NOT NULL,
    cedula TEXT UNIQUE NOT NULL,
    email TEXT UNIQUE,
    telefono TEXT,
    direccion TEXT,
    ciudad TEXT,
    estado TEXT,
    codigo_postal TEXT,
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    activo INTEGER DEFAULT 1,
    notas TEXT
)
```

### Tabla: ventas
```sql
CREATE TABLE ventas (
    id INTEGER PRIMARY KEY,
    numero_venta TEXT UNIQUE NOT NULL,
    cliente_id INTEGER NOT NULL,
    usuario_id INTEGER NOT NULL,
    subtotal REAL NOT NULL,
    impuesto REAL NOT NULL,
    total REAL NOT NULL,
    cambio REAL DEFAULT 0,
    metodo_pago TEXT NOT NULL,  -- 'Efectivo', 'Tarjeta', 'Cheque'
    fecha_venta TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    estado TEXT DEFAULT 'Completado',  -- 'Completado', 'Cancelado', 'Pendiente'
    notas TEXT,
    FOREIGN KEY (cliente_id) REFERENCES clientes(id),
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
)
```

### Tabla: detalle_ventas
```sql
CREATE TABLE detalle_ventas (
    id INTEGER PRIMARY KEY,
    venta_id INTEGER NOT NULL,
    producto_id INTEGER NOT NULL,
    cantidad INTEGER NOT NULL,
    precio_unitario REAL NOT NULL,
    subtotal REAL NOT NULL,
    FOREIGN KEY (venta_id) REFERENCES ventas(id),
    FOREIGN KEY (producto_id) REFERENCES productos(id)
)
```

### Tabla: configuracion
```sql
CREATE TABLE configuracion (
    id INTEGER PRIMARY KEY,
    clave TEXT UNIQUE NOT NULL,
    valor TEXT NOT NULL,
    tipo TEXT DEFAULT 'texto'
)
```

## 🔧 Patrones de Diseño

### 1. Singleton (Database)
```python
from database.db import db
# Única instancia global
db.obtener_todos(sql)
```

### 2. Factory (Ventanas)
```python
class ProductosWindow:
    def __init__(self, parent, usuario):
        # Crea instancia independiente
```

### 3. Data Access Object (DAO)
```python
class ProductosDB:
    @staticmethod
    def crear_producto(...)
    @staticmethod
    def obtener_todos()
```

## 📊 Flujo de Datos

### Creación de Venta:
```
VentasWindow
    ↓
Usuario selecciona cliente y productos
    ↓
Se agrega a carrito (lista en memoria)
    ↓
Usuario procesa venta
    ↓
VentasDB.crear_venta()  ← Crea registro en tabla ventas
    ↓
VentasDB.agregar_detalle_venta()  ← Agrega detalles
    ↓
ProductosDB.actualizar_stock()  ← Actualiza stock
    ↓
ExportarPDF.generar_factura()  ← Crea PDF
    ↓
Dashboard se actualiza  ← Refleja cambios
```

## 🔐 Seguridad

### Autenticación
- Contraseñas: SHA256 (no reversible)
- Usuario/contraseña en tabla separada
- Registro de última conexión

### Validación
- Entrada: Validadores.validar_*()
- Tipo: int, float, email, teléfono
- Rango: precios > 0, stock >= 0

### Control de Acceso
- Roles: Administrador vs Empleado
- Configuración solo para Administrador
- Logs de acciones administrativas

## 🎨 Personalización

### Cambiar colores:
```python
# En cualquier módulo
ctk.CTkButton(..., fg_color="#00a3ff")  # Azul
ctk.CTkButton(..., fg_color="#FF6B6B")  # Rojo
ctk.CTkButton(..., fg_color="#00AA00")  # Verde
```

### Agregar nuevo módulo:
1. Crear archivo en `modules/`
2. Importar en `dashboard.py`
3. Agregar botón en menú

### Agregar nueva tabla:
1. Crear método en `database/db.py`
2. Ejecutar `db.crear_tablas()` nuevamente
3. Crear clase DAO en `database/`

## 📈 Performance

- Caché de consultas frecuentes
- Índices en campos de búsqueda
- Paginación opcional en tablas grandes
- Thread pool para operaciones lentas

## 🐛 Debugging

### Activar logging detallado:
```python
from utils.helpers import Logger

Logger.info("Mensaje de info")
Logger.error("Mensaje de error")
Logger.exito("Acción exitosa")
```

Ver en `system.log`

### Modo desarrollo:
Modificar en `main.py`:
```python
LOG_LEVEL = "DEBUG"  # vs "INFO"
```

## 📚 Librerías Principales

| Librería | Uso |
|----------|-----|
| customtkinter | GUI moderna |
| sqlite3 | Base de datos |
| reportlab | PDFs |
| openpyxl | Excel |
| matplotlib | Gráficos |
| datetime | Fechas |
| hashlib | Encriptación |

## 🚀 Optimizaciones Futuras

- [ ] Cache en memoria para productos
- [ ] Búsqueda indexada
- [ ] Exportación a más formatos
- [ ] Sincronización en cloud
- [ ] API REST para integración
- [ ] App móvil
- [ ] Análisis predictivo

## 🔄 Ciclo de Desarrollo

1. **Planificación**: Requisitos y diseño
2. **Implementación**: Código en ramas
3. **Testing**: Validación funcional
4. **Deploy**: Empaquetado y distribución
5. **Mantenimiento**: Soporte y actualizaciones

## 📝 Convenciones de Código

- **Nombres**: snake_case para funciones, PascalCase para clases
- **Docstrings**: Descripción de función
- **Comentarios**: En español para claridad local
- **Línea máxima**: 100 caracteres
- **Imports**: Estándar, terceros, locales (orden)

---

**Última actualización**: 2024
**Versión**: 1.0.0
