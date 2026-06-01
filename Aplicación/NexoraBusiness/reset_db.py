#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para resetear la base de datos de Nexora Business
"""

import os
import sys

def resetear_base_datos():
    """Resetea la base de datos eliminándola y recreándola"""
    
    db_path = os.path.join(os.path.dirname(__file__), 'nexora_business.db')
    
    print("=" * 60)
    print("RESETEAR BASE DE DATOS - NEXORA BUSINESS")
    print("=" * 60)
    
    # Eliminar base de datos si existe
    if os.path.exists(db_path):
        try:
            os.remove(db_path)
            print(f"✓ Base de datos eliminada: {db_path}")
        except Exception as e:
            print(f"✗ Error al eliminar BD: {e}")
            print("  Intente cerrar la aplicación y ejecute de nuevo")
            sys.exit(1)
    else:
        print(f"⚠️  Base de datos no encontrada: {db_path}")
    
    # Recrear la base de datos
    try:
        from database.db import db
        print("✓ Base de datos recreada correctamente")
        print("✓ Usuario admin creado: admin / admin123")
        print("✓ Configuración por defecto inicializada")
    except Exception as e:
        print(f"✗ Error al recrear BD: {e}")
        sys.exit(1)
    
    print("\n" + "=" * 60)
    print("✅ RESET COMPLETADO - Ejecute: python main.py")
    print("=" * 60 + "\n")

if __name__ == '__main__':
    resetear_base_datos()
