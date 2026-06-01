import customtkinter as ctk
from tkinter import messagebox, ttk
from database.productos_db import ProductosDB
from utils.helpers import Validadores, Logger, Formatos


class ProductosWindow:
    """Ventana para gestionar productos"""
    
    def __init__(self, parent, usuario):
        self.usuario = usuario
        self.parent = parent
        
        # Crear ventana
        self.window = ctk.CTkToplevel(parent)
        self.window.title("Gestión de Productos")
        self.window.geometry("1000x700")
        self.window.resizable(False, False)
        
        Logger.info(f"Ventana de productos abierta por: {usuario['nombre']}")
        self._crear_interfaz()
        self._cargar_productos()
    
    def _crear_interfaz(self):
        """Crea la interfaz de productos"""
        
        # Frame superior
        frame_superior = ctk.CTkFrame(self.window, fg_color="#1a1a1a")
        frame_superior.pack(fill="x", padx=15, pady=15)
        
        titulo = ctk.CTkLabel(
            frame_superior,
            text="GESTIÓN DE PRODUCTOS",
            font=("Arial", 16, "bold"),
            text_color="#00a3ff"
        )
        titulo.pack(side="left")
        
        # Frame de búsqueda
        frame_busqueda = ctk.CTkFrame(frame_superior, fg_color="#1a1a1a")
        frame_busqueda.pack(side="right")
        
        self.entry_buscar = ctk.CTkEntry(
            frame_busqueda,
            placeholder_text="Buscar producto...",
            width=200,
            height=35,
            font=("Arial", 11)
        )
        self.entry_buscar.pack(side="left", padx=5)
        
        btn_buscar = ctk.CTkButton(
            frame_busqueda,
            text="Buscar",
            command=self._buscar_productos,
            width=80,
            height=35,
            font=("Arial", 11)
        )
        btn_buscar.pack(side="left", padx=5)
        
        # Frame de botones de acción
        frame_acciones = ctk.CTkFrame(self.window, fg_color="#1a1a1a")
        frame_acciones.pack(fill="x", padx=15, pady=10)
        
        btn_nuevo = ctk.CTkButton(
            frame_acciones,
            text="+ Nuevo Producto",
            command=self._nuevo_producto,
            fg_color="#00a3ff",
            hover_color="#0088cc",
            font=("Arial", 11, "bold")
        )
        btn_nuevo.pack(side="left", padx=5)
        
        btn_editar = ctk.CTkButton(
            frame_acciones,
            text="✏️ Editar",
            command=self._editar_producto,
            fg_color="#FFA500",
            hover_color="#FF8C00",
            font=("Arial", 11)
        )
        btn_editar.pack(side="left", padx=5)
        
        btn_eliminar = ctk.CTkButton(
            frame_acciones,
            text="🗑️ Eliminar",
            command=self._eliminar_producto,
            fg_color="#FF6B6B",
            hover_color="#FF4444",
            font=("Arial", 11)
        )
        btn_eliminar.pack(side="left", padx=5)
        
        btn_recargar = ctk.CTkButton(
            frame_acciones,
            text="🔄 Recargar",
            command=self._cargar_productos,
            fg_color="#888888",
            hover_color="#666666",
            font=("Arial", 11)
        )
        btn_recargar.pack(side="left", padx=5)
        
        # Tabla de productos
        frame_tabla = ctk.CTkFrame(self.window, fg_color="#0f0f0f")
        frame_tabla.pack(fill="both", expand=True, padx=15, pady=(0, 15))
        
        # Crear treeview
        self.tree = ttk.Treeview(
            frame_tabla,
            columns=('ID', 'Código', 'Nombre', 'Categoría', 'Precio', 'Stock', 'Mín.'),
            height=20,
            show='headings'
        )
        
        # Configurar columnas
        columnas_config = [
            ('ID', 50),
            ('Código', 80),
            ('Nombre', 250),
            ('Categoría', 120),
            ('Precio', 80),
            ('Stock', 80),
            ('Mín.', 60)
        ]
        
        for col, ancho in columnas_config:
            self.tree.column(col, width=ancho)
            self.tree.heading(col, text=col)
        
        # Estilo de treeview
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
        
        self.tree.pack(fill="both", expand=True)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tree.yview)
        scrollbar.pack(side="right", fill="y")
        self.tree.configure(yscrollcommand=scrollbar.set)
    
    def _cargar_productos(self):
        """Carga los productos en la tabla"""
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Cargar productos
        productos = ProductosDB.obtener_todos_productos()
        for producto in productos:
            self.tree.insert('', 'end', values=(
                producto['id'],
                producto['codigo'],
                producto['nombre'],
                producto['categoria'],
                Formatos.formato_moneda(producto['precio']),
                producto['stock'],
                producto['stock_minimo']
            ))
    
    def _buscar_productos(self):
        """Busca productos"""
        termino = self.entry_buscar.get().strip()
        
        if not termino:
            self._cargar_productos()
            return
        
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        productos = ProductosDB.buscar_productos(termino)
        for producto in productos:
            self.tree.insert('', 'end', values=(
                producto['id'],
                producto['codigo'],
                producto['nombre'],
                producto['categoria'],
                Formatos.formato_moneda(producto['precio']),
                producto['stock'],
                producto['stock_minimo']
            ))
    
    def _nuevo_producto(self):
        """Abre el formulario para crear un nuevo producto"""
        ProductoFormWindow(self.window, None, self._cargar_productos)
    
    def _editar_producto(self):
        """Edita un producto seleccionado"""
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Seleccione un producto para editar")
            return
        
        item = self.tree.item(seleccion[0])
        producto_id = item['values'][0]
        ProductoFormWindow(self.window, producto_id, self._cargar_productos)
    
    def _eliminar_producto(self):
        """Elimina un producto"""
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Seleccione un producto para eliminar")
            return
        
        if messagebox.askyesno("Confirmación", "¿Está seguro de que desea eliminar este producto?"):
            item = self.tree.item(seleccion[0])
            producto_id = item['values'][0]
            
            if ProductosDB.eliminar_producto(producto_id):
                Logger.exito(f"Producto eliminado: ID {producto_id}")
                messagebox.showinfo("Éxito", "Producto eliminado correctamente")
                self._cargar_productos()
            else:
                messagebox.showerror("Error", "No se puede eliminar este producto")


