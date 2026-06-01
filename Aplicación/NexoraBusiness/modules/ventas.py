import customtkinter as ctk
from tkinter import messagebox, ttk
from database.ventas_db import VentasDB
from database.clientes_db import ClientesDB
from database.productos_db import ProductosDB
from utils.helpers import Validadores, Logger, Formatos, Calculos
from utils.export_pdf import ExportarPDF
from database.db import db


class VentasWindow:
    """Ventana para gestionar ventas"""
    
    def __init__(self, parent, usuario):
        self.usuario = usuario
        self.parent = parent
        self.venta_actual = None
        self.carrito = []
        
        # Crear ventana
        self.window = ctk.CTkToplevel(parent)
        self.window.title("Sistema de Ventas")
        self.window.geometry("1200x800")
        self.window.resizable(False, False)
        
        Logger.info(f"Ventana de ventas abierta por: {usuario['nombre']}")
        self._crear_interfaz()
    
    def _crear_interfaz(self):
        """Crea la interfaz de ventas"""
        
        # Frame superior
        frame_superior = ctk.CTkFrame(self.window, fg_color="#1a1a1a")
        frame_superior.pack(fill="x", padx=15, pady=15)
        
        titulo = ctk.CTkLabel(
            frame_superior,
            text="SISTEMA DE VENTAS",
            font=("Arial", 16, "bold"),
            text_color="#00a3ff"
        )
        titulo.pack(side="left")
        
        # Frame principal
        frame_principal = ctk.CTkFrame(self.window, fg_color="#0f0f0f")
        frame_principal.pack(fill="both", expand=True, padx=15, pady=15)
        
        # Frame izquierdo - Productos y cliente
        frame_izq = ctk.CTkFrame(frame_principal, fg_color="#1a1a1a", corner_radius=10)
        frame_izq.pack(side="left", fill="both", expand=True, padx=(0, 10))
        
        # Seleccionar cliente
        label_cliente = ctk.CTkLabel(frame_izq, text="Cliente", font=("Arial", 11, "bold"), text_color="#ffffff")
        label_cliente.pack(anchor="w", padx=15, pady=(15, 5))
        
        frame_cliente = ctk.CTkFrame(frame_izq, fg_color="#1a1a1a")
        frame_cliente.pack(fill="x", padx=15, pady=(0, 10))
        
        self.combo_cliente = ctk.CTkComboBox(
            frame_cliente,
            values=self._obtener_clientes(),
            width=250,
            height=35,
            font=("Arial", 11),
            fg_color="#252525"
        )
        self.combo_cliente.pack(side="left", padx=5)
        
        btn_nuevo_cliente = ctk.CTkButton(
            frame_cliente,
            text="+ Nuevo",
            command=self._nuevo_cliente_rapido,
            width=100,
            height=35,
            font=("Arial", 11)
        )
        btn_nuevo_cliente.pack(side="left", padx=5)
        
        # Productos
        label_productos = ctk.CTkLabel(frame_izq, text="Agregar Producto", font=("Arial", 11, "bold"), text_color="#ffffff")
        label_productos.pack(anchor="w", padx=15, pady=(15, 5))
        
        frame_producto = ctk.CTkFrame(frame_izq, fg_color="#1a1a1a")
        frame_producto.pack(fill="x", padx=15, pady=(0, 10))
        
        self.combo_producto = ctk.CTkComboBox(
            frame_producto,
            values=self._obtener_productos(),
            width=250,
            height=35,
            font=("Arial", 11),
            fg_color="#252525"
        )
        self.combo_producto.pack(side="left", padx=5)
        
        # Cantidad
        label_cantidad = ctk.CTkLabel(frame_producto, text="Cant.", font=("Arial", 10), text_color="#ffffff")
        label_cantidad.pack(side="left", padx=(10, 0))
        
        self.entry_cantidad = ctk.CTkEntry(
            frame_producto,
            placeholder_text="1",
            width=60,
            height=35,
            font=("Arial", 11),
            fg_color="#252525"
        )
        self.entry_cantidad.pack(side="left", padx=5)
        self.entry_cantidad.insert(0, "1")
        
        btn_agregar = ctk.CTkButton(
            frame_producto,
            text="Agregar",
            command=self._agregar_a_carrito,
            width=80,
            height=35,
            font=("Arial", 11),
            fg_color="#00a3ff"
        )
        btn_agregar.pack(side="left", padx=5)
        
        # Carrito
        label_carrito = ctk.CTkLabel(frame_izq, text="Carrito de Compras", font=("Arial", 11, "bold"), text_color="#ffffff")
        label_carrito.pack(anchor="w", padx=15, pady=(15, 5))
        
        frame_tabla = ctk.CTkFrame(frame_izq, fg_color="#0f0f0f")
        frame_tabla.pack(fill="both", expand=True, padx=15, pady=(0, 10))
        
        self.tree_carrito = ttk.Treeview(
            frame_tabla,
            columns=('Código', 'Producto', 'Cantidad', 'Precio', 'Subtotal'),
            height=12,
            show='headings'
        )
        
        self.tree_carrito.column('Código', width=70)
        self.tree_carrito.column('Producto', width=180)
        self.tree_carrito.column('Cantidad', width=70)
        self.tree_carrito.column('Precio', width=70)
        self.tree_carrito.column('Subtotal', width=80)
        
        self.tree_carrito.heading('Código', text='Código')
        self.tree_carrito.heading('Producto', text='Producto')
        self.tree_carrito.heading('Cantidad', text='Cantidad')
        self.tree_carrito.heading('Precio', text='Precio')
        self.tree_carrito.heading('Subtotal', text='Subtotal')
        
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('Treeview', background='#252525', foreground='#ffffff', fieldbackground='#252525')
        style.map('Treeview', background=[('selected', '#00a3ff')])
        
        self.tree_carrito.pack(fill="both", expand=True)
        
        btn_eliminar_item = ctk.CTkButton(
            frame_izq,
            text="🗑️ Eliminar del Carrito",
            command=self._eliminar_del_carrito,
            width=200,
            height=35,
            font=("Arial", 11),
            fg_color="#FF6B6B"
        )
        btn_eliminar_item.pack(padx=15, pady=(0, 15))
        
        # Frame derecho - Resumen y pago
        frame_der = ctk.CTkFrame(frame_principal, fg_color="#1a1a1a", corner_radius=10, width=280)
        frame_der.pack(side="right", fill="both", padx=(10, 0))
        frame_der.pack_propagate(False)
        
        # Resumen
        label_resumen = ctk.CTkLabel(frame_der, text="RESUMEN", font=("Arial", 13, "bold"), text_color="#00a3ff")
        label_resumen.pack(pady=15)
        
        # Subtotal
        frame_subtotal = ctk.CTkFrame(frame_der, fg_color="#1a1a1a")
        frame_subtotal.pack(fill="x", padx=15, pady=5)
        
        ctk.CTkLabel(frame_subtotal, text="Subtotal:", font=("Arial", 11), text_color="#ffffff").pack(side="left")
        self.label_subtotal = ctk.CTkLabel(frame_subtotal, text="$0.00", font=("Arial", 11, "bold"), text_color="#00a3ff")
        self.label_subtotal.pack(side="right")
        
        # Impuesto
        frame_impuesto = ctk.CTkFrame(frame_der, fg_color="#1a1a1a")
        frame_impuesto.pack(fill="x", padx=15, pady=5)
        
        ctk.CTkLabel(frame_impuesto, text="Impuesto (16%):", font=("Arial", 11), text_color="#ffffff").pack(side="left")
        self.label_impuesto = ctk.CTkLabel(frame_impuesto, text="$0.00", font=("Arial", 11, "bold"), text_color="#FFA500")
        self.label_impuesto.pack(side="right")
        
        # Total
        frame_total = ctk.CTkFrame(frame_der, fg_color="#252525", corner_radius=5)
        frame_total.pack(fill="x", padx=15, pady=15)
        
        ctk.CTkLabel(frame_total, text="TOTAL:", font=("Arial", 12, "bold"), text_color="#ffffff").pack(side="left", padx=10, pady=10)
        self.label_total = ctk.CTkLabel(frame_total, text="$0.00", font=("Arial", 14, "bold"), text_color="#00a3ff")
        self.label_total.pack(side="right", padx=10, pady=10)
        
        # Método de pago
        label_metodo = ctk.CTkLabel(frame_der, text="Método de Pago", font=("Arial", 11, "bold"), text_color="#ffffff")
        label_metodo.pack(anchor="w", padx=15, pady=(15, 5))
        
        self.combo_metodo = ctk.CTkComboBox(
            frame_der,
            values=["Efectivo", "Tarjeta", "Cheque"],
            width=250,
            height=35,
            font=("Arial", 11),
            fg_color="#252525"
        )
        self.combo_metodo.pack(padx=15, pady=(0, 10))
        self.combo_metodo.set("Efectivo")
        
        # Monto recibido
        label_recibido = ctk.CTkLabel(frame_der, text="Monto Recibido", font=("Arial", 11, "bold"), text_color="#ffffff")
        label_recibido.pack(anchor="w", padx=15, pady=(10, 5))
        
        self.entry_recibido = ctk.CTkEntry(
            frame_der,
            placeholder_text="0.00",
            width=250,
            height=35,
            font=("Arial", 11),
            fg_color="#252525"
        )
        self.entry_recibido.pack(padx=15, pady=(0, 10))
        self.entry_recibido.bind('<KeyRelease>', lambda e: self._calcular_cambio())
        
        # Cambio
        frame_cambio = ctk.CTkFrame(frame_der, fg_color="#1a1a1a")
        frame_cambio.pack(fill="x", padx=15, pady=10)
        
        ctk.CTkLabel(frame_cambio, text="Cambio:", font=("Arial", 11), text_color="#ffffff").pack(side="left")
        self.label_cambio = ctk.CTkLabel(frame_cambio, text="$0.00", font=("Arial", 11, "bold"), text_color="#00a3ff")
        self.label_cambio.pack(side="right")
        
        # Botones de acción
        btn_procesar = ctk.CTkButton(
            frame_der,
            text="✓ PROCESAR VENTA",
            command=self._procesar_venta,
            width=250,
            height=45,
            font=("Arial", 12, "bold"),
            fg_color="#00ff00",
            hover_color="#00cc00",
            text_color="#000000"
        )
        btn_procesar.pack(padx=15, pady=10)
        
        btn_limpiar = ctk.CTkButton(
            frame_der,
            text="Limpiar",
            command=self._limpiar_carrito,
            width=250,
            height=35,
            font=("Arial", 11),
            fg_color="#FF6B6B"
        )
        btn_limpiar.pack(padx=15, pady=5)
    
    def _obtener_clientes(self):
        """Obtiene lista de clientes para el combo"""
        clientes = ClientesDB.obtener_todos_clientes()
        return [f"{c['nombre']} {c['apellido']} ({c['cedula']})" for c in clientes]
    
    def _obtener_productos(self):
        """Obtiene lista de productos para el combo"""
        productos = ProductosDB.obtener_todos_productos()
        return [f"{p['codigo']} - {p['nombre']}" for p in productos]
    
    def _agregar_a_carrito(self):
        """Agrega un producto al carrito"""
        try:
            if not self.combo_cliente.get():
                messagebox.showwarning("Advertencia", "Seleccione un cliente")
                return
            
            producto_str = self.combo_producto.get()
            if not producto_str:
                messagebox.showwarning("Advertencia", "Seleccione un producto")
                return
            
            cantidad_str = self.entry_cantidad.get().strip()
            if not cantidad_str or not Validadores.validar_entero_positivo(cantidad_str):
                messagebox.showerror("Error", "Cantidad inválida")
                return
            
            cantidad = int(cantidad_str)
            codigo = producto_str.split(" - ")[0]
            producto = ProductosDB.obtener_producto_por_codigo(codigo)
            
            if not producto:
                messagebox.showerror("Error", "Producto no encontrado")
                return
            
            if producto['stock'] < cantidad:
                messagebox.showerror("Error", f"Stock insuficiente. Disponible: {producto['stock']}")
                return
            
            # Verificar si el producto ya está en el carrito
            for item in self.carrito:
                if item['producto_id'] == producto['id']:
                    item['cantidad'] += cantidad
                    self._actualizar_tabla_carrito()
                    return
            
            # Agregar al carrito
            self.carrito.append({
                'producto_id': producto['id'],
                'codigo': producto['codigo'],
                'nombre': producto['nombre'],
                'cantidad': cantidad,
                'precio_unitario': producto['precio']
            })
            
            self._actualizar_tabla_carrito()
            self.entry_cantidad.delete(0, "end")
            self.entry_cantidad.insert(0, "1")
            
        except Exception as e:
            Logger.error(f"Error al agregar al carrito: {e}")
            messagebox.showerror("Error", f"Error: {e}")
    
    def _actualizar_tabla_carrito(self):
        """Actualiza la tabla del carrito"""
        # Limpiar tabla
        for item in self.tree_carrito.get_children():
            self.tree_carrito.delete(item)
        
        subtotal = 0
        
        # Agregar items
        for item in self.carrito:
            subtotal_item = item['cantidad'] * item['precio_unitario']
            subtotal += subtotal_item
            
            self.tree_carrito.insert('', 'end', values=(
                item['codigo'],
                item['nombre'][:30],
                item['cantidad'],
                Formatos.formato_moneda(item['precio_unitario']),
                Formatos.formato_moneda(subtotal_item)
            ))
        
        # Calcular impuesto
        impuesto = Calculos.calcular_impuesto(subtotal, 16)
        total = Calculos.calcular_total(subtotal, impuesto)
        
        # Actualizar labels
        self.label_subtotal.configure(text=Formatos.formato_moneda(subtotal))
        self.label_impuesto.configure(text=Formatos.formato_moneda(impuesto))
        self.label_total.configure(text=Formatos.formato_moneda(total))
        
        self._calcular_cambio()
    
    def _calcular_cambio(self):
        """Calcula el cambio"""
        try:
            monto_recibido_str = self.entry_recibido.get().strip()
            
            if not monto_recibido_str:
                self.label_cambio.configure(text="$0.00")
                return
            
            monto_recibido = float(monto_recibido_str)
            
            # Obtener total
            total_str = self.label_total.cget("text").replace("$", "").replace(",", "")
            total = float(total_str)
            
            cambio = Calculos.calcular_cambio(total, monto_recibido)
            self.label_cambio.configure(text=Formatos.formato_moneda(cambio))
            
        except:
            self.label_cambio.configure(text="$0.00")
    
    def _eliminar_del_carrito(self):
        """Elimina un item del carrito"""
        seleccion = self.tree_carrito.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Seleccione un producto para eliminar")
            return
        
        item = self.tree_carrito.item(seleccion[0])
        codigo = item['values'][0]
        
        self.carrito = [p for p in self.carrito if p['codigo'] != codigo]
        self._actualizar_tabla_carrito()
    
    def _limpiar_carrito(self):
        """Limpia el carrito"""
        self.carrito = []
        self._actualizar_tabla_carrito()
        self.entry_recibido.delete(0, "end")
    
    def _procesar_venta(self):
        """Procesa la venta"""
        try:
            if not self.carrito:
                messagebox.showwarning("Advertencia", "El carrito está vacío")
                return
            
            # Obtener datos del cliente
            cliente_str = self.combo_cliente.get()
            cedula = cliente_str.split("(")[1].rstrip(")")
            cliente = ClientesDB.obtener_cliente_por_cedula(cedula)
            
            if not cliente:
                messagebox.showerror("Error", "Cliente no encontrado")
                return
            
            # Calcular totales
            subtotal = sum(p['cantidad'] * p['precio_unitario'] for p in self.carrito)
            impuesto = Calculos.calcular_impuesto(subtotal, 16)
            total = Calculos.calcular_total(subtotal, impuesto)
            
            # Cambio
            monto_recibido_str = self.entry_recibido.get().strip()
            monto_recibido = float(monto_recibido_str) if monto_recibido_str else total
            cambio = Calculos.calcular_cambio(total, monto_recibido)
            
            # Crear venta
            venta_id = VentasDB.crear_venta(
                cliente['id'],
                self.usuario['id'],
                subtotal,
                impuesto,
                total,
                cambio,
                self.combo_metodo.get(),
                ""
            )
            
            # Agregar detalles y actualizar stock
            for producto in self.carrito:
                VentasDB.agregar_detalle_venta(
                    venta_id,
                    producto['producto_id'],
                    producto['cantidad'],
                    producto['precio_unitario']
                )
                ProductosDB.actualizar_stock(producto['producto_id'], producto['cantidad'], 'restar')
            
            # Obtener venta y detalles para factura
            venta = VentasDB.obtener_venta_por_id(venta_id)
            detalles = VentasDB.obtener_detalles_venta(venta_id)
            
            # Obtener config empresa
            empresa_config = {}
            for config in db.obtener_todos('SELECT * FROM configuracion'):
                empresa_config[config['clave']] = config['valor']
            
            # Generar factura PDF
            ExportarPDF.generar_factura(venta, cliente, detalles, empresa_config)
            
            Logger.exito(f"Venta procesada: #{venta['numero_venta']} - ${total:.2f}")
            
            messagebox.showinfo(
                "Éxito",
                f"Venta procesada correctamente\n\n"
                f"# Venta: {venta['numero_venta']}\n"
                f"Cliente: {cliente['nombre']} {cliente['apellido']}\n"
                f"Total: ${total:.2f}\n"
                f"Cambio: ${cambio:.2f}\n\n"
                f"Factura guardada en reports/pdf/"
            )
            
            self._limpiar_carrito()
            self.combo_cliente.set("")
            self.combo_producto.set("")
            self.parent._actualizar_estadisticas()
            self.parent._crear_graficos()
            
        except Exception as e:
            Logger.error(f"Error al procesar venta: {e}")
            messagebox.showerror("Error", f"Error al procesar venta: {e}")
    
    def _nuevo_cliente_rapido(self):
        """Crea un cliente rápidamente"""
        window = ctk.CTkToplevel(self.window)
        window.title("Nuevo Cliente Rápido")
        window.geometry("400x300")
        window.resizable(False, False)
        
        frame = ctk.CTkFrame(window, fg_color="#1a1a1a")
        frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        entries = {}
        
        for label_text, campo in [("Nombre", 'nombre'), ("Apellido", 'apellido'), ("Cédula", 'cedula')]:
            label = ctk.CTkLabel(frame, text=label_text, font=("Arial", 11, "bold"))
            label.pack(anchor="w", pady=(10, 5))
            
            entry = ctk.CTkEntry(frame, width=300, height=35, fg_color="#252525")
            entry.pack(pady=(0, 10))
            entries[campo] = entry
        
        def guardar():
            nombre = entries['nombre'].get().strip()
            apellido = entries['apellido'].get().strip()
            cedula = entries['cedula'].get().strip()
            
            if not all([nombre, apellido, cedula]):
                messagebox.showwarning("Advertencia", "Complete todos los campos")
                return
            
            ClientesDB.crear_cliente(nombre, apellido, cedula, "", "", "", "", "", "", "")
            
            # Actualizar combo
            self.combo_cliente.configure(values=self._obtener_clientes())
            self.combo_cliente.set(f"{nombre} {apellido} ({cedula})")
            
            window.destroy()
            messagebox.showinfo("Éxito", "Cliente creado correctamente")
        
        btn_guardar = ctk.CTkButton(frame, text="Guardar", command=guardar, width=300, height=40)
        btn_guardar.pack(pady=20)
