import hashlib
from datetime import datetime
from database.db import db


class UsuariosDB:
    """Gestor de operaciones de usuarios en la base de datos"""
    
    @staticmethod
    def encriptar_contrasena(contrasena):
        """Encripta una contraseña usando SHA256"""
        return hashlib.sha256(contrasena.encode()).hexdigest()
    
    @staticmethod
    def crear_usuario(usuario, contrasena, nombre, rol):
        """Crea un nuevo usuario en la base de datos"""
        try:
            contrasena_encriptada = UsuariosDB.encriptar_contrasena(contrasena)
            sql = '''
                INSERT INTO usuarios (usuario, contrasena, nombre, rol)
                VALUES (?, ?, ?, ?)
            '''
            db.ejecutar_consulta(sql, (usuario, contrasena_encriptada, nombre, rol))
            return True
        except Exception as e:
            print(f"Error al crear usuario: {e}")
            return False
    
    @staticmethod
    def autenticar(usuario, contrasena):
        """Autentica un usuario con su contraseña"""
        try:
            contrasena_encriptada = UsuariosDB.encriptar_contrasena(contrasena)
            sql = '''
                SELECT * FROM usuarios
                WHERE usuario = ? AND contrasena = ? AND activo = 1
            '''
            resultado = db.obtener_uno(sql, (usuario, contrasena_encriptada))
            
            if resultado:
                # Actualizar última conexión
                sql_update = '''
                    UPDATE usuarios SET ultima_conexion = CURRENT_TIMESTAMP
                    WHERE id = ?
                '''
                db.ejecutar_consulta(sql_update, (resultado['id'],))
                return dict(resultado)
            return None
        except Exception as e:
            print(f"Error al autenticar: {e}")
            return None
    
    @staticmethod
    def obtener_usuario_por_id(usuario_id):
        """Obtiene los datos de un usuario por su ID"""
        try:
            sql = "SELECT * FROM usuarios WHERE id = ?"
            resultado = db.obtener_uno(sql, (usuario_id,))
            return dict(resultado) if resultado else None
        except Exception as e:
            print(f"Error al obtener usuario: {e}")
            return None
    
    @staticmethod
    def obtener_todos_usuarios():
        """Obtiene todos los usuarios activos"""
        try:
            sql = "SELECT * FROM usuarios WHERE activo = 1 ORDER BY nombre"
            resultados = db.obtener_todos(sql)
            return [dict(row) for row in resultados]
        except Exception as e:
            print(f"Error al obtener usuarios: {e}")
            return []
    
    @staticmethod
    def actualizar_usuario(usuario_id, nombre, rol):
        """Actualiza los datos de un usuario"""
        try:
            sql = '''
                UPDATE usuarios SET nombre = ?, rol = ?
                WHERE id = ?
            '''
            db.ejecutar_consulta(sql, (nombre, rol, usuario_id))
            return True
        except Exception as e:
            print(f"Error al actualizar usuario: {e}")
            return False
    
    @staticmethod
    def cambiar_contrasena(usuario_id, contrasena_nueva):
        """Cambia la contraseña de un usuario"""
        try:
            contrasena_encriptada = UsuariosDB.encriptar_contrasena(contrasena_nueva)
            sql = '''
                UPDATE usuarios SET contrasena = ?
                WHERE id = ?
            '''
            db.ejecutar_consulta(sql, (contrasena_encriptada, usuario_id))
            return True
        except Exception as e:
            print(f"Error al cambiar contraseña: {e}")
            return False
    
    @staticmethod
    def desactivar_usuario(usuario_id):
        """Desactiva un usuario (borrado lógico)"""
        try:
            sql = "UPDATE usuarios SET activo = 0 WHERE id = ?"
            db.ejecutar_consulta(sql, (usuario_id,))
            return True
        except Exception as e:
            print(f"Error al desactivar usuario: {e}")
            return False
    
    @staticmethod
    def usuario_existe(usuario):
        """Verifica si un usuario ya existe"""
        try:
            sql = "SELECT COUNT(*) FROM usuarios WHERE usuario = ?"
            resultado = db.obtener_uno(sql, (usuario,))
            return resultado[0] > 0
        except Exception as e:
            print(f"Error al verificar usuario: {e}")
            return False
