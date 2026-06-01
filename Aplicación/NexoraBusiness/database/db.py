import sqlite3
import os
from datetime import datetime
import json
import hashlib

# Ruta de la base de datos
DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'nexora_business.db')


class Database:
    """Clase principal para gestionar la conexión y operaciones de la base de datos SQLite"""
    
    def __init__(self):
        """Inicializa la conexión a la base de datos"""
        self.conexion = None
        self.conectar()
        self.crear_tablas()
    
    def conectar(self):
        """Establece la conexión con la base de datos"""
        try:
            self.conexion = sqlite3.connect(DB_PATH)
            self.conexion.row_factory = sqlite3.Row
            print(f"✓ Conexión a base de datos establecida: {DB_PATH}")
        except sqlite3.Error as e:
            print(f"✗ Error al conectar a la base de datos: {e}")
            raise
    
    def crear_tablas(self):
        """Crea todas las tablas necesarias si no existen"""
        cursor = self.conexion.cursor()
        
        try:
            # Tabla de usuarios
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS usuarios (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    usuario TEXT UNIQUE NOT NULL,
                    contrasena TEXT NOT NULL,
                    nombre TEXT NOT NULL,
                    rol TEXT NOT NULL CHECK(rol IN ('Administrador', 'Empleado')),
                    activo INTEGER DEFAULT 1,
                    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    ultima_conexion TIMESTAMP
                )
            ''')
            
            # Tabla de productos
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS productos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    codigo TEXT UNIQUE NOT NULL,
                    nombre TEXT NOT NULL,
                    descripcion TEXT,
                    categoria TEXT NOT NULL,
                    precio REAL NOT NULL CHECK(precio > 0),
                    stock INTEGER NOT NULL CHECK(stock >= 0),
                    stock_minimo INTEGER DEFAULT 10,
                    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    fecha_actualizacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Tabla de clientes
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS clientes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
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
            ''')
            
            # Tabla de ventas
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS ventas (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    numero_venta TEXT UNIQUE NOT NULL,
                    cliente_id INTEGER NOT NULL,
                    usuario_id INTEGER NOT NULL,
                    subtotal REAL NOT NULL CHECK(subtotal >= 0),
                    impuesto REAL NOT NULL CHECK(impuesto >= 0),
                    total REAL NOT NULL CHECK(total >= 0),
                    cambio REAL DEFAULT 0,
                    metodo_pago TEXT NOT NULL CHECK(metodo_pago IN ('Efectivo', 'Tarjeta', 'Cheque')),
                    fecha_venta TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    estado TEXT DEFAULT 'Completado' CHECK(estado IN ('Completado', 'Cancelado', 'Pendiente')),
                    notas TEXT,
                    FOREIGN KEY (cliente_id) REFERENCES clientes(id),
                    FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
                )
            ''')
            
            # Tabla de detalle de ventas
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS detalle_ventas (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    venta_id INTEGER NOT NULL,
                    producto_id INTEGER NOT NULL,
                    cantidad INTEGER NOT NULL CHECK(cantidad > 0),
                    precio_unitario REAL NOT NULL CHECK(precio_unitario > 0),
                    subtotal REAL NOT NULL CHECK(subtotal > 0),
                    FOREIGN KEY (venta_id) REFERENCES ventas(id),
                    FOREIGN KEY (producto_id) REFERENCES productos(id)
                )
            ''')
            
            # Tabla de configuración
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS configuracion (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    clave TEXT UNIQUE NOT NULL,
                    valor TEXT NOT NULL,
                    tipo TEXT DEFAULT 'texto'
                )
            ''')
            
            self.conexion.commit()
            self._inicializar_datos_defecto()
            print("✓ Tablas de base de datos creadas correctamente")
            
        except sqlite3.Error as e:
            print(f"✗ Error al crear las tablas: {e}")
            raise
    
    def _inicializar_datos_defecto(self):
        """Inicializa datos por defecto si la tabla de usuarios está vacía"""
        cursor = self.conexion.cursor()
        cursor.execute("SELECT COUNT(*) FROM usuarios")
        
        if cursor.fetchone()[0] == 0:
            # Crear usuario administrador por defecto con contraseña encriptada
            contrasena_encriptada = hashlib.sha256('admin123'.encode()).hexdigest()
            cursor.execute('''
                INSERT INTO usuarios (usuario, contrasena, nombre, rol)
                VALUES (?, ?, ?, ?)
            ''', ('admin', contrasena_encriptada, 'Administrador', 'Administrador'))
            
            # Crear configuración por defecto
            configuracion_defecto = {
                'nombre_empresa': 'Nexora Business',
                'rfc_empresa': 'NBC-000001',
                'direccion_empresa': 'Calle Principal 123',
                'telefono_empresa': '555-1234',
                'email_empresa': 'info@nexora.com',
                'impuesto_porcentaje': '16',
                'moneda': 'MXN'
            }
            
            for clave, valor in configuracion_defecto.items():
                cursor.execute('''
                    INSERT INTO configuracion (clave, valor)
                    VALUES (?, ?)
                ''', (clave, valor))
            
            self.conexion.commit()
            print("✓ Datos por defecto inicializados")
    
    def ejecutar_consulta(self, sql, parametros=()):
        """Ejecuta una consulta de inserción, actualización o eliminación"""
        try:
            cursor = self.conexion.cursor()
            cursor.execute(sql, parametros)
            self.conexion.commit()
            return cursor.rowcount
        except sqlite3.Error as e:
            print(f"✗ Error en la consulta: {e}")
            self.conexion.rollback()
            raise
    
    def obtener_uno(self, sql, parametros=()):
        """Obtiene un registro de la base de datos"""
        try:
            cursor = self.conexion.cursor()
            cursor.execute(sql, parametros)
            return cursor.fetchone()
        except sqlite3.Error as e:
            print(f"✗ Error al obtener registro: {e}")
            raise
    
    def obtener_todos(self, sql, parametros=()):
        """Obtiene todos los registros de una consulta"""
        try:
            cursor = self.conexion.cursor()
            cursor.execute(sql, parametros)
            return cursor.fetchall()
        except sqlite3.Error as e:
            print(f"✗ Error al obtener registros: {e}")
            raise
    
    def obtener_ultimo_id(self):
        """Obtiene el ID del último registro insertado"""
        cursor = self.conexion.cursor()
        cursor.execute("SELECT last_insert_rowid()")
        return cursor.fetchone()[0]
    
    def cerrar(self):
        """Cierra la conexión a la base de datos"""
        if self.conexion:
            self.conexion.close()
            print("✓ Conexión a base de datos cerrada")
    
    def obtener_estadisticas_generales(self):
        """Obtiene estadísticas generales del sistema"""
        try:
            cursor = self.conexion.cursor()
            
            # Ventas del día
            cursor.execute('''
                SELECT COALESCE(SUM(total), 0) FROM ventas
                WHERE DATE(fecha_venta) = DATE('now')
            ''')
            ventas_hoy = cursor.fetchone()[0]
            
            # Ventas del mes
            cursor.execute('''
                SELECT COALESCE(SUM(total), 0) FROM ventas
                WHERE strftime('%Y-%m', fecha_venta) = strftime('%Y-%m', 'now')
            ''')
            ventas_mes = cursor.fetchone()[0]
            
            # Total de productos
            cursor.execute("SELECT COUNT(*) FROM productos")
            total_productos = cursor.fetchone()[0]
            
            # Total de clientes
            cursor.execute("SELECT COUNT(*) FROM clientes WHERE activo = 1")
            total_clientes = cursor.fetchone()[0]
            
            # Stock bajo
            cursor.execute('''
                SELECT COUNT(*) FROM productos
                WHERE stock <= stock_minimo
            ''')
            stock_bajo = cursor.fetchone()[0]
            
            return {
                'ventas_hoy': ventas_hoy,
                'ventas_mes': ventas_mes,
                'total_productos': total_productos,
                'total_clientes': total_clientes,
                'stock_bajo': stock_bajo
            }
        except sqlite3.Error as e:
            print(f"✗ Error al obtener estadísticas: {e}")
            raise


# Crear instancia global de base de datos
db = Database()
