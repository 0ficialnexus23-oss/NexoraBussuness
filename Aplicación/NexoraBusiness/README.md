# NEXORA BUSINESS - Sistema de Gestión Empresarial

Sistema profesional de gestión empresarial desarrollado en Python con interfaz gráfica moderna usando CustomTkinter.

## 🚀 Características

- **Sistema de Login**: Autenticación segura con roles (Administrador, Empleado)
- **Dashboard**: Panel de control con estadísticas en tiempo real y gráficos
- **Gestión de Productos**: CRUD completo de productos con categorías y stock
- **Gestión de Clientes**: Registro de clientes con historial de compras
- **Sistema de Ventas**: Carrito de compras, cálculo de impuestos y cambio
- **Facturación**: Generación automática de facturas PDF
- **Reportes**: Múltiples reportes de ventas, productos y clientes
- **Exportación**: Exportar datos a PDF y Excel
- **Backup**: Sistema de copias de seguridad automáticas
- **Base de Datos**: SQLite con estructura escalable

## 📋 Requisitos del Sistema

- Python 3.8 o superior
- Windows 7 o superior
- 500 MB de espacio en disco

## 🔧 Instalación

### 1. Clonar o descargar el proyecto
```bash
cd NexoraBusiness
```

### 2. Crear entorno virtual (opcional pero recomendado)
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

## ▶️ Ejecución

Para ejecutar la aplicación:

```bash
python main.py
```

## 🔐 Credenciales por Defecto

**Usuario**: admin  
**Contraseña**: admin123  
**Rol**: Administrador

> ⚠️ **IMPORTANTE**: Cambiar la contraseña del usuario administrador en el primer acceso

## 📁 Estructura del Proyecto

```
NexoraBusiness/
├── main.py                 # Punto de entrada
├── requirements.txt        # Dependencias Python
├── database/
│   ├── db.py              # Conexión y gestión BD
│   ├── usuarios_db.py     # Operaciones de usuarios
│   ├── productos_db.py    # Operaciones de productos
│   ├── clientes_db.py     # Operaciones de clientes
│   └── ventas_db.py       # Operaciones de ventas
├── modules/
│   ├── login.py           # Ventana de login
│   ├── dashboard.py       # Panel principal
│   ├── productos.py       # Módulo de productos
│   ├── clientes.py        # Módulo de clientes
│   ├── ventas.py          # Sistema de ventas
│   ├── reportes.py        # Módulo de reportes
│   └── configuracion.py   # Configuración del sistema
├── utils/
│   ├── helpers.py         # Funciones auxiliares
│   ├── export_pdf.py      # Exportación a PDF
│   ├── export_excel.py    # Exportación a Excel
│   └── backup.py          # Sistema de backups
├── reports/
│   ├── pdf/               # Facturas y reportes PDF
│   └── excel/             # Reportes Excel
├── backups/               # Copias de seguridad
└── assets/                # Imágenes y recursos
```

## 🎯 Funcionalidades Principales

### 1. Sistema de Login
- Autenticación de usuarios
- Roles: Administrador y Empleado
- Sesiones seguras

### 2. Dashboard
- Estadísticas en tiempo real
- Gráficos de ventas y productos
- Información de stock bajo

### 3. Gestión de Productos
- Agregar, editar, eliminar productos
- Control de stock
- Categorización de productos
- Búsqueda avanzada

### 4. Gestión de Clientes
- Registro completo de clientes
- Historial de compras
- Información de contacto

### 5. Sistema de Ventas
- Carrito de compras dinámico
- Cálculo automático de impuestos
- Múltiples métodos de pago
- Generación de facturas PDF

### 6. Reportes
- Ventas diarias, semanales y mensuales
- Productos más vendidos
- Clientes frecuentes
- Inventario bajo
- Exportación a PDF y Excel

### 7. Configuración
- Datos de la empresa
- Gestión de usuarios
- Sistema de backups
- Restauración de datos

## 🔒 Seguridad

- Contraseñas encriptadas con SHA256
- Validación de datos en entrada
- Manejo de errores robusto
- Sistema de logs
- Control de acceso por roles

## 📊 Base de Datos

SQLite con las siguientes tablas:
- `usuarios`: Información de usuarios
- `productos`: Catálogo de productos
- `clientes`: Información de clientes
- `ventas`: Registro de ventas
- `detalle_ventas`: Detalles de cada venta
- `configuracion`: Configuración del sistema

## 🎨 Diseño

- Interfaz moderna en modo oscuro
- Tema azul profesional (#00a3ff)
- CustomTkinter para mejor rendimiento
- Diseño responsivo

## 🛠️ Personalización

### Cambiar tema
En cualquier módulo, modificar:
```python
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")
```

### Configurar impuestos
En el módulo de configuración, ajustar el porcentaje de impuesto

### Agregar nuevas funciones
Crear nuevo módulo en `modules/` e importar en `dashboard.py`

## 📝 Logs

Los logs de la aplicación se guardan en `system.log` en el directorio raíz

## ⚠️ Troubleshooting

### Error: ModuleNotFoundError
Asegúrese de instalar todas las dependencias:
```bash
pip install -r requirements.txt
```

### Error: No se muestra la aplicación
Verifique que tenga Python 3.8+ y Windows 7+

### Error de base de datos
Elimine `nexora_business.db` para recrearla (perderá datos)

## 📄 Licencia

Este proyecto es de uso privado y educativo.

## 👨‍💻 Desarrollado por

Senior Software Developer - 2024

## 📞 Soporte

Para reportar bugs o solicitar funciones, contacte al administrador del sistema.

---

**Nexora Business** - *Gestión Empresarial Profesional*
