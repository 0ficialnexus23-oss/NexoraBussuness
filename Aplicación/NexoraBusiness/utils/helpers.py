import os
import re
from datetime import datetime


class Validadores:
    """Clase con validadores útiles"""
    
    @staticmethod
    def validar_email(email):
        """Valida un correo electrónico"""
        patron = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(patron, email) is not None
    
    @staticmethod
    def validar_telefono(telefono):
        """Valida un número de teléfono"""
        telefono = telefono.replace('-', '').replace(' ', '')
        return len(telefono) >= 7 and telefono.isdigit()
    
    @staticmethod
    def validar_cedula(cedula):
        """Valida formato de cédula - acepta números con guiones, espacios o puntos"""
        cedula = cedula.replace('-', '').replace('.', '').replace(' ', '')
        # Al menos 5 dígitos o caracteres
        return len(cedula) >= 5 and (cedula.isdigit() or cedula.isalnum())
    
    @staticmethod
    def validar_precio(precio):
        """Valida que sea un precio válido"""
        try:
            p = float(precio)
            return p > 0
        except:
            return False
    
    @staticmethod
    def validar_entero_positivo(valor):
        """Valida que sea un entero positivo"""
        try:
            v = int(valor)
            return v > 0
        except:
            return False
    
    @staticmethod
    def validar_usuario(usuario):
        """Valida que el usuario tenga al menos 3 caracteres"""
        return len(usuario) >= 3 and usuario.isalnum()
    
    @staticmethod
    def validar_contrasena(contrasena):
        """Valida que la contraseña tenga al menos 6 caracteres"""
        return len(contrasena) >= 6


class Formatos:
    """Clase con funciones de formato"""
    
    @staticmethod
    def formato_moneda(valor, moneda='$'):
        """Formatea un valor a moneda"""
        return f"{moneda}{valor:,.2f}"
    
    @staticmethod
    def formato_fecha(fecha):
        """Formatea una fecha a string"""
        if isinstance(fecha, str):
            return fecha
        return fecha.strftime("%d/%m/%Y") if fecha else ""
    
    @staticmethod
    def formato_hora(fecha):
        """Formatea una hora"""
        if isinstance(fecha, str):
            return fecha
        return fecha.strftime("%H:%M:%S") if fecha else ""
    
    @staticmethod
    def formato_fecha_hora(fecha):
        """Formatea una fecha y hora completa"""
        if isinstance(fecha, str):
            return fecha
        return fecha.strftime("%d/%m/%Y %H:%M:%S") if fecha else ""
    
    @staticmethod
    def formato_numero(valor):
        """Formatea un número con separadores de miles"""
        try:
            return f"{float(valor):,.2f}"
        except:
            return "0.00"
    
    @staticmethod
    def formato_codigo_venta(numero_venta):
        """Formatea un número de venta para mostrar"""
        return numero_venta if len(numero_venta) < 25 else numero_venta[-15:]


class Calculos:
    """Clase con cálculos comunes"""
    
    @staticmethod
    def calcular_impuesto(subtotal, porcentaje_impuesto):
        """Calcula el impuesto"""
        return round(subtotal * (porcentaje_impuesto / 100), 2)
    
    @staticmethod
    def calcular_total(subtotal, impuesto):
        """Calcula el total"""
        return round(subtotal + impuesto, 2)
    
    @staticmethod
    def calcular_cambio(total, monto_recibido):
        """Calcula el cambio"""
        cambio = monto_recibido - total
        return round(cambio, 2) if cambio >= 0 else 0
    
    @staticmethod
    def calcular_margen(precio_compra, precio_venta):
        """Calcula el margen de ganancia en porcentaje"""
        if precio_compra == 0:
            return 0
        return round(((precio_venta - precio_compra) / precio_compra) * 100, 2)
    
    @staticmethod
    def redondear(valor, decimales=2):
        """Redondea un valor"""
        return round(valor, decimales)


class Archivos:
    """Clase para operaciones con archivos"""
    
    @staticmethod
    def crear_carpeta_si_no_existe(ruta):
        """Crea una carpeta si no existe"""
        if not os.path.exists(ruta):
            os.makedirs(ruta)
            return True
        return False
    
    @staticmethod
    def obtener_ruta_proyecto():
        """Obtiene la ruta del proyecto"""
        return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    @staticmethod
    def obtener_ruta_reporte(tipo='pdf'):
        """Obtiene la ruta de reportes"""
        ruta = os.path.join(Archivos.obtener_ruta_proyecto(), 'reports', tipo)
        Archivos.crear_carpeta_si_no_existe(ruta)
        return ruta
    
    @staticmethod
    def obtener_ruta_backup():
        """Obtiene la ruta de backups"""
        ruta = os.path.join(Archivos.obtener_ruta_proyecto(), 'backups')
        Archivos.crear_carpeta_si_no_existe(ruta)
        return ruta
    
    @staticmethod
    def generar_nombre_archivo_con_timestamp(extension, prefijo=''):
        """Genera un nombre de archivo con timestamp"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        if prefijo:
            return f"{prefijo}_{timestamp}.{extension}"
        return f"{timestamp}.{extension}"


class Logger:
    """Clase para logging de eventos"""
    
    _archivo_log = os.path.join(Archivos.obtener_ruta_proyecto(), 'system.log')
    
    @staticmethod
    def registrar(mensaje, tipo='INFO'):
        """Registra un evento en el archivo de log"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_msg = f"[{timestamp}] [{tipo}] {mensaje}\n"
        
        try:
            with open(Logger._archivo_log, 'a', encoding='utf-8') as f:
                f.write(log_msg)
        except Exception as e:
            print(f"Error al escribir en log: {e}")
    
    @staticmethod
    def info(mensaje):
        """Registra un evento de información"""
        Logger.registrar(mensaje, 'INFO')
    
    @staticmethod
    def advertencia(mensaje):
        """Registra una advertencia"""
        Logger.registrar(mensaje, 'ADVERTENCIA')
    
    @staticmethod
    def error(mensaje):
        """Registra un error"""
        Logger.registrar(mensaje, 'ERROR')
    
    @staticmethod
    def exito(mensaje):
        """Registra un evento exitoso"""
        Logger.registrar(mensaje, 'ÉXITO')
