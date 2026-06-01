#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script de pruebas para Nexora Business
Verifica el funcionamiento básico de la aplicación
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from database.db import db
from database.usuarios_db import UsuariosDB
from database.productos_db import ProductosDB
from database.clientes_db import ClientesDB
from database.ventas_db import VentasDB
from utils.helpers import Validadores, Formatos, Calculos


def prueba_usuarios():
    """Prueba funciones de usuarios"""
    print("\n" + "="*50)
    print("PRUEBA: Usuarios")
    print("="*50)
    
    try:
        # Crear usuario
        resultado = UsuariosDB.crear_usuario("usuario_test", "password123", "Usuario Test", "Empleado")
        print("✓ Crear usuario" if resultado else "✗ Crear usuario")
        
        # Autenticar
        usuario = UsuariosDB.autenticar("admin", "admin123")
        print("✓ Autenticar usuario" if usuario else "✗ Autenticar usuario")
        
        # Obtener usuario
        usuario_id = UsuariosDB.obtener_usuario_por_id(1)
        print("✓ Obtener usuario" if usuario_id else "✗ Obtener usuario")
        
        # Listar usuarios
        usuarios = UsuariosDB.obtener_todos_usuarios()
        print(f"✓ Listar usuarios ({len(usuarios)} usuarios)" if usuarios else "✗ Listar usuarios")
        
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def prueba_productos():
    """Prueba funciones de productos"""
    print("\n" + "="*50)
    print("PRUEBA: Productos")
    print("="*50)
    
    try:
        # Crear producto
        producto_id = ProductosDB.crear_producto(
            "TEST001", "Producto Test", "Descripción", "Electrónica", 100.0, 50, 10
        )
        print("✓ Crear producto" if producto_id else "✗ Crear producto")
        
        # Obtener producto
        producto = ProductosDB.obtener_producto_por_id(producto_id)
        print("✓ Obtener producto" if producto else "✗ Obtener producto")
        
        # Buscar producto
        productos = ProductosDB.buscar_productos("Producto")
        print(f"✓ Buscar producto ({len(productos)} encontrados)" if productos else "✗ Buscar producto")
        
        # Actualizar stock
        resultado = ProductosDB.actualizar_stock(producto_id, 10, 'restar')
        print("✓ Actualizar stock" if resultado else "✗ Actualizar stock")
        
        # Listar productos
        productos = ProductosDB.obtener_todos_productos()
        print(f"✓ Listar productos ({len(productos)} productos)" if productos else "✗ Listar productos")
        
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def prueba_clientes():
    """Prueba funciones de clientes"""
    print("\n" + "="*50)
    print("PRUEBA: Clientes")
    print("="*50)
    
    try:
        # Crear cliente
        cliente_id = ClientesDB.crear_cliente(
            "Juan", "Pérez", "12345678", "juan@email.com", "555-1234",
            "Calle Principal 123", "México", "CDMX", "28000", "Cliente test"
        )
        print("✓ Crear cliente" if cliente_id else "✗ Crear cliente")
        
        # Obtener cliente
        cliente = ClientesDB.obtener_cliente_por_id(cliente_id)
        print("✓ Obtener cliente" if cliente else "✗ Obtener cliente")
        
        # Buscar cliente
        clientes = ClientesDB.buscar_clientes("Juan")
        print(f"✓ Buscar cliente ({len(clientes)} encontrados)" if clientes else "✗ Buscar cliente")
        
        # Listar clientes
        clientes = ClientesDB.obtener_todos_clientes()
        print(f"✓ Listar clientes ({len(clientes)} clientes)" if clientes else "✗ Listar clientes")
        
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def prueba_ventas():
    """Prueba funciones de ventas"""
    print("\n" + "="*50)
    print("PRUEBA: Ventas")
    print("="*50)
    
    try:
        # Crear venta
        venta_id = VentasDB.crear_venta(
            cliente_id=1,
            usuario_id=1,
            subtotal=500.0,
            impuesto=80.0,
            total=580.0,
            cambio=20.0,
            metodo_pago="Efectivo",
            notas="Venta de prueba"
        )
        print("✓ Crear venta" if venta_id else "✗ Crear venta")
        
        # Obtener venta
        venta = VentasDB.obtener_venta_por_id(venta_id)
        print("✓ Obtener venta" if venta else "✗ Obtener venta")
        
        # Listar ventas
        ventas = VentasDB.obtener_todas_ventas()
        print(f"✓ Listar ventas ({len(ventas)} ventas)" if ventas else "✗ Listar ventas")
        
        # Totales
        total_hoy = VentasDB.obtener_total_ventas_hoy()
        print(f"✓ Total ventas hoy: ${total_hoy:.2f}")
        
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def prueba_validadores():
    """Prueba validadores"""
    print("\n" + "="*50)
    print("PRUEBA: Validadores")
    print("="*50)
    
    try:
        # Email
        resultado = Validadores.validar_email("test@example.com")
        print("✓ Validar email" if resultado else "✗ Validar email")
        
        # Teléfono
        resultado = Validadores.validar_telefono("555-1234567")
        print("✓ Validar teléfono" if resultado else "✗ Validar teléfono")
        
        # Precio
        resultado = Validadores.validar_precio("100.50")
        print("✓ Validar precio" if resultado else "✗ Validar precio")
        
        # Contraseña
        resultado = Validadores.validar_contrasena("password123")
        print("✓ Validar contraseña" if resultado else "✗ Validar contraseña")
        
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def prueba_formatos():
    """Prueba funciones de formato"""
    print("\n" + "="*50)
    print("PRUEBA: Formatos")
    print("="*50)
    
    try:
        # Moneda
        resultado = Formatos.formato_moneda(1500.50)
        print(f"✓ Formato moneda: {resultado}" if resultado else "✗ Formato moneda")
        
        # Número
        resultado = Formatos.formato_numero(1234.567)
        print(f"✓ Formato número: {resultado}" if resultado else "✗ Formato número")
        
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def prueba_calculos():
    """Prueba funciones de cálculo"""
    print("\n" + "="*50)
    print("PRUEBA: Cálculos")
    print("="*50)
    
    try:
        # Impuesto
        impuesto = Calculos.calcular_impuesto(500, 16)
        print(f"✓ Calcular impuesto: ${impuesto:.2f}" if impuesto == 80 else f"✗ Calcular impuesto")
        
        # Total
        total = Calculos.calcular_total(500, 80)
        print(f"✓ Calcular total: ${total:.2f}" if total == 580 else f"✗ Calcular total")
        
        # Cambio
        cambio = Calculos.calcular_cambio(580, 600)
        print(f"✓ Calcular cambio: ${cambio:.2f}" if cambio == 20 else f"✗ Calcular cambio")
        
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def ejecutar_todas_pruebas():
    """Ejecuta todas las pruebas"""
    print("\n" + "="*60)
    print("NEXORA BUSINESS - PRUEBAS UNITARIAS")
    print("="*60)
    
    resultados = []
    
    # Ejecutar pruebas
    resultados.append(("Usuarios", prueba_usuarios()))
    resultados.append(("Productos", prueba_productos()))
    resultados.append(("Clientes", prueba_clientes()))
    resultados.append(("Ventas", prueba_ventas()))
    resultados.append(("Validadores", prueba_validadores()))
    resultados.append(("Formatos", prueba_formatos()))
    resultados.append(("Cálculos", prueba_calculos()))
    
    # Resumen
    print("\n" + "="*60)
    print("RESUMEN DE PRUEBAS")
    print("="*60)
    
    exitosas = sum(1 for _, resultado in resultados if resultado)
    total = len(resultados)
    
    for nombre, resultado in resultados:
        estado = "✓ PASÓ" if resultado else "✗ FALLÓ"
        print(f"{nombre}: {estado}")
    
    print("\n" + "-"*60)
    print(f"Total: {exitosas}/{total} pruebas exitosas")
    print("-"*60 + "\n")
    
    return exitosas == total


if __name__ == "__main__":
    try:
        # Ejecutar pruebas
        todas_ok = ejecutar_todas_pruebas()
        
        # Salir con código apropiado
        sys.exit(0 if todas_ok else 1)
    except Exception as e:
        print(f"\n✗ Error fatal: {e}")
        sys.exit(1)