class ProductoFormWindow(ctk.CTkToplevel):
    """Ventana para crear/editar un producto"""
    
    def __init__(self, parent, producto_id=None, callback=None):
        super().__init__(parent)
        
        self.title("Nuevo Producto" if not producto_id else "Editar Producto")
        self.geometry("500x600")
        self.resizable(False, False)
        
        self.producto_id = producto_id
        self.callback = callback
        self.producto = None
        
        if producto_id:
            self.producto = ProductosDB.obtener_producto_por_id(producto_id)
        
        self._crear_formulario()
    
    def _crear_formulario(self):
        """Crea el formulario de producto"""
        
        frame = ctk.CTkFrame(self, fg_color="#1a1a1a")
        frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        campos = [
            ("Código", 'codigo'),
            ("Nombre", 'nombre'),
            ("Descripción", 'descripcion'),
            ("Categoría", 'categoria'),
            ("Precio", 'precio'),
            ("Stock", 'stock'),
            ("Stock Mínimo", 'stock_minimo'),
        ]
        
        self.entries = {}
        
        for label_text, campo in campos:
            label = ctk.CTkLabel(
                frame,
                text=label_text,
                font=("Arial", 11, "bold"),
                text_color="#ffffff"
            )
            label.pack(anchor="w", pady=(15, 5))
            
            entry = ctk.CTkEntry(
                frame,
                width=400,
                height=35,
                font=("Arial", 11),
                fg_color="#252525"
            )
            entry.pack(pady=(0, 5))
            
            if self.producto and campo in self.producto:
                entry.insert(0, str(self.producto[campo]))
            
            self.entries[campo] = entry
        
        # Botones
        frame_botones = ctk.CTkFrame(frame, fg_color="#1a1a1a")
        frame_botones.pack(pady=20)
        
        btn_guardar = ctk.CTkButton(
            frame_botones,
            text="Guardar",
            command=self._guardar,
            fg_color="#00a3ff",
            hover_color="#0088cc",
            width=150,
            height=40,
            font=("Arial", 12, "bold")
        )
        btn_guardar.pack(side="left", padx=10)
        
        btn_cancelar = ctk.CTkButton(
            frame_botones,
            text="Cancelar",
            command=self.destroy,
            fg_color="#FF6B6B",
            hover_color="#FF4444",
            width=150,
            height=40,
            font=("Arial", 12, "bold")
        )
        btn_cancelar.pack(side="left", padx=10)
    
    def _guardar(self):
        """Guarda el producto"""
        
        # Validar campos
        codigo = self.entries['codigo'].get().strip()
        nombre = self.entries['nombre'].get().strip()
        descripcion = self.entries['descripcion'].get().strip()
        categoria = self.entries['categoria'].get().strip()
        precio_str = self.entries['precio'].get().strip()
        stock_str = self.entries['stock'].get().strip()
        stock_min_str = self.entries['stock_minimo'].get().strip()
        
        if not all([codigo, nombre, categoria, precio_str, stock_str, stock_min_str]):
            messagebox.showwarning("Advertencia", "Complete todos los campos obligatorios")
            return
        
        if not Validadores.validar_precio(precio_str):
            messagebox.showerror("Error", "Precio inválido")
            return
        
        if not Validadores.validar_entero_positivo(stock_str):
            messagebox.showerror("Error", "Stock debe ser un número positivo")
            return
        
        if not Validadores.validar_entero_positivo(stock_min_str):
            messagebox.showerror("Error", "Stock mínimo debe ser un número positivo")
            return
        
        precio = float(precio_str)
        stock = int(stock_str)
        stock_minimo = int(stock_min_str)
        
        try:
            if self.producto_id:
                # Actualizar
                if ProductosDB.actualizar_producto(
                    self.producto_id, nombre, descripcion, categoria, precio, stock_minimo
                ):
                    Logger.exito(f"Producto actualizado: {nombre}")
                    messagebox.showinfo("Éxito", "Producto actualizado correctamente")
                    self.destroy()
                    if self.callback:
                        self.callback()
            else:
                # Crear
                if ProductosDB.codigo_existe(codigo):
                    messagebox.showerror("Error", "El código ya existe")
                    return
                
                ProductosDB.crear_producto(codigo, nombre, descripcion, categoria, precio, stock, stock_minimo)
                Logger.exito(f"Producto creado: {nombre}")
                messagebox.showinfo("Éxito", "Producto creado correctamente")
                self.destroy()
                if self.callback:
                    self.callback()
        except Exception as e:
            Logger.error(f"Error al guardar producto: {e}")
            messagebox.showerror("Error", f"Error al guardar: {e}")
