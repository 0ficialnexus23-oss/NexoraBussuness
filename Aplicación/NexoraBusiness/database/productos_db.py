from database.db import db
from datetime import datetime


class ProductosDB:
    """Gestor de operaciones de productos en la base de datos"""
    
    @staticmethod
    def crear_producto(codigo, nombre, descripcion, categoria, precio, stock, stock_minimo):
        """Crea un nuevo producto"""
        try:
            sql = '''
                INSERT INTO productos (codigo, nombre, descripcion, categoria, precio, stock, stock_minimo)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            '''
            db.ejecutar_consulta(sql, (codigo, nombre, descripcion, categoria, precio, stock, stock_minimo))
            return db.obtener_ultimo_id()
        except Exception as e:
            print(f"Error al crear producto: {e}")
            return None
    
    @staticmethod
    def obtener_producto_por_id(producto_id):
        """Obtiene un producto por su ID"""
        try:
            sql = "SELECT * FROM productos WHERE id = ?"
            resultado = db.obtener_uno(sql, (producto_id,))
            return dict(resultado) if resultado else None
        except Exception as e:
            print(f"Error al obtener producto: {e}")
            return None
    
    @staticmethod
    def obtener_producto_por_codigo(codigo):
        """Obtiene un producto por su código"""
        try:
            sql = "SELECT * FROM productos WHERE codigo = ?"
            resultado = db.obtener_uno(sql, (codigo,))
            return dict(resultado) if resultado else None
        except Exception as e:
            print(f"Error al obtener producto: {e}")
            return None
    
    @staticmethod
    def obtener_todos_productos():
        """Obtiene todos los productos"""
        try:
            sql = "SELECT * FROM productos ORDER BY nombre"
            resultados = db.obtener_todos(sql)
            return [dict(row) for row in resultados]
        except Exception as e:
            print(f"Error al obtener productos: {e}")
            return []
    
    @staticmethod
    def obtener_productos_por_categoria(categoria):
        """Obtiene productos de una categoría específica"""
        try:
            sql = "SELECT * FROM productos WHERE categoria = ? ORDER BY nombre"
            resultados = db.obtener_todos(sql, (categoria,))
            return [dict(row) for row in resultados]
        except Exception as e:
            print(f"Error al obtener productos por categoría: {e}")
            return []
    
    @staticmethod
    def buscar_productos(termino):
        """Busca productos por nombre o código"""
        try:
            sql = '''
                SELECT * FROM productos
                WHERE nombre LIKE ? OR codigo LIKE ?
                ORDER BY nombre
            '''
            termino_busqueda = f"%{termino}%"
            resultados = db.obtener_todos(sql, (termino_busqueda, termino_busqueda))
            return [dict(row) for row in resultados]
        except Exception as e:
            print(f"Error al buscar productos: {e}")
            return []
    
    @staticmethod
    def actualizar_producto(producto_id, nombre, descripcion, categoria, precio, stock_minimo):
        """Actualiza los datos de un producto"""
        try:
            sql = '''
                UPDATE productos
                SET nombre = ?, descripcion = ?, categoria = ?, precio = ?, stock_minimo = ?, fecha_actualizacion = CURRENT_TIMESTAMP
                WHERE id = ?
            '''
            db.ejecutar_consulta(sql, (nombre, descripcion, categoria, precio, stock_minimo, producto_id))
            return True
        except Exception as e:
            print(f"Error al actualizar producto: {e}")
            return False
    
    @staticmethod
    def actualizar_stock(producto_id, cantidad, tipo='restar'):
        """Actualiza el stock de un producto"""
        try:
            producto = ProductosDB.obtener_producto_por_id(producto_id)
            if not producto:
                return False
            
            stock_actual = producto['stock']
            
            if tipo == 'restar':
                nuevo_stock = stock_actual - cantidad
            elif tipo == 'sumar':
                nuevo_stock = stock_actual + cantidad
            elif tipo == 'establecer':
                nuevo_stock = cantidad
            else:
                return False
            
            if nuevo_stock < 0:
                return False
            
            sql = '''
                UPDATE productos SET stock = ?, fecha_actualizacion = CURRENT_TIMESTAMP
                WHERE id = ?
            '''
            db.ejecutar_consulta(sql, (nuevo_stock, producto_id))
            return True
        except Exception as e:
            print(f"Error al actualizar stock: {e}")
            return False
    
    @staticmethod
    def obtener_productos_stock_bajo():
        """Obtiene productos con stock bajo"""
        try:
            sql = '''
                SELECT * FROM productos
                WHERE stock <= stock_minimo
                ORDER BY stock ASC
            '''
            resultados = db.obtener_todos(sql)
            return [dict(row) for row in resultados]
        except Exception as e:
            print(f"Error al obtener productos con stock bajo: {e}")
            return []
    
    @staticmethod
    def obtener_categorias():
        """Obtiene todas las categorías de productos"""
        try:
            sql = "SELECT DISTINCT categoria FROM productos ORDER BY categoria"
            resultados = db.obtener_todos(sql)
            return [row[0] for row in resultados]
        except Exception as e:
            print(f"Error al obtener categorías: {e}")
            return []
    
    @staticmethod
    def eliminar_producto(producto_id):
        """Elimina un producto (borrado físico)"""
        try:
            # Verificar que no tenga ventas asociadas
            sql_check = "SELECT COUNT(*) FROM detalle_ventas WHERE producto_id = ?"
            resultado = db.obtener_uno(sql_check, (producto_id,))
            
            if resultado[0] > 0:
                print("No se puede eliminar un producto que tiene ventas asociadas")
                return False
            
            sql = "DELETE FROM productos WHERE id = ?"
            db.ejecutar_consulta(sql, (producto_id,))
            return True
        except Exception as e:
            print(f"Error al eliminar producto: {e}")
            return False
    
    @staticmethod
    def codigo_existe(codigo):
        """Verifica si un código de producto ya existe"""
        try:
            sql = "SELECT COUNT(*) FROM productos WHERE codigo = ?"
            resultado = db.obtener_uno(sql, (codigo,))
            return resultado[0] > 0
        except Exception as e:
            print(f"Error al verificar código: {e}")
            return False
