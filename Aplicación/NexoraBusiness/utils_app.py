#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script de utilidades para Nexora Business
Facilita tareas comunes de mantenimiento
"""

import os
import sys
import sqlite3
from pathlib import Path


def crear_acceso_directo():
    """Crea un acceso directo de Windows para ejecutar la app"""
    try:
        import win32com.client
        
        desktop = Path.home() / "Desktop"
        ruta_app = os.path.dirname(os.path.abspath(__file__))
        
        shell = win32com.client.Dispatch("WScript.Shell")
        shortcut = shell.CreateShortCut(str(desktop / "Nexora Business.lnk"))
        shortcut.TargetPath = sys.executable
        shortcut.Arguments = os.path.join(ruta_app, "main.py")
        shortcut.WorkingDirectory = ruta_app
        shortcut.IconLocation = os.path.join(ruta_app, "assets", "icono.ico")
        shortcut.save()
        
        print("✓ Acceso directo creado en el escritorio")
        return True
    except Exception as e:
        print(f"✗ Error al crear acceso directo: {e}")
        return False


def limpiar_base_datos():
    """Limpia datos antiguos de la base de datos"""
    try:
        db_path = os.path.join(os.path.dirname(__file__), "nexora_business.db")
        
        if not os.path.exists(db_path):
            print("✗ Base de datos no encontrada")
            return
        
        conexion = sqlite3.connect(db_path)
        cursor = conexion.cursor()
        
        # Eliminar ventas canceladas hace más de 90 días
        cursor.execute("""
            DELETE FROM ventas 
            WHERE estado = 'Cancelado' 
            AND datetime(fecha_venta) < datetime('now', '-90 days')
        """)
        
        conexion.commit()
        print(f"✓ Base de datos limpiada (registros eliminados: {cursor.rowcount})")
        conexion.close()
    except Exception as e:
        print(f"✗ Error al limpiar BD: {e}")


def resetear_base_datos():
    """Resetea la base de datos (elimina todo)"""
    try:
        db_path = os.path.join(os.path.dirname(__file__), "nexora_business.db")
        
        if os.path.exists(db_path):
            respuesta = input("¿Está seguro de que desea eliminar la BD? (s/n): ")
            if respuesta.lower() == 's':
                os.remove(db_path)
                print("✓ Base de datos eliminada. Se recreará al iniciar la app")
            else:
                print("Cancelado")
        else:
            print("Base de datos no encontrada")
    except Exception as e:
        print(f"✗ Error: {e}")


def verificar_dependencias():
    """Verifica que todas las dependencias estén instaladas"""
    dependencias = [
        'customtkinter',
        'openpyxl',
        'reportlab',
        'matplotlib',
        'PIL'
    ]
    
    print("\nVerificando dependencias...\n")
    
    todas_ok = True
    for dep in dependencias:
        try:
            __import__(dep)
            print(f"✓ {dep}")
        except ImportError:
            print(f"✗ {dep} NO INSTALADO")
            todas_ok = False
    
    if not todas_ok:
        print("\n⚠️ Faltan dependencias. Ejecute:")
        print("pip install -r requirements.txt")
    else:
        print("\n✓ Todas las dependencias están instaladas")


def mostrar_menu():
    """Muestra el menú de opciones"""
    while True:
        print("\n" + "="*50)
        print("NEXORA BUSINESS - Utilidades")
        print("="*50)
        print("\n1. Verificar dependencias")
        print("2. Crear acceso directo (Windows)")
        print("3. Limpiar base de datos")
        print("4. Resetear base de datos")
        print("5. Salir")
        print("\n" + "="*50)
        
        opcion = input("Seleccione una opción: ").strip()
        
        if opcion == '1':
            verificar_dependencias()
        elif opcion == '2':
            crear_acceso_directo()
        elif opcion == '3':
            limpiar_base_datos()
        elif opcion == '4':
            resetear_base_datos()
        elif opcion == '5':
            print("Saliendo...")
            break
        else:
            print("Opción inválida")


if __name__ == "__main__":
    mostrar_menu()
