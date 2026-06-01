from database.db import db
from datetime import datetime
import uuid


class VentasDB:
    """Gestor de operaciones de ventas en la base de datos"""
    
    @staticmethod
    def generar_numero_venta():
        """Genera un número único para la venta"""
        fecha = datetime.now().strftime("%Y%m%d")
        timestamp = datetime.now().strftime("%H%M%S")
        return f"V-{fecha}-{timestamp}"
    
    @staticmethod
    def crear_venta(cliente_id, usuario_id, subtotal, impuesto, total, cambio, metodo_pago, notas=""):
        """Crea una nueva venta"""
        try:
            numero_venta = VentasDB.generar_numero_venta()
            sql = '''
                INSERT INTO ventas (numero_venta, cliente_id, usuario_id, subtotal, impuesto, total, cambio, metodo_pago, notas)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            '''
            db.ejecutar_consulta(sql, (numero_venta, cliente_id, usuario_id, subtotal, impuesto, total, cambio, metodo_pago, notas))
            return db.obtener_ultimo_id()
        except Exception as e:
            print(f"Error al crear venta: {e}")
            return None
    
    @staticmethod
    def agregar_detalle_venta(venta_id, producto_id, cantidad, precio_unitario):
        """Agrega un detalle a una venta"""
        try:
            subtotal = cantidad * precio_unitario
            sql = '''
                INSERT INTO detalle_ventas (venta_id, producto_id, cantidad, precio_unitario, subtotal)
                VALUES (?, ?, ?, ?, ?)
            '''
            db.ejecutar_consulta(sql, (venta_id, producto_id, cantidad, precio_unitario, subtotal))
            return True
        except Exception as e:
            print(f"Error al agregar detalle de venta: {e}")
            return False
    
    @staticmethod
    def obtener_venta_por_id(venta_id):
        """Obtiene una venta por su ID"""
        try:
            sql = "SELECT * FROM ventas WHERE id = ?"
            resultado = db.obtener_uno(sql, (venta_id,))
            return dict(resultado) if resultado else None
        except Exception as e:
            print(f"Error al obtener venta: {e}")
            return None
    
    @staticmethod
    def obtener_venta_por_numero(numero_venta):
        """Obtiene una venta por su número"""
        try:
            sql = "SELECT * FROM ventas WHERE numero_venta = ?"
            resultado = db.obtener_uno(sql, (numero_venta,))
            return dict(resultado) if resultado else None
        except Exception as e:
            print(f"Error al obtener venta: {e}")
            return None
    
    @staticmethod
    def obtener_detalles_venta(venta_id):
        """Obtiene todos los detalles de una venta"""
        try:
            sql = '''
                SELECT dv.*, p.codigo, p.nombre
                FROM detalle_ventas dv
                JOIN productos p ON dv.producto_id = p.id
                WHERE dv.venta_id = ?
                ORDER BY dv.id
            '''
            resultados = db.obtener_todos(sql, (venta_id,))
            return [dict(row) for row in resultados]
        except Exception as e:
            print(f"Error al obtener detalles de venta: {e}")
            return []
    
    @staticmethod
    def obtener_todas_ventas(filtro_fecha=None):
        """Obtiene todas las ventas"""
        try:
            if filtro_fecha:
                sql = '''
                    SELECT v.*, c.nombre as cliente_nombre, u.nombre as usuario_nombre
                    FROM ventas v
                    JOIN clientes c ON v.cliente_id = c.id
                    JOIN usuarios u ON v.usuario_id = u.id
                    WHERE DATE(v.fecha_venta) = ?
                    ORDER BY v.fecha_venta DESC
                '''
                resultados = db.obtener_todos(sql, (filtro_fecha,))
            else:
                sql = '''
                    SELECT v.*, c.nombre as cliente_nombre, u.nombre as usuario_nombre
                    FROM ventas v
                    JOIN clientes c ON v.cliente_id = c.id
                    JOIN usuarios u ON v.usuario_id = u.id
                    ORDER BY v.fecha_venta DESC
                '''
                resultados = db.obtener_todos(sql)
            
            return [dict(row) for row in resultados]
        except Exception as e:
            print(f"Error al obtener ventas: {e}")
            return []
    
    @staticmethod
    def obtener_ventas_del_dia():
        """Obtiene todas las ventas del día actual"""
        try:
            sql = '''
                SELECT v.*, c.nombre as cliente_nombre, u.nombre as usuario_nombre
                FROM ventas v
                JOIN clientes c ON v.cliente_id = c.id
                JOIN usuarios u ON v.usuario_id = u.id
                WHERE DATE(v.fecha_venta) = DATE('now')
                ORDER BY v.fecha_venta DESC
            '''
            resultados = db.obtener_todos(sql)
            return [dict(row) for row in resultados]
        except Exception as e:
            print(f"Error al obtener ventas del día: {e}")
            return []
    
    @staticmethod
    def obtener_ventas_del_mes():
        """Obtiene todas las ventas del mes actual"""
        try:
            sql = '''
                SELECT v.*, c.nombre as cliente_nombre, u.nombre as usuario_nombre
                FROM ventas v
                JOIN clientes c ON v.cliente_id = c.id
                JOIN usuarios u ON v.usuario_id = u.id
                WHERE strftime('%Y-%m', v.fecha_venta) = strftime('%Y-%m', 'now')
                ORDER BY v.fecha_venta DESC
            '''
            resultados = db.obtener_todos(sql)
            return [dict(row) for row in resultados]
        except Exception as e:
            print(f"Error al obtener ventas del mes: {e}")
            return []
    
    @staticmethod
    def obtener_total_ventas_hoy():
        """Obtiene el total de ventas del día"""
        try:
            sql = '''
                SELECT COALESCE(SUM(total), 0) FROM ventas
                WHERE DATE(fecha_venta) = DATE('now') AND estado = 'Completado'
            '''
            resultado = db.obtener_uno(sql)
            return resultado[0] if resultado else 0
        except Exception as e:
            print(f"Error al obtener total de ventas del día: {e}")
            return 0
    
    @staticmethod
    def obtener_total_ventas_mes():
        """Obtiene el total de ventas del mes"""
        try:
            sql = '''
                SELECT COALESCE(SUM(total), 0) FROM ventas
                WHERE strftime('%Y-%m', fecha_venta) = strftime('%Y-%m', 'now') AND estado = 'Completado'
            '''
            resultado = db.obtener_uno(sql)
            return resultado[0] if resultado else 0
        except Exception as e:
            print(f"Error al obtener total de ventas del mes: {e}")
            return 0
    
    @staticmethod
    def cancelar_venta(venta_id):
        """Cancela una venta y devuelve el stock"""
        try:
            venta = VentasDB.obtener_venta_por_id(venta_id)
            if not venta:
                return False
            
            # Obtener detalles de la venta
            detalles = VentasDB.obtener_detalles_venta(venta_id)
            
            # Restaurar stock
            from database.productos_db import ProductosDB
            for detalle in detalles:
                ProductosDB.actualizar_stock(detalle['producto_id'], detalle['cantidad'], 'sumar')
            
            # Actualizar estado de la venta
            sql = "UPDATE ventas SET estado = 'Cancelado' WHERE id = ?"
            db.ejecutar_consulta(sql, (venta_id,))
            return True
        except Exception as e:
            print(f"Error al cancelar venta: {e}")
            return False
    
    @staticmethod
    def obtener_productos_mas_vendidos(limite=10):
        """Obtiene los productos más vendidos"""
        try:
            sql = '''
                SELECT p.*, SUM(dv.cantidad) as cantidad_vendida, COALESCE(SUM(dv.subtotal), 0) as ingresos
                FROM productos p
                JOIN detalle_ventas dv ON p.id = dv.producto_id
                JOIN ventas v ON dv.venta_id = v.id
                WHERE v.estado = 'Completado'
                GROUP BY p.id
                ORDER BY cantidad_vendida DESC
                LIMIT ?
            '''
            resultados = db.obtener_todos(sql, (limite,))
            return [dict(row) for row in resultados]
        except Exception as e:
            print(f"Error al obtener productos más vendidos: {e}")
            return []
    
    @staticmethod
    def obtener_ventas_por_rango_fechas(fecha_inicio, fecha_fin):
        """Obtiene ventas dentro de un rango de fechas"""
        try:
            sql = '''
                SELECT v.*, c.nombre as cliente_nombre, u.nombre as usuario_nombre
                FROM ventas v
                JOIN clientes c ON v.cliente_id = c.id
                JOIN usuarios u ON v.usuario_id = u.id
                WHERE DATE(v.fecha_venta) BETWEEN ? AND ? AND v.estado = 'Completado'
                ORDER BY v.fecha_venta DESC
            '''
            resultados = db.obtener_todos(sql, (fecha_inicio, fecha_fin))
            return [dict(row) for row in resultados]
        except Exception as e:
            print(f"Error al obtener ventas por rango: {e}")
            return []
