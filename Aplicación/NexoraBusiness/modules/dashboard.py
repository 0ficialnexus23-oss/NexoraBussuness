import customtkinter as ctk
from tkinter import messagebox
from database.db import db
from database.productos_db import ProductosDB
from database.clientes_db import ClientesDB
from database.ventas_db import VentasDB
from modules.productos import ProductosWindow
from modules.clientes import ClientesWindow
from modules.ventas import VentasWindow
from modules.reportes import ReportesWindow
from modules.configuracion import ConfiguracionWindow
from utils.helpers import Formatos, Logger, Archivos
from utils.backup import Backup
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from datetime import datetime
import threading


class DashboardWindow(ctk.CTk):
    """Ventana principal del dashboard"""
    
    def __init__(self, usuario):
        super().__init__()
        
        self.usuario = usuario
        self.title(f"Nexora Business - Dashboard ({usuario['nombre']})")
        self.geometry("1400x900")
        
        # Tema oscuro
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Crear interfaz
        self._crear_interfaz()
        self._actualizar_estadisticas()
        self._crear_graficos()
        
        # Centrar ventana
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - (1400 // 2)
        y = (self.winfo_screenheight() // 2) - (900 // 2)
        self.geometry(f"1400x900+{x}+{y}")
        
        Logger.info(f"Dashboard abierto por: {usuario['nombre']}")
    
    def _crear_interfaz(self):
        """Crea la interfaz del dashboard"""
        
        # Frame superior con controles
        frame_superior = ctk.CTkFrame(self, fg_color="#1a1a1a", height=60)
        frame_superior.pack(fill="x", padx=0, pady=0)
        
        # Título
        titulo = ctk.CTkLabel(
            frame_superior,
            text="NEXORA BUSINESS - DASHBOARD",
            font=("Arial", 18, "bold"),
            text_color="#00a3ff"
        )
        titulo.pack(side="left", padx=20, pady=15)
        
        # Usuario actual
        usuario_label = ctk.CTkLabel(
            frame_superior,
            text=f"Bienvenido: {self.usuario['nombre']} ({self.usuario['rol']})",
            font=("Arial", 11),
            text_color="#888888"
        )
        usuario_label.pack(side="right", padx=20, pady=15)
        
        # Frame lateral
        frame_lateral = ctk.CTkFrame(self, fg_color="#1a1a1a", width=200)
        frame_lateral.pack(side="left", fill="y", padx=0, pady=0)
        
        # Título del menú
        menu_titulo = ctk.CTkLabel(
            frame_lateral,
            text="MENÚ",
            font=("Arial", 14, "bold"),
            text_color="#00a3ff"
        )
        menu_titulo.pack(pady=20)
        
        # Botones del menú
        botones_menu = [
            ("📊 Dashboard", self._actualizar_estadisticas),
            ("🛍️  Ventas", self._abrir_ventas),
            ("📦 Productos", self._abrir_productos),
            ("👥 Clientes", self._abrir_clientes),
            ("📈 Reportes", self._abrir_reportes),
            ("⚙️ Configuración", self._abrir_configuracion),
            ("💾 Backup", self._crear_backup),
        ]
        
        for texto, comando in botones_menu:
            btn = ctk.CTkButton(
                frame_lateral,
                text=texto,
                command=comando,
                width=180,
                height=40,
                font=("Arial", 12),
                fg_color="#252525",
                hover_color="#00a3ff",
                text_color="#ffffff",
                corner_radius=5
            )
            btn.pack(padx=15, pady=8)
        
        # Frame principal
        self.frame_principal = ctk.CTkFrame(self, fg_color="#0f0f0f")
        self.frame_principal.pack(fill="both", expand=True, padx=15, pady=15)
        
        # Frame de estadísticas
        frame_stats = ctk.CTkFrame(self.frame_principal, fg_color="#1a1a1a")
        frame_stats.pack(fill="x", pady=(0, 15))
        
        # Tarjetas de estadísticas
        self.tarjetas = {}
        estadisticas = [
            ("Ventas Hoy", "ventas_hoy", "$0.00"),
            ("Ventas Mes", "ventas_mes", "$0.00"),
            ("Productos", "total_productos", "0"),
            ("Clientes", "total_clientes", "0"),
            ("Stock Bajo", "stock_bajo", "0"),
        ]
        
        for titulo, clave, valor in estadisticas:
            tarjeta = self._crear_tarjeta(frame_stats, titulo, clave, valor)
            self.tarjetas[clave] = tarjeta
        
        # Frame de gráficos
        self.frame_graficos = ctk.CTkFrame(self.frame_principal, fg_color="#1a1a1a")
        self.frame_graficos.pack(fill="both", expand=True)
    
    def _crear_tarjeta(self, parent, titulo, clave, valor):
        """Crea una tarjeta de estadística"""
        frame = ctk.CTkFrame(parent, fg_color="#252525", corner_radius=10)
        frame.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        
        # Título
        label_titulo = ctk.CTkLabel(
            frame,
            text=titulo,
            font=("Arial", 11),
            text_color="#888888"
        )
        label_titulo.pack(pady=(15, 5))
        
        # Valor
        label_valor = ctk.CTkLabel(
            frame,
            text=valor,
            font=("Arial", 24, "bold"),
            text_color="#00a3ff"
        )
        label_valor.pack(pady=(0, 15))
        
        return label_valor
    
    def _actualizar_estadisticas(self):
        """Actualiza las estadísticas del dashboard"""
        try:
            stats = db.obtener_estadisticas_generales()
            
            # Actualizar tarjetas
            self.tarjetas['ventas_hoy'].configure(
                text=Formatos.formato_moneda(stats['ventas_hoy'])
            )
            self.tarjetas['ventas_mes'].configure(
                text=Formatos.formato_moneda(stats['ventas_mes'])
            )
            self.tarjetas['total_productos'].configure(
                text=str(stats['total_productos'])
            )
            self.tarjetas['total_clientes'].configure(
                text=str(stats['total_clientes'])
            )
            self.tarjetas['stock_bajo'].configure(
                text=str(stats['stock_bajo'])
            )
            
        except Exception as e:
            Logger.error(f"Error al actualizar estadísticas: {e}")
    
    def _crear_graficos(self):
        """Crea los gráficos del dashboard"""
        try:
            # Limpiar frame de gráficos
            for widget in self.frame_graficos.winfo_children():
                widget.destroy()
            
            # Frame de dos gráficos
            frame_charts = ctk.CTkFrame(self.frame_graficos, fg_color="#0f0f0f")
            frame_charts.pack(fill="both", expand=True)
            
            # Gráfico 1: Productos más vendidos
            frame_chart1 = ctk.CTkFrame(frame_charts, fg_color="#1a1a1a", corner_radius=10)
            frame_chart1.pack(side="left", fill="both", expand=True, padx=5, pady=5)
            
            productos_vendidos = VentasDB.obtener_productos_mas_vendidos(5)
            if productos_vendidos:
                fig1 = plt.figure(figsize=(5, 4), facecolor='#1a1a1a')
                ax1 = fig1.add_subplot(111)
                
                nombres = [p['nombre'][:15] for p in productos_vendidos]
                cantidades = [p['cantidad_vendida'] for p in productos_vendidos]
                
                ax1.bar(range(len(nombres)), cantidades, color='#00a3ff', edgecolor='#0088cc')
                ax1.set_xticks(range(len(nombres)))
                ax1.set_xticklabels(nombres, rotation=45, ha='right', color='#ffffff', fontsize=8)
                ax1.set_ylabel('Cantidad', color='#ffffff', fontsize=9)
                ax1.set_title('Productos Más Vendidos', color='#00a3ff', fontsize=11, fontweight='bold')
                ax1.tick_params(colors='#888888')
                fig1.patch.set_facecolor('#1a1a1a')
                
                canvas1 = FigureCanvasTkAgg(fig1, master=frame_chart1)
                canvas1.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)
            
            # Gráfico 2: Ventas últimos 7 días
            frame_chart2 = ctk.CTkFrame(frame_charts, fg_color="#1a1a1a", corner_radius=10)
            frame_chart2.pack(side="right", fill="both", expand=True, padx=5, pady=5)
            
            ventas = VentasDB.obtener_todas_ventas()
            if ventas:
                fig2 = plt.figure(figsize=(5, 4), facecolor='#1a1a1a')
                ax2 = fig2.add_subplot(111)
                
                # Agrupar por día
                dias_ventas = {}
                for venta in ventas[-30:]:
                    fecha = str(venta['fecha_venta'])[:10]
                    if fecha not in dias_ventas:
                        dias_ventas[fecha] = 0
                    dias_ventas[fecha] += venta['total']
                
                fechas = list(dias_ventas.keys())[-7:] if len(dias_ventas) > 0 else []
                totales = [dias_ventas[f] for f in fechas]
                
                if fechas:
                    ax2.plot(range(len(fechas)), totales, marker='o', color='#00a3ff', linewidth=2, markersize=6)
                    ax2.fill_between(range(len(fechas)), totales, alpha=0.3, color='#00a3ff')
                    ax2.set_xticks(range(len(fechas)))
                    ax2.set_xticklabels([f[-5:] for f in fechas], color='#ffffff', fontsize=8)
                    ax2.set_ylabel('Venta ($)', color='#ffffff', fontsize=9)
                    ax2.set_title('Ventas Últimos 7 Días', color='#00a3ff', fontsize=11, fontweight='bold')
                
                ax2.tick_params(colors='#888888')
                fig2.patch.set_facecolor('#1a1a1a')
                
                canvas2 = FigureCanvasTkAgg(fig2, master=frame_chart2)
                canvas2.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)
            
        except Exception as e:
            Logger.error(f"Error al crear gráficos: {e}")
    
    def _abrir_ventas(self):
        """Abre la ventana de ventas"""
        VentasWindow(self, self.usuario)
    
    def _abrir_productos(self):
        """Abre la ventana de productos"""
        ProductosWindow(self, self.usuario)
    
    def _abrir_clientes(self):
        """Abre la ventana de clientes"""
        ClientesWindow(self, self.usuario)
    
    def _abrir_reportes(self):
        """Abre la ventana de reportes"""
        ReportesWindow(self, self.usuario)
    
    def _abrir_configuracion(self):
        """Abre la ventana de configuración"""
        if self.usuario['rol'] == 'Administrador':
            ConfiguracionWindow(self, self.usuario)
        else:
            messagebox.showerror("Acceso Denegado", "Solo administradores pueden acceder a la configuración")
    
    def _crear_backup(self):
        """Crea un backup de la base de datos"""
        try:
            # Ejecutar en thread para no bloquear la UI
            thread = threading.Thread(target=self._crear_backup_thread)
            thread.daemon = True
            thread.start()
        except Exception as e:
            Logger.error(f"Error al crear backup: {e}")
            messagebox.showerror("Error", f"Error al crear backup: {e}")
    
    def _crear_backup_thread(self):
        """Crea el backup en un thread separado"""
        ruta = Backup.crear_backup()
        if ruta:
            messagebox.showinfo("Éxito", f"Backup creado exitosamente en:\n{ruta}")
        else:
            messagebox.showerror("Error", "Error al crear el backup")
