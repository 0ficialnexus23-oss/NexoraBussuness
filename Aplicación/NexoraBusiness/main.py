#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
NEXORA BUSINESS
Sistema de Gestión Empresarial Profesional
Desarrollado con Python, CustomTkinter y SQLite

Autor: Senior Developer
Versión: 1.0.0
Fecha: 2024
"""

import customtkinter as ctk
import sys
import os
from modules.login import mostrar_login
from modules.dashboard import DashboardWindow
from database.db import db
from utils.helpers import Logger, Archivos
import threading


class AplicacionPrincipal:
    """Clase principal de la aplicación"""
    
    def __init__(self):
        """Inicializa la aplicación"""
        self.usuario_logueado = None
        Logger.info("=== NEXORA BUSINESS - INICIANDO ===")
        
        # Crear carpetas necesarias
        Archivos.crear_carpeta_si_no_existe(Archivos.obtener_ruta_reporte('pdf'))
        Archivos.crear_carpeta_si_no_existe(Archivos.obtener_ruta_reporte('excel'))
        Archivos.crear_carpeta_si_no_existe(Archivos.obtener_ruta_backup())
        
        print("\n" + "="*60)
        print("        NEXORA BUSINESS - SISTEMA DE GESTIÓN")
        print("="*60 + "\n")
    
    def ejecutar(self):
        """Ejecuta la aplicación"""
        try:
            # Mostrar login
            self.usuario_logueado = mostrar_login()
            
            if not self.usuario_logueado:
                Logger.info("Aplicación cerrada desde login")
                sys.exit(0)
            
            # Abrir dashboard
            dashboard = DashboardWindow(self.usuario_logueado)
            dashboard.mainloop()
            
            # Cerrar conexión a BD
            db.cerrar()
            Logger.info("=== NEXORA BUSINESS - FINALIZADO ===")
            
        except Exception as e:
            Logger.error(f"Error crítico en aplicación: {e}")
            print(f"Error: {e}")
            sys.exit(1)


def main():
    """Punto de entrada de la aplicación"""
    app = AplicacionPrincipal()
    app.ejecutar()


if __name__ == "__main__":
    main()
