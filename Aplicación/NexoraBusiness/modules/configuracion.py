import customtkinter as ctk
from tkinter import messagebox, ttk
from database.usuarios_db import UsuariosDB
from database.db import db
from utils.backup import Backup
from utils.helpers import Logger, Validadores, Archivos
import os


class ConfiguracionWindow:
    """Ventana para la configuración del sistema"""
    
    def __init__(self, parent, usuario):
        if usuario['rol'] != 'Administrador':
            messagebox.showerror("Acceso Denegado", "Solo administradores pueden acceder")
            return
        
        self.usuario = usuario
        self.parent = parent
        
        # Crear ventana
        self.window = ctk.CTkToplevel(parent)
        self.window.title("Configuración del Sistema")
        self.window.geometry("1000x700")
        self.window.resizable(False, False)
        
        Logger.info(f"Ventana de configuración abierta por: {usuario['nombre']}")
        self._crear_interfaz()
    
    def _crear_interfaz(self):
        """Crea la interfaz de configuración"""
        
        # Frame superior
        frame_superior = ctk.CTkFrame(self.window, fg_color="#1a1a1a")
        frame_superior.pack(fill="x", padx=15, pady=15)
        
        titulo = ctk.CTkLabel(
            frame_superior,
            text="CONFIGURACIÓN DEL SISTEMA",
            font=("Arial", 16, "bold"),
            text_color="#00a3ff"
        )
        titulo.pack(side="left")
        
        # Frame principal
        frame_principal = ctk.CTkFrame(self.window, fg_color="#0f0f0f")
        frame_principal.pack(fill="both", expand=True, padx=15, pady=15)
        
        # Tabs
        self.tabview = ctk.CTkTabview(frame_principal, segmented_button_fg_color="#252525")
        self.tabview.pack(fill="both", expand=True)
        
        # Tab 1: Empresa
        self.tab_empresa = self.tabview.add("Empresa")
        self._crear_tab_empresa()
        
        # Tab 2: Usuarios
        self.tab_usuarios = self.tabview.add("Usuarios")
        self._crear_tab_usuarios()
        
        # Tab 3: Backup
        self.tab_backup = self.tabview.add("Backup")
        self._crear_tab_backup()
    
    def _crear_tab_empresa(self):
        """Crea el tab de configuración de empresa"""
        
        frame = ctk.CTkFrame(self.tab_empresa, fg_color="#1a1a1a")
        frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Obtener configuración actual
        config = {}
        for cfg in db.obtener_todos('SELECT * FROM configuracion'):
            config[cfg['clave']] = cfg['valor']
        
        campos_config = [
            ("Nombre de Empresa", 'nombre_empresa'),
            ("RFC", 'rfc_empresa'),
            ("Dirección", 'direccion_empresa'),
            ("Teléfono", 'telefono_empresa'),
            ("Email", 'email_empresa'),
            ("Porcentaje de Impuesto (%)", 'impuesto_porcentaje'),
            ("Moneda", 'moneda'),
        ]
        
        self.entries_empresa = {}
        
        for label_text, campo in campos_config:
            label = ctk.CTkLabel(
                frame,
                text=label_text,
                font=("Arial", 11, "bold"),
                text_color="#ffffff"
            )
            label.pack(anchor="w", pady=(15, 5))
            
            entry = ctk.CTkEntry(
                frame,
                width=500,
                height=35,
                font=("Arial", 11),
                fg_color="#252525"
            )
            entry.pack(pady=(0, 10))
            
            if campo in config:
                entry.insert(0, config[campo])
            
            self.entries_empresa[campo] = entry
        
        # Botón guardar
        btn_guardar = ctk.CTkButton(
            frame,
            text="Guardar Configuración",
            command=self._guardar_empresa,
            width=500,
            height=40,
            font=("Arial", 12, "bold"),
            fg_color="#00a3ff"
        )
        btn_guardar.pack(pady=20)
    
    def _crear_tab_usuarios(self):
        """Crea el tab de gestión de usuarios"""
        
        frame = ctk.CTkFrame(self.tab_usuarios, fg_color="#1a1a1a")
        frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Botones de acción
        frame_botones = ctk.CTkFrame(frame, fg_color="#1a1a1a")
        frame_botones.pack(fill="x", pady=15)
        
        btn_nuevo = ctk.CTkButton(
            frame_botones,
            text="+ Nuevo Usuario",
            command=self._nuevo_usuario,
            width=150,
            height=40,
            font=("Arial", 11, "bold"),
            fg_color="#00a3ff"
        )
        btn_nuevo.pack(side="left", padx=5)
        
        btn_eliminar = ctk.CTkButton(
            frame_botones,
            text="🗑️ Eliminar",
            command=self._eliminar_usuario,
            width=150,
            height=40,
            font=("Arial", 11),
            fg_color="#FF6B6B"
        )
        btn_eliminar.pack(side="left", padx=5)
        
        btn_recargar = ctk.CTkButton(
            frame_botones,
            text="🔄 Recargar",
            command=self._cargar_usuarios,
            width=150,
            height=40,
            font=("Arial", 11),
            fg_color="#888888"
        )
        btn_recargar.pack(side="left", padx=5)
        
        # Tabla de usuarios
        frame_tabla = ctk.CTkFrame(frame, fg_color="#0f0f0f")
        frame_tabla.pack(fill="both", expand=True, pady=10)
        
        self.tree_usuarios = ttk.Treeview(
            frame_tabla,
            columns=('ID', 'Usuario', 'Nombre', 'Rol', 'Estado'),
            height=15,
            show='headings'
        )
        
        self.tree_usuarios.column('ID', width=40)
        self.tree_usuarios.column('Usuario', width=150)
        self.tree_usuarios.column('Nombre', width=200)
        self.tree_usuarios.column('Rol', width=150)
        self.tree_usuarios.column('Estado', width=100)
        
        self.tree_usuarios.heading('ID', text='ID')
        self.tree_usuarios.heading('Usuario', text='Usuario')
        self.tree_usuarios.heading('Nombre', text='Nombre')
        self.tree_usuarios.heading('Rol', text='Rol')
        self.tree_usuarios.heading('Estado', text='Estado')
        
        style = ttk.Style()
        style.configure('Treeview', background='#252525', foreground='#ffffff')
        
        self.tree_usuarios.pack(fill="both", expand=True)
        
        scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tree_usuarios.yview)
        scrollbar.pack(side="right", fill="y")
        self.tree_usuarios.configure(yscrollcommand=scrollbar.set)
        
        self._cargar_usuarios()
    
    def _crear_tab_backup(self):
        """Crea el tab de backup"""
        
        frame = ctk.CTkFrame(self.tab_backup, fg_color="#1a1a1a")
        frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Información
        info = ctk.CTkLabel(
            frame,
            text="SISTEMA DE COPIAS DE SEGURIDAD\n\nRealice copias de seguridad de su base de datos regularmente.",
            font=("Arial", 12),
            text_color="#888888"
        )
        info.pack(pady=30)
        
        # Botones
        btn_crear = ctk.CTkButton(
            frame,
            text="📥 Crear Backup Ahora",
            command=self._crear_backup,
            width=300,
            height=45,
            font=("Arial", 12, "bold"),
            fg_color="#00a3ff"
        )
        btn_crear.pack(pady=10)
        
        # Tabla de backups
        label_backups = ctk.CTkLabel(
            frame,
            text="Backups Disponibles",
            font=("Arial", 12, "bold"),
            text_color="#00a3ff"
        )
        label_backups.pack(pady=(30, 10))
        
        frame_tabla = ctk.CTkFrame(frame, fg_color="#0f0f0f")
        frame_tabla.pack(fill="both", expand=True, pady=10)
        
        self.tree_backups = ttk.Treeview(
            frame_tabla,
            columns=('Archivo', 'Fecha', 'Tamaño', 'Acción'),
            height=10,
            show='headings'
        )
        
        self.tree_backups.column('Archivo', width=300)
        self.tree_backups.column('Fecha', width=200)
        self.tree_backups.column('Tamaño', width=100)
        self.tree_backups.column('Acción', width=100)
        
        self.tree_backups.heading('Archivo', text='Archivo')
        self.tree_backups.heading('Fecha', text='Fecha')
        self.tree_backups.heading('Tamaño', text='Tamaño (MB)')
        self.tree_backups.heading('Acción', text='Acción')
        
        style = ttk.Style()
        style.configure('Treeview', background='#252525', foreground='#ffffff')
        
        self.tree_backups.pack(fill="both", expand=True)
        self.tree_backups.bind('<Double-1>', self._restaurar_backup)
        
        scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tree_backups.yview)
        scrollbar.pack(side="right", fill="y")
        self.tree_backups.configure(yscrollcommand=scrollbar.set)
        
        self._cargar_backups()
    
    def _guardar_empresa(self):
        """Guarda la configuración de empresa"""
        try:
            for campo, entry in self.entries_empresa.items():
                valor = entry.get().strip()
                
                # Actualizar en BD
                db.ejecutar_consulta(
                    'UPDATE configuracion SET valor = ? WHERE clave = ?',
                    (valor, campo)
                )
            
            Logger.exito("Configuración de empresa actualizada")
            messagebox.showinfo("Éxito", "Configuración guardada correctamente")
        except Exception as e:
            Logger.error(f"Error al guardar configuración: {e}")
            messagebox.showerror("Error", f"Error: {e}")
    
    def _cargar_usuarios(self):
        """Carga la lista de usuarios"""
        # Limpiar tabla
        for item in self.tree_usuarios.get_children():
            self.tree_usuarios.delete(item)
        
        usuarios = UsuariosDB.obtener_todos_usuarios()
        for usuario in usuarios:
            estado = "Activo" if usuario['activo'] else "Inactivo"
            self.tree_usuarios.insert('', 'end', values=(
                usuario['id'],
                usuario['usuario'],
                usuario['nombre'],
                usuario['rol'],
                estado
            ))
    
    def _nuevo_usuario(self):
        """Crea un nuevo usuario"""
        window = ctk.CTkToplevel(self.window)
        window.title("Nuevo Usuario")
        window.geometry("400x500")
        window.resizable(False, False)
        
        frame = ctk.CTkFrame(window, fg_color="#1a1a1a")
        frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        campos = [
            ("Usuario", 'usuario'),
            ("Nombre", 'nombre'),
            ("Contraseña", 'contrasena'),
        ]
        
        entries = {}
        
        for label_text, campo in campos:
            label = ctk.CTkLabel(
                frame,
                text=label_text,
                font=("Arial", 11, "bold"),
                text_color="#ffffff"
            )
            label.pack(anchor="w", pady=(15, 5))
            
            is_password = campo == 'contrasena'
            entry = ctk.CTkEntry(
                frame,
                width=300,
                height=35,
                font=("Arial", 11),
                fg_color="#252525",
                show="●" if is_password else ""
            )
            entry.pack(pady=(0, 10))
            entries[campo] = entry
        
        # Rol
        label_rol = ctk.CTkLabel(frame, text="Rol", font=("Arial", 11, "bold"), text_color="#ffffff")
        label_rol.pack(anchor="w", pady=(15, 5))
        
        combo_rol = ctk.CTkComboBox(
            frame,
            values=["Administrador", "Empleado"],
            width=300,
            height=35,
            font=("Arial", 11),
            fg_color="#252525"
        )
        combo_rol.pack(pady=(0, 20))
        combo_rol.set("Empleado")
        
        def guardar():
            usuario = entries['usuario'].get().strip()
            nombre = entries['nombre'].get().strip()
            contrasena = entries['contrasena'].get().strip()
            rol = combo_rol.get()
            
            if not all([usuario, nombre, contrasena]):
                messagebox.showwarning("Advertencia", "Complete todos los campos")
                return
            
            if not Validadores.validar_usuario(usuario):
                messagebox.showerror("Error", "Usuario debe tener al menos 3 caracteres")
                return
            
            if not Validadores.validar_contrasena(contrasena):
                messagebox.showerror("Error", "Contraseña debe tener al menos 6 caracteres")
                return
            
            if UsuariosDB.usuario_existe(usuario):
                messagebox.showerror("Error", "El usuario ya existe")
                return
            
            if UsuariosDB.crear_usuario(usuario, contrasena, nombre, rol):
                Logger.exito(f"Usuario creado: {usuario}")
                messagebox.showinfo("Éxito", "Usuario creado correctamente")
                window.destroy()
                self._cargar_usuarios()
            else:
                messagebox.showerror("Error", "Error al crear usuario")
        
        btn_guardar = ctk.CTkButton(frame, text="Guardar", command=guardar, width=300, height=40)
        btn_guardar.pack()
    
    def _eliminar_usuario(self):
        """Elimina un usuario"""
        seleccion = self.tree_usuarios.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Seleccione un usuario")
            return
        
        item = self.tree_usuarios.item(seleccion[0])
        usuario_id = item['values'][0]
        usuario_nombre = item['values'][2]
        
        if usuario_id == self.usuario['id']:
            messagebox.showerror("Error", "No puede eliminar su propio usuario")
            return
        
        if messagebox.askyesno("Confirmación", f"¿Eliminar usuario {usuario_nombre}?"):
            if UsuariosDB.desactivar_usuario(usuario_id):
                Logger.exito(f"Usuario eliminado: {usuario_nombre}")
                messagebox.showinfo("Éxito", "Usuario eliminado")
                self._cargar_usuarios()
    
    def _crear_backup(self):
        """Crea un backup"""
        ruta = Backup.crear_backup()
        if ruta:
            messagebox.showinfo("Éxito", f"Backup creado:\n{ruta}")
            self._cargar_backups()
        else:
            messagebox.showerror("Error", "Error al crear backup")
    
    def _cargar_backups(self):
        """Carga la lista de backups"""
        # Limpiar tabla
        for item in self.tree_backups.get_children():
            self.tree_backups.delete(item)
        
        backups = Backup.listar_backups()
        for backup in backups:
            nombre = os.path.basename(backup)
            fecha = Backup.obtener_fecha_backup(backup)
            tamano = Backup.obtener_tamano_backup(backup)
            
            self.tree_backups.insert('', 'end', values=(
                nombre,
                fecha,
                f"{tamano} MB",
                "Restaurar"
            ))
    
    def _restaurar_backup(self, event):
        """Restaura un backup"""
        seleccion = self.tree_backups.selection()
        if not seleccion:
            return
        
        item = self.tree_backups.item(seleccion[0])
        nombre_archivo = item['values'][0]
        ruta_backup = os.path.join(Archivos.obtener_ruta_backup(), nombre_archivo)
        
        if messagebox.askyesno("Confirmación", f"¿Restaurar backup:\n{nombre_archivo}?\n\nEsto sobrescribirá la BD actual"):
            if Backup.restaurar_backup(ruta_backup):
                messagebox.showinfo("Éxito", "Backup restaurado correctamente")
            else:
                messagebox.showerror("Error", "Error al restaurar backup")
