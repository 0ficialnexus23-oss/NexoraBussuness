import shutil
import os
from datetime import datetime
from utils.helpers import Archivos, Logger


class Backup:
    """Gestiona copias de seguridad de la base de datos"""
    
    @staticmethod
    def crear_backup():
        """Crea un backup de la base de datos"""
        try:
            from database.db import DB_PATH
            
            ruta_backup = Archivos.obtener_ruta_backup()
            
            # Crear nombre del archivo de backup
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre_backup = f"nexora_backup_{timestamp}.db"
            ruta_archivo_backup = os.path.join(ruta_backup, nombre_backup)
            
            # Copiar archivo de base de datos
            shutil.copy2(DB_PATH, ruta_archivo_backup)
            
            Logger.exito(f"Backup creado: {ruta_archivo_backup}")
            print(f"✓ Backup creado exitosamente: {ruta_archivo_backup}")
            return ruta_archivo_backup
            
        except Exception as e:
            Logger.error(f"Error al crear backup: {e}")
            print(f"✗ Error al crear backup: {e}")
            return None
    
    @staticmethod
    def restaurar_backup(ruta_backup):
        """Restaura la base de datos desde un backup"""
        try:
            from database.db import DB_PATH
            
            if not os.path.exists(ruta_backup):
                Logger.error(f"Archivo de backup no encontrado: {ruta_backup}")
                return False
            
            # Hacer backup del archivo actual antes de restaurar
            backup_actual = os.path.join(
                Archivos.obtener_ruta_backup(),
                f"nexora_backup_anterior_{datetime.now().strftime('%Y%m%d_%H%M%S')}.db"
            )
            shutil.copy2(DB_PATH, backup_actual)
            
            # Restaurar
            shutil.copy2(ruta_backup, DB_PATH)
            
            Logger.exito(f"Backup restaurado: {ruta_backup}")
            print(f"✓ Backup restaurado exitosamente")
            return True
            
        except Exception as e:
            Logger.error(f"Error al restaurar backup: {e}")
            print(f"✗ Error al restaurar backup: {e}")
            return False
    
    @staticmethod
    def listar_backups():
        """Lista todos los backups disponibles"""
        try:
            ruta_backup = Archivos.obtener_ruta_backup()
            
            if not os.path.exists(ruta_backup):
                return []
            
            archivos = os.listdir(ruta_backup)
            archivos_backup = [f for f in archivos if f.startswith('nexora_backup_') and f.endswith('.db')]
            
            # Ordenar por fecha más reciente primero
            archivos_backup.sort(reverse=True)
            
            return [os.path.join(ruta_backup, f) for f in archivos_backup]
            
        except Exception as e:
            Logger.error(f"Error al listar backups: {e}")
            return []
    
    @staticmethod
    def eliminar_backup_antiguo(dias=30):
        """Elimina backups más antiguos de X días"""
        try:
            from time import time
            
            ruta_backup = Archivos.obtener_ruta_backup()
            tiempo_limite = time() - (dias * 24 * 60 * 60)
            
            if not os.path.exists(ruta_backup):
                return 0
            
            archivos = os.listdir(ruta_backup)
            archivos_backup = [f for f in archivos if f.startswith('nexora_backup_') and f.endswith('.db')]
            
            eliminados = 0
            for archivo in archivos_backup:
                ruta_archivo = os.path.join(ruta_backup, archivo)
                tiempo_archivo = os.path.getmtime(ruta_archivo)
                
                if tiempo_archivo < tiempo_limite:
                    os.remove(ruta_archivo)
                    eliminados += 1
                    Logger.info(f"Backup antiguo eliminado: {archivo}")
            
            if eliminados > 0:
                Logger.exito(f"{eliminados} backup(s) antiguo(s) eliminado(s)")
            
            return eliminados
            
        except Exception as e:
            Logger.error(f"Error al eliminar backups antiguos: {e}")
            return 0
    
    @staticmethod
    def obtener_tamano_backup(ruta_backup):
        """Obtiene el tamaño de un archivo de backup en MB"""
        try:
            if os.path.exists(ruta_backup):
                tamano_bytes = os.path.getsize(ruta_backup)
                tamano_mb = tamano_bytes / (1024 * 1024)
                return round(tamano_mb, 2)
            return 0
        except:
            return 0
    
    @staticmethod
    def obtener_fecha_backup(ruta_backup):
        """Obtiene la fecha de creación de un backup"""
        try:
            if os.path.exists(ruta_backup):
                timestamp = os.path.getmtime(ruta_backup)
                fecha = datetime.fromtimestamp(timestamp)
                return fecha.strftime("%d/%m/%Y %H:%M:%S")
            return ""
        except:
            return ""
