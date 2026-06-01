from database.db import db


class ClientesDB:
    """Gestor de operaciones de clientes en la base de datos"""
    
    @staticmethod
    def crear_cliente(nombre, apellido, cedula, email, telefono, direccion, ciudad, estado, codigo_postal, notas):
        """Crea un nuevo cliente"""
        try:
            sql = '''
                INSERT INTO clientes (nombre, apellido, cedula, email, telefono, direccion, ciudad, estado, codigo_postal, notas)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            '''
            db.ejecutar_consulta(sql, (nombre, apellido, cedula, email, telefono, direccion, ciudad, estado, codigo_postal, notas))
            return db.obtener_ultimo_id()
        except Exception as e:
            print(f"Error al crear cliente: {e}")
            return None
    
    @staticmethod
    def obtener_cliente_por_id(cliente_id):
        """Obtiene un cliente por su ID"""
        try:
            sql = "SELECT * FROM clientes WHERE id = ?"
            resultado = db.obtener_uno(sql, (cliente_id,))
            return dict(resultado) if resultado else None
        except Exception as e:
            print(f"Error al obtener cliente: {e}")
            return None
    
    @staticmethod
    def obtener_cliente_por_cedula(cedula):
        """Obtiene un cliente por su cédula"""
        try:
            sql = "SELECT * FROM clientes WHERE cedula = ?"
            resultado = db.obtener_uno(sql, (cedula,))
            return dict(resultado) if resultado else None
        except Exception as e:
            print(f"Error al obtener cliente: {e}")
            return None
    
    @staticmethod
    def obtener_todos_clientes():
        """Obtiene todos los clientes activos"""
        try:
            sql = "SELECT * FROM clientes WHERE activo = 1 ORDER BY nombre, apellido"
            resultados = db.obtener_todos(sql)
            return [dict(row) for row in resultados]
        except Exception as e:
            print(f"Error al obtener clientes: {e}")
            return []
    
    @staticmethod
    def buscar_clientes(termino):
        """Busca clientes por nombre, apellido o cédula"""
        try:
            sql = '''
                SELECT * FROM clientes
                WHERE (nombre LIKE ? OR apellido LIKE ? OR cedula LIKE ?) AND activo = 1
                ORDER BY nombre, apellido
            '''
            termino_busqueda = f"%{termino}%"
            resultados = db.obtener_todos(sql, (termino_busqueda, termino_busqueda, termino_busqueda))
            return [dict(row) for row in resultados]
        except Exception as e:
            print(f"Error al buscar clientes: {e}")
            return []
    
    @staticmethod
    def actualizar_cliente(cliente_id, nombre, apellido, email, telefono, direccion, ciudad, estado, codigo_postal, notas):
        """Actualiza los datos de un cliente"""
        try:
            sql = '''
                UPDATE clientes
                SET nombre = ?, apellido = ?, email = ?, telefono = ?, direccion = ?, ciudad = ?, estado = ?, codigo_postal = ?, notas = ?
                WHERE id = ?
            '''
            db.ejecutar_consulta(sql, (nombre, apellido, email, telefono, direccion, ciudad, estado, codigo_postal, notas, cliente_id))
            return True
        except Exception as e:
            print(f"Error al actualizar cliente: {e}")
            return False
    
    @staticmethod
    def desactivar_cliente(cliente_id):
        """Desactiva un cliente (borrado lógico)"""
        try:
            sql = "UPDATE clientes SET activo = 0 WHERE id = ?"
            db.ejecutar_consulta(sql, (cliente_id,))
            return True
        except Exception as e:
            print(f"Error al desactivar cliente: {e}")
            return False
    
    @staticmethod
    def obtener_historial_compras(cliente_id):
        """Obtiene el historial de compras de un cliente"""
        try:
            sql = '''
                SELECT v.*, u.nombre as usuario_nombre
                FROM ventas v
                LEFT JOIN usuarios u ON v.usuario_id = u.id
                WHERE v.cliente_id = ? AND v.estado != 'Cancelado'
                ORDER BY v.fecha_venta DESC
            '''
            resultados = db.obtener_todos(sql, (cliente_id,))
            return [dict(row) for row in resultados]
        except Exception as e:
            print(f"Error al obtener historial de compras: {e}")
            return []
    
    @staticmethod
    def obtener_total_compras(cliente_id):
        """Obtiene el monto total gastado por un cliente"""
        try:
            sql = '''
                SELECT COALESCE(SUM(total), 0) FROM ventas
                WHERE cliente_id = ? AND estado != 'Cancelado'
            '''
            resultado = db.obtener_uno(sql, (cliente_id,))
            return resultado[0] if resultado else 0
        except Exception as e:
            print(f"Error al obtener total de compras: {e}")
            return 0
    
    @staticmethod
    def obtener_numero_compras(cliente_id):
        """Obtiene el número de compras realizadas por un cliente"""
        try:
            sql = '''
                SELECT COUNT(*) FROM ventas
                WHERE cliente_id = ? AND estado != 'Cancelado'
            '''
            resultado = db.obtener_uno(sql, (cliente_id,))
            return resultado[0] if resultado else 0
        except Exception as e:
            print(f"Error al obtener número de compras: {e}")
            return 0
    
    @staticmethod
    def cedula_existe(cedula):
        """Verifica si una cédula ya existe"""
        try:
            sql = "SELECT COUNT(*) FROM clientes WHERE cedula = ? AND activo = 1"
            resultado = db.obtener_uno(sql, (cedula,))
            return resultado[0] > 0
        except Exception as e:
            print(f"Error al verificar cédula: {e}")
            return False
    
    @staticmethod
    def obtener_clientes_frecuentes(limite=10):
        """Obtiene los clientes más frecuentes"""
        try:
            sql = '''
                SELECT c.*, COUNT(v.id) as numero_compras, COALESCE(SUM(v.total), 0) as total_gastado
                FROM clientes c
                LEFT JOIN ventas v ON c.id = v.cliente_id AND v.estado != 'Cancelado'
                WHERE c.activo = 1
                GROUP BY c.id
                ORDER BY numero_compras DESC
                LIMIT ?
            '''
            resultados = db.obtener_todos(sql, (limite,))
            return [dict(row) for row in resultados]
        except Exception as e:
            print(f"Error al obtener clientes frecuentes: {e}")
            return []
