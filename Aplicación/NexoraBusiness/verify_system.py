#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Verificador de Sistema - Nexora Business
Comprueba que el entorno está configurado correctamente
"""

import sys
import os
import platform
import subprocess
from pathlib import Path

def imprimir_titulo():
    """Imprime el título del verificador"""
    print("\n" + "="*70)
    print(" NEXORA BUSINESS - VERIFICADOR DE SISTEMA ".center(70))
    print("="*70 + "\n")

def verificar_python():
    """Verifica la versión de Python"""
    print("🐍 Verificando Python...")
    version = sys.version_info
    print(f"   Python {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("   ❌ ERROR: Se requiere Python 3.8 o superior")
        return False
    
    print("   ✓ Python OK")
    return True

def verificar_sistema_operativo():
    """Verifica el sistema operativo"""
    print("\n🖥️  Verificando Sistema Operativo...")
    so = platform.system()
    version = platform.release()
    print(f"   {so} {version}")
    
    if so != "Windows":
        print("   ⚠️  ADVERTENCIA: Este sistema está optimizado para Windows")
        return True
    
    print("   ✓ SO OK")
    return True

def verificar_dependencias():
    """Verifica que todas las dependencias están instaladas"""
    print("\n📦 Verificando Dependencias...")
    
    dependencias = [
        'customtkinter',
        'openpyxl',
        'reportlab',
        'matplotlib',
        'numpy',
        'PIL'
    ]
    
    todas_ok = True
    
    for dep in dependencias:
        try:
            __import__(dep)
            print(f"   ✓ {dep}")
        except ImportError:
            print(f"   ❌ {dep} NO INSTALADO")
            todas_ok = False
    
    if not todas_ok:
        print("\n   ⚠️  Faltan dependencias. Ejecute:")
        print("   pip install -r requirements.txt")
    
    return todas_ok

def verificar_archivos():
    """Verifica que existen los archivos esenciales"""
    print("\n📁 Verificando Archivos...")
    
    archivos_esenciales = [
        'main.py',
        'config.py',
        'requirements.txt',
        'database/db.py',
        'modules/login.py',
        'modules/dashboard.py',
        'utils/helpers.py'
    ]
    
    carpeta_actual = Path(__file__).parent
    todas_ok = True
    
    for archivo in archivos_esenciales:
        ruta = carpeta_actual / archivo
        if ruta.exists():
            print(f"   ✓ {archivo}")
        else:
            print(f"   ❌ {archivo} NO ENCONTRADO")
            todas_ok = False
    
    return todas_ok

def verificar_carpetas():
    """Verifica que existen las carpetas necesarias"""
    print("\n📂 Verificando Carpetas...")
    
    carpetas = ['database', 'modules', 'utils', 'reports', 'backups', 'assets']
    carpeta_actual = Path(__file__).parent
    todas_ok = True
    
    for carpeta in carpetas:
        ruta = carpeta_actual / carpeta
        if ruta.exists():
            print(f"   ✓ {carpeta}/")
        else:
            print(f"   ⚠️  {carpeta}/ (será creada al iniciar)")
    
    return todas_ok

def verificar_database():
    """Verifica el estado de la base de datos"""
    print("\n🗄️  Verificando Base de Datos...")
    
    carpeta_actual = Path(__file__).parent
    db_file = carpeta_actual / 'nexora_business.db'
    
    if db_file.exists():
        tamaño = db_file.stat().st_size / 1024  # KB
        print(f"   ✓ Base de datos existe ({tamaño:.1f} KB)")
    else:
        print(f"   ⚠️  Base de datos no existe (será creada al iniciar)")
    
    return True

def verificar_espacio_disco():
    """Verifica el espacio disponible en disco"""
    print("\n💾 Verificando Espacio en Disco...")
    
    try:
        import shutil
        carpeta_actual = Path(__file__).parent
        stats = shutil.disk_usage(carpeta_actual)
        
        # Bytes disponibles convertidos a GB
        espacio_libre = stats.free / (1024 * 1024 * 1024)  # GB
        print(f"   Espacio libre: {espacio_libre:.1f} GB")
        
        if espacio_libre < 0.5:
            print("   ❌ ERROR: Espacio insuficiente (se requieren 500 MB)")
            return False
        
        print("   ✓ Espacio OK")
        return True
    except Exception as e:
        print(f"   ⚠️  No se pudo verificar espacio: {e}")
        return True

def resumen_final(resultados):
    """Muestra el resumen final"""
    print("\n" + "="*70)
    print(" RESUMEN ".center(70))
    print("="*70 + "\n")
    
    if all(resultados.values()):
        print("✅ TODO ESTÁ CORRECTO - PUEDE INICIAR LA APLICACIÓN")
        print("\nEjecute: python main.py\n")
        return True
    else:
        print("⚠️  CORRIJA LOS ERRORES ANTES DE CONTINUAR")
        print("\nProblemas encontrados:")
        for verificacion, resultado in resultados.items():
            if not resultado:
                print(f"  • {verificacion}")
        print()
        return False

def main():
    """Función principal"""
    imprimir_titulo()
    
    resultados = {
        'Python': verificar_python(),
        'Sistema Operativo': verificar_sistema_operativo(),
        'Archivos': verificar_archivos(),
        'Carpetas': verificar_carpetas(),
        'Base de Datos': verificar_database(),
        'Espacio en Disco': verificar_espacio_disco(),
    }
    
    # Las dependencias son opcionales si no están instaladas
    deps_ok = verificar_dependencias()
    if not deps_ok:
        print("\n⚠️  ADVERTENCIA: Instale las dependencias antes de ejecutar")
    
    exito = resumen_final(resultados)
    
    print("="*70 + "\n")
    
    return 0 if exito else 1

if __name__ == '__main__':
    sys.exit(main())
