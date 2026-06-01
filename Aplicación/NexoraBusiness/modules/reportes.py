import customtkinter as ctk
from tkinter import messagebox, ttk
from database.ventas_db import VentasDB
from database.clientes_db import ClientesDB
from database.productos_db import ProductosDB
from utils.export_pdf import ExportarPDF
from utils.export_excel import ExportarExcel
from utils.helpers import Logger, Formatos
from datetime import datetime, timedelta


class ReportesWindow:
    """Ventana para gestionar reportes"""
    
    def __init__(self, parent, usuario):
        self.usuario = usuario
        self.parent = parent
        
        # Crear ventana
        self.window = ctk.CTkToplevel(parent)
        self.window.title("Reportes")
        self.window.geometry("1100x700")
        self.window.resizable(False, False)
        
        Logger.info(f"Ventana de reportes abierta por: {usuario['nombre']}")
        self._crear_interfaz()
    
    def _crear_interfaz(self):
        """Crea la interfaz de reportes"""
        
        # Frame superior
        frame_superior = ctk.CTkFrame(self.window, fg_color="#1a1a1a")
        frame_superior.pack(fill="x", padx=15, pady=15)
        
        titulo = ctk.CTkLabel(
            frame_superior,
            text="REPORTES",
            font=("Arial", 16, "bold"),
            text_color="#00a3ff"
        )
        titulo.pack(side="left")
        
        # Frame principal
        frame_principal = ctk.CTkFrame(self.window, fg_color="#0f0f0f")
        frame_principal.pack(fill="both", expand=True, padx=15, pady=15)
        
        # Frame lateral con opciones
        frame_opciones = ctk.CTkFrame(frame_principal, fg_color="#1a1a1a", width=280)
        frame_opciones.pack(side="left", fill="y", padx=(0, 15))
        frame_opciones.pack_propagate(False)
        
        # Título de opciones
        label_opciones = ctk.CTkLabel(
            frame_opciones,
            text="REPORTES DISPONIBLES",
            font=("Arial", 12, "bold"),
            text_color="#00a3ff"
        )
        label_opciones.pack(pady=15)
        
        # Botones de reportes
        reportes = [
            ("📊 Ventas Hoy", self._reporte_ventas_hoy),
            ("📊 Ventas Semana", self._reporte_ventas_semana),
            ("📊 Ventas Mes", self._reporte_ventas_mes),
            ("📦 Productos Más Vendidos", self._reporte_productos_vendidos),
            ("👥 Clientes Frecuentes", self._reporte_clientes_frecuentes),
            ("📈 Inventario Bajo", self._reporte_inventario_bajo),
        ]
        
        for texto, comando in reportes:
            btn = ctk.CTkButton(
                frame_opciones,
                text=texto,
                command=comando,
                width=250,
                height=40,
                font=("Arial", 11),
                fg_color="#252525",
                hover_color="#00a3ff",
                text_color="#ffffff",
                corner_radius=5
            )
            btn.pack(padx=15, pady=8)
        
        # Frame principal - Tabla de resultados
        frame_tabla = ctk.CTkFrame(frame_principal, fg_color="#0f0f0f")
        frame_tabla.pack(side="right", fill="both", expand=True)
        
        # Label del reporte actual
        self.label_reporte = ctk.CTkLabel(
            frame_tabla,
            text="Seleccione un reporte",
            font=("Arial", 12, "bold"),
            text_color="#00a3ff"
        )
        self.label_reporte.pack(pady=10)
        
        # Tabla
        self.tree = ttk.Treeview(frame_tabla, height=20)
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Estilo
        style = ttk.Style()
        style.theme_use('clam')
        style.configure(
            'Treeview',
            background='#252525',
            foreground='#ffffff',
            fieldbackground='#252525',
            borderwidth=0
        )
        style.map('Treeview', background=[('selected', '#00a3ff')])
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tree.yview)
        scrollbar.pack(side="right", fill="y")
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Frame inferior - Botones de exportación
        frame_inferior = ctk.CTkFrame(self.window, fg_color="#1a1a1a")
        frame_inferior.pack(fill="x", padx=15, pady=15)
        
        btn_pdf = ctk.CTkButton(
            frame_inferior,
            text="📄 Exportar a PDF",
            command=self._exportar_pdf,
            width=150,
            height=40,
            font=("Arial", 11, "bold"),
            fg_color="#FF6B6B"
        )
        btn_pdf.pack(side="left", padx=5)
        
        btn_excel = ctk.CTkButton(
            frame_inferior,
            text="📊 Exportar a Excel",
            command=self._exportar_excel,
            width=150,
            height=40,
            font=("Arial", 11, "bold"),
            fg_color="#00AA00"
        )
        btn_excel.pack(side="left", padx=5)
        
        # Variables para almacenar datos actuales
        self.reporte_actual = None
        self.datos_reporte = None
    
    def _limpiar_tabla(self):
        """Limpia la tabla"""
        for col in self.tree['columns']:
            self.tree.column(col, width=0)
        
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        self.tree['columns'] = ()
        self.tree['show'] = 'headings'
    
    def _reporte_ventas_hoy(self):
        """Reporte de ventas del día"""
        self.label_reporte.configure(text="Ventas del Día")
        self._limpiar_tabla()
        
        ventas = VentasDB.obtener_ventas_del_dia()
        
        if not ventas:
            messagebox.showinfo("Información", "No hay ventas registradas hoy")
            return
        
        self.tree['columns'] = ('Venta', 'Hora', 'Cliente', 'Subtotal', 'Impuesto', 'Total', 'Método')
        
        self.tree.column('Venta', width=120)
        self.tree.column('Hora', width=80)
        self.tree.column('Cliente', width=150)
        self.tree.column('Subtotal', width=100)
        self.tree.column('Impuesto', width=100)
        self.tree.column('Total', width=100)
        self.tree.column('Método', width=100)
        
        self.tree.heading('Venta', text='# Venta')
        self.tree.heading('Hora', text='Hora')
        self.tree.heading('Cliente', text='Cliente')
        self.tree.heading('Subtotal', text='Subtotal')
        self.tree.heading('Impuesto', text='Impuesto')
        self.tree.heading('Total', text='Total')
        self.tree.heading('Método', text='Método Pago')
        
        for venta in ventas:
            hora = str(venta['fecha_venta'])[11:16] if venta['fecha_venta'] else ''
            self.tree.insert('', 'end', values=(
                venta['numero_venta'][-10:],
                hora,
                venta['cliente_nombre'][:20],
                Formatos.formato_moneda(venta['subtotal']),
                Formatos.formato_moneda(venta['impuesto']),
                Formatos.formato_moneda(venta['total']),
                venta['metodo_pago']
            ))
        
        self.reporte_actual = 'ventas_hoy'
        self.datos_reporte = ventas
    
    def _reporte_ventas_semana(self):
        """Reporte de ventas de la semana"""
        self.label_reporte.configure(text="Ventas de la Semana")
        self._limpiar_tabla()
        
        fecha_fin = datetime.now().date()
        fecha_inicio = fecha_fin - timedelta(days=7)
        
        ventas = VentasDB.obtener_ventas_por_rango_fechas(str(fecha_inicio), str(fecha_fin))
        
        if not ventas:
            messagebox.showinfo("Información", "No hay ventas registradas esta semana")
            return
        
        self.tree['columns'] = ('Venta', 'Fecha', 'Cliente', 'Subtotal', 'Impuesto', 'Total')
        
        for col in ['Venta', 'Fecha', 'Cliente', 'Subtotal', 'Impuesto', 'Total']:
            self.tree.column(col, width=140)
            self.tree.heading(col, text=col)
        
        for venta in ventas:
            self.tree.insert('', 'end', values=(
                venta['numero_venta'][-8:],
                Formatos.formato_fecha(venta['fecha_venta']),
                venta['cliente_nombre'][:20],
                Formatos.formato_moneda(venta['subtotal']),
                Formatos.formato_moneda(venta['impuesto']),
                Formatos.formato_moneda(venta['total'])
            ))
        
        self.reporte_actual = 'ventas_semana'
        self.datos_reporte = ventas
    
    def _reporte_ventas_mes(self):
        """Reporte de ventas del mes"""
        self.label_reporte.configure(text="Ventas del Mes")
        self._limpiar_tabla()
        
        ventas = VentasDB.obtener_ventas_del_mes()
        
        if not ventas:
            messagebox.showinfo("Información", "No hay ventas registradas este mes")
            return
        
        self.tree['columns'] = ('Venta', 'Fecha', 'Cliente', 'Subtotal', 'Impuesto', 'Total')
        
        for col in ['Venta', 'Fecha', 'Cliente', 'Subtotal', 'Impuesto', 'Total']:
            self.tree.column(col, width=140)
            self.tree.heading(col, text=col)
        
        for venta in ventas:
            self.tree.insert('', 'end', values=(
                venta['numero_venta'][-8:],
                Formatos.formato_fecha(venta['fecha_venta']),
                venta['cliente_nombre'][:20],
                Formatos.formato_moneda(venta['subtotal']),
                Formatos.formato_moneda(venta['impuesto']),
                Formatos.formato_moneda(venta['total'])
            ))
        
        self.reporte_actual = 'ventas_mes'
        self.datos_reporte = ventas
    
    def _reporte_productos_vendidos(self):
        """Reporte de productos más vendidos"""
        self.label_reporte.configure(text="Productos Más Vendidos")
        self._limpiar_tabla()
        
        productos = VentasDB.obtener_productos_mas_vendidos(15)
        
        if not productos:
            messagebox.showinfo("Información", "No hay ventas registradas")
            return
        
        self.tree['columns'] = ('Código', 'Producto', 'Cantidad', 'Ingresos')
        
        self.tree.column('Código', width=100)
        self.tree.column('Producto', width=300)
        self.tree.column('Cantidad', width=150)
        self.tree.column('Ingresos', width=150)
        
        self.tree.heading('Código', text='Código')
        self.tree.heading('Producto', text='Producto')
        self.tree.heading('Cantidad', text='Cantidad Vendida')
        self.tree.heading('Ingresos', text='Ingresos')
        
        for producto in productos:
            self.tree.insert('', 'end', values=(
                producto['codigo'],
                producto['nombre'][:40],
                producto['cantidad_vendida'],
                Formatos.formato_moneda(producto['ingresos'])
            ))
        
        self.reporte_actual = 'productos_vendidos'
        self.datos_reporte = productos
    
    def _reporte_clientes_frecuentes(self):
        """Reporte de clientes más frecuentes"""
        self.label_reporte.configure(text="Clientes Más Frecuentes")
        self._limpiar_tabla()
        
        clientes = ClientesDB.obtener_clientes_frecuentes(15)
        
        if not clientes:
            messagebox.showinfo("Información", "No hay clientes registrados")
            return
        
        self.tree['columns'] = ('Nombre', 'Cédula', 'Compras', 'Total Gastado')
        
        self.tree.column('Nombre', width=250)
        self.tree.column('Cédula', width=120)
        self.tree.column('Compras', width=150)
        self.tree.column('Total Gastado', width=180)
        
        self.tree.heading('Nombre', text='Cliente')
        self.tree.heading('Cédula', text='Cédula')
        self.tree.heading('Compras', text='# Compras')
        self.tree.heading('Total Gastado', text='Total Gastado')
        
        for cliente in clientes:
            self.tree.insert('', 'end', values=(
                f"{cliente['nombre']} {cliente['apellido']}",
                cliente['cedula'],
                cliente['numero_compras'],
                Formatos.formato_moneda(cliente['total_gastado'])
            ))
        
        self.reporte_actual = 'clientes_frecuentes'
        self.datos_reporte = clientes
    
    def _reporte_inventario_bajo(self):
        """Reporte de inventario bajo"""
        self.label_reporte.configure(text="Productos con Stock Bajo")
        self._limpiar_tabla()
        
        productos = ProductosDB.obtener_productos_stock_bajo()
        
        if not productos:
            messagebox.showinfo("Información", "Todos los productos tienen stock normal")
            return
        
        self.tree['columns'] = ('Código', 'Producto', 'Categoría', 'Stock Actual', 'Stock Mín.', 'Faltante')
        
        self.tree.column('Código', width=80)
        self.tree.column('Producto', width=200)
        self.tree.column('Categoría', width=100)
        self.tree.column('Stock Actual', width=100)
        self.tree.column('Stock Mín.', width=100)
        self.tree.column('Faltante', width=100)
        
        self.tree.heading('Código', text='Código')
        self.tree.heading('Producto', text='Producto')
        self.tree.heading('Categoría', text='Categoría')
        self.tree.heading('Stock Actual', text='Stock Actual')
        self.tree.heading('Stock Mín.', text='Stock Mín.')
        self.tree.heading('Faltante', text='Faltante para Mín.')
        
        for producto in productos:
            faltante = producto['stock_minimo'] - producto['stock']
            self.tree.insert('', 'end', values=(
                producto['codigo'],
                producto['nombre'][:30],
                producto['categoria'],
                producto['stock'],
                producto['stock_minimo'],
                faltante
            ))
        
        self.reporte_actual = 'inventario_bajo'
        self.datos_reporte = productos
    
    def _exportar_pdf(self):
        """Exporta el reporte actual a PDF"""
        if not self.reporte_actual:
            messagebox.showwarning("Advertencia", "No hay reporte seleccionado")
            return
        
        if self.reporte_actual == 'ventas_hoy':
            fecha_inicio = datetime.now().date()
            fecha_fin = fecha_inicio
            ExportarPDF.generar_reporte_ventas(self.datos_reporte, str(fecha_inicio), str(fecha_fin), {})
            messagebox.showinfo("Éxito", "Reporte PDF generado en reports/pdf/")
        else:
            messagebox.showinfo("Información", "PDF disponible solo para reportes de ventas")
    
    def _exportar_excel(self):
        """Exporta el reporte actual a Excel"""
        if not self.reporte_actual:
            messagebox.showwarning("Advertencia", "No hay reporte seleccionado")
            return
        
        try:
            if self.reporte_actual == 'ventas_hoy' or self.reporte_actual == 'ventas_semana' or self.reporte_actual == 'ventas_mes':
                ExportarExcel.generar_reporte_ventas(self.datos_reporte, "reporte", "ventas")
            elif self.reporte_actual == 'clientes_frecuentes':
                ExportarExcel.generar_clientes(self.datos_reporte)
            elif self.reporte_actual == 'inventario_bajo':
                ExportarExcel.generar_inventario(self.datos_reporte)
            else:
                messagebox.showinfo("Información", "Excel no disponible para este reporte")
                return
            
            messagebox.showinfo("Éxito", "Reporte Excel generado en reports/excel/")
        except Exception as e:
            messagebox.showerror("Error", f"Error al exportar: {e}")
