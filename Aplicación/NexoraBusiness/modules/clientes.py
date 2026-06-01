import customtkinter as ctk
from tkinter import messagebox, ttk
from database.clientes_db import ClientesDB
from utils.helpers import Validadores, Logger


class ClientesWindow:
    """Ventana para gestionar clientes"""
    
    def __init__(self, parent, usuario):
        self.usuario = usuario
        self.parent = parent
        
        # Crear ventana
        self.window = ctk.CTkToplevel(parent)
        self.window.title("Gestión de Clientes")
        self.window.geometry("1000x700")
        self.window.resizable(False, False)
        
        Logger.info(f"Ventana de clientes abierta por: {usuario['nombre']}")
        self._crear_interfaz()
        self._cargar_clientes()
    
    def _crear_interfaz(self):
        """Crea la interfaz de clientes"""
        
        # Frame superior
        frame_superior = ctk.CTkFrame(self.window, fg_color="#1a1a1a")
        frame_superior.pack(fill="x", padx=15, pady=15)
        
        titulo = ctk.CTkLabel(
            frame_superior,
            text="GESTIÓN DE CLIENTES",
            font=("Arial", 16, "bold"),
            text_color="#00a3ff"
        )
        titulo.pack(side="left")
        
        # Frame de búsqueda
        frame_busqueda = ctk.CTkFrame(frame_superior, fg_color="#1a1a1a")
        frame_busqueda.pack(side="right")
        
        self.entry_buscar = ctk.CTkEntry(
            frame_busqueda,
            placeholder_text="Buscar cliente...",
            width=200,
            height=35,
            font=("Arial", 11)
        )
        self.entry_buscar.pack(side="left", padx=5)
        
        btn_buscar = ctk.CTkButton(
            frame_busqueda,
            text="Buscar",
            command=self._buscar_clientes,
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
            text="+ Nuevo Cliente",
            command=self._nuevo_cliente,
            fg_color="#00a3ff",
            hover_color="#0088cc",
            font=("Arial", 11, "bold")
        )
        btn_nuevo.pack(side="left", padx=5)
        
        btn_editar = ctk.CTkButton(
            frame_acciones,
            text="✏️ Editar",
            command=self._editar_cliente,
            fg_color="#FFA500",
            hover_color="#FF8C00",
            font=("Arial", 11)
        )
        btn_editar.pack(side="left", padx=5)
        
        btn_historial = ctk.CTkButton(
            frame_acciones,
            text="📋 Historial",
            command=self._ver_historial,
            fg_color="#9B59B6",
            hover_color="#7D3C98",
            font=("Arial", 11)
        )
        btn_historial.pack(side="left", padx=5)
        
        btn_recargar = ctk.CTkButton(
            frame_acciones,
            text="🔄 Recargar",
            command=self._cargar_clientes,
            fg_color="#888888",
            hover_color="#666666",
            font=("Arial", 11)
        )
        btn_recargar.pack(side="left", padx=5)
        
        # Tabla de clientes
        frame_tabla = ctk.CTkFrame(self.window, fg_color="#0f0f0f")
        frame_tabla.pack(fill="both", expand=True, padx=15, pady=(0, 15))
        
        # Crear treeview
        self.tree = ttk.Treeview(
            frame_tabla,
            columns=('ID', 'Nombre', 'Apellido', 'Cédula', 'Teléfono', 'Email', 'Ciudad'),
            height=20,
            show='headings'
        )
        
        # Configurar columnas
        columnas_config = [
            ('ID', 50),
            ('Nombre', 120),
            ('Apellido', 120),
            ('Cédula', 100),
            ('Teléfono', 100),
            ('Email', 200),
            ('Ciudad', 100)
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
    
    def _cargar_clientes(self):
        """Carga los clientes en la tabla"""
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Cargar clientes
        clientes = ClientesDB.obtener_todos_clientes()
        for cliente in clientes:
            self.tree.insert('', 'end', values=(
                cliente['id'],
                cliente['nombre'],
                cliente['apellido'],
                cliente['cedula'],
                cliente['telefono'],
                cliente['email'],
                cliente['ciudad']
            ))
    
    def _buscar_clientes(self):
        """Busca clientes"""
        termino = self.entry_buscar.get().strip()
        
        if not termino:
            self._cargar_clientes()
            return
        
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        clientes = ClientesDB.buscar_clientes(termino)
        for cliente in clientes:
            self.tree.insert('', 'end', values=(
                cliente['id'],
                cliente['nombre'],
                cliente['apellido'],
                cliente['cedula'],
                cliente['telefono'],
                cliente['email'],
                cliente['ciudad']
            ))
    
    def _nuevo_cliente(self):
        """Abre el formulario para crear un nuevo cliente"""
        ClienteFormWindow(self.window, None, self._cargar_clientes)
    
    def _editar_cliente(self):
        """Edita un cliente seleccionado"""
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Seleccione un cliente para editar")
            return
        
        item = self.tree.item(seleccion[0])
        cliente_id = item['values'][0]
        ClienteFormWindow(self.window, cliente_id, self._cargar_clientes)
    
    def _ver_historial(self):
        """Ver historial de compras de un cliente"""
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Seleccione un cliente para ver historial")
            return
        
        item = self.tree.item(seleccion[0])
        cliente_id = item['values'][0]
        historial = ClientesDB.obtener_historial_compras(cliente_id)
        
        # Crear ventana de historial
        window = ctk.CTkToplevel(self.window)
        window.title("Historial de Compras")
        window.geometry("800x400")
        
        # Tabla
        frame = ctk.CTkFrame(window, fg_color="#0f0f0f")
        frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        tree = ttk.Treeview(
            frame,
            columns=('Venta', 'Fecha', 'Total', 'Método'),
            height=15,
            show='headings'
        )
        
        tree.column('Venta', width=150)
        tree.column('Fecha', width=200)
        tree.column('Total', width=150)
        tree.column('Método', width=100)
        
        tree.heading('Venta', text='# Venta')
        tree.heading('Fecha', text='Fecha')
        tree.heading('Total', text='Total')
        tree.heading('Método', text='Método de Pago')
        
        for venta in historial:
            tree.insert('', 'end', values=(
                venta['numero_venta'][-10:],
                venta['fecha_venta'],
                f"${venta['total']:.2f}",
                venta['metodo_pago']
            ))
        
        tree.pack(fill="both", expand=True)


class ClienteFormWindow(ctk.CTkToplevel):
    """Ventana para crear/editar un cliente"""
    
    def __init__(self, parent, cliente_id=None, callback=None):
        super().__init__(parent)
        
        self.title("Nuevo Cliente" if not cliente_id else "Editar Cliente")
        self.geometry("500x750")
        self.resizable(False, False)
        
        self.cliente_id = cliente_id
        self.callback = callback
        self.cliente = None
        
        if cliente_id:
            self.cliente = ClientesDB.obtener_cliente_por_id(cliente_id)
        
        self._crear_formulario()
        
        # Centrar ventana
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - (500 // 2)
        y = (self.winfo_screenheight() // 2) - (750 // 2)
        self.geometry(f"500x750+{x}+{y}")
    
    def _crear_formulario(self):
        """Crea el formulario de cliente"""
        
        # Frame principal
        frame_principal = ctk.CTkFrame(self, fg_color="#1a1a1a")
        frame_principal.pack(fill="both", expand=True, padx=0, pady=0)
        
        # Título
        titulo = ctk.CTkLabel(
            frame_principal,
            text="Nuevo Cliente" if not self.cliente_id else "Editar Cliente",
            font=("Arial", 16, "bold"),
            text_color="#00a3ff"
        )
        titulo.pack(pady=15)
        
        # Frame con los campos
        frame_campos = ctk.CTkFrame(frame_principal, fg_color="#1a1a1a")
        frame_campos.pack(fill="both", expand=True, padx=20, pady=10)
        
        campos = [
            ("Nombre", 'nombre'),
            ("Apellido", 'apellido'),
            ("Cédula", 'cedula'),
            ("Email", 'email'),
            ("Teléfono", 'telefono'),
            ("Dirección", 'direccion'),
            ("Ciudad", 'ciudad'),
            ("Estado", 'estado'),
            ("Código Postal", 'codigo_postal'),
            ("Notas", 'notas'),
        ]
        
        self.entries = {}
        
        for label_text, campo in campos:
            label = ctk.CTkLabel(
                frame_campos,
                text=label_text,
                font=("Arial", 10, "bold"),
                text_color="#ffffff"
            )
            label.pack(anchor="w", pady=(8, 3))
            
            entry = ctk.CTkEntry(
                frame_campos,
                width=350,
                height=32,
                font=("Arial", 10),
                fg_color="#252525",
                border_color="#00a3ff",
                border_width=1
            )
            entry.pack(pady=(0, 10))
            entry.bind('<Return>', lambda e: self._guardar())
            
            if self.cliente and campo in self.cliente:
                entry.insert(0, str(self.cliente[campo] or ''))
            
            self.entries[campo] = entry
        
        # Frame para botones
        frame_botones = ctk.CTkFrame(frame_principal, fg_color="#1a1a1a")
        frame_botones.pack(fill="x", padx=20, pady=15)
        
        btn_guardar = ctk.CTkButton(
            frame_botones,
            text="✓ GUARDAR CLIENTE",
            command=self._guardar,
            fg_color="#00a3ff",
            hover_color="#0088cc",
            width=200,
            height=40,
            font=("Arial", 11, "bold")
        )
        btn_guardar.pack(side="left", padx=5)
        
        btn_cancelar = ctk.CTkButton(
            frame_botones,
            text="✕ CANCELAR",
            command=self.destroy,
            fg_color="#FF6B6B",
            hover_color="#FF4444",
            width=120,
            height=40,
            font=("Arial", 11, "bold")
        )
        btn_cancelar.pack(side="left", padx=5)
    
    def _guardar(self):
        """Guarda el cliente"""
        
        # Validar campos obligatorios
        nombre = self.entries['nombre'].get().strip()
        apellido = self.entries['apellido'].get().strip()
        cedula = self.entries['cedula'].get().strip()
        email = self.entries['email'].get().strip()
        
        if not all([nombre, apellido, cedula]):
            messagebox.showwarning("Advertencia", "Complete los campos obligatorios")
            return
        
        if not Validadores.validar_cedula(cedula):
            messagebox.showerror("Error", "Cédula inválida")
            return
        
        if email and not Validadores.validar_email(email):
            messagebox.showerror("Error", "Email inválido")
            return
        
        try:
            if self.cliente_id:
                # Actualizar
                if ClientesDB.actualizar_cliente(
                    self.cliente_id,
                    nombre,
                    apellido,
                    email,
                    self.entries['telefono'].get().strip(),
                    self.entries['direccion'].get().strip(),
                    self.entries['ciudad'].get().strip(),
                    self.entries['estado'].get().strip(),
                    self.entries['codigo_postal'].get().strip(),
                    self.entries['notas'].get().strip()
                ):
                    Logger.exito(f"Cliente actualizado: {nombre} {apellido}")
                    messagebox.showinfo("Éxito", "Cliente actualizado correctamente")
                    self.destroy()
                    if self.callback:
                        self.callback()
            else:
                # Crear
                if ClientesDB.cedula_existe(cedula):
                    messagebox.showerror("Error", "La cédula ya existe")
                    return
                
                ClientesDB.crear_cliente(
                    nombre,
                    apellido,
                    cedula,
                    email,
                    self.entries['telefono'].get().strip(),
                    self.entries['direccion'].get().strip(),
                    self.entries['ciudad'].get().strip(),
                    self.entries['estado'].get().strip(),
                    self.entries['codigo_postal'].get().strip(),
                    self.entries['notas'].get().strip()
                )
                Logger.exito(f"Cliente creado: {nombre} {apellido}")
                messagebox.showinfo("Éxito", "Cliente creado correctamente")
                self.destroy()
                if self.callback:
                    self.callback()
        except Exception as e:
            Logger.error(f"Error al guardar cliente: {e}")
            messagebox.showerror("Error", f"Error al guardar: {e}")
