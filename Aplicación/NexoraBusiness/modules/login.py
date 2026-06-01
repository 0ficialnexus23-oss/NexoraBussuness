import customtkinter as ctk
from database.usuarios_db import UsuariosDB
from utils.helpers import Logger
import sys


class LoginWindow(ctk.CTk):
    """Ventana de login de la aplicación"""
    
    def __init__(self):
        super().__init__()
        
        self.title("Nexora Business - Login")
        self.geometry("400x500")
        self.resizable(False, False)
        
        # Tema oscuro
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Variables
        self.usuario_logueado = None
        
        # Crear interfaz
        self._crear_interfaz()
        
        # Centrar ventana
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - (400 // 2)
        y = (self.winfo_screenheight() // 2) - (500 // 2)
        self.geometry(f"400x500+{x}+{y}")
    
    def _crear_interfaz(self):
        """Crea la interfaz de login"""
        
        # Frame principal
        frame_principal = ctk.CTkFrame(self, fg_color="#1a1a1a")
        frame_principal.pack(fill="both", expand=True, padx=0, pady=0)
        
        # Logo/Título
        titulo = ctk.CTkLabel(
            frame_principal,
            text="NEXORA BUSINESS",
            font=("Arial", 28, "bold"),
            text_color="#00a3ff"
        )
        titulo.pack(pady=40)
        
        # Subtítulo
        subtitulo = ctk.CTkLabel(
            frame_principal,
            text="Sistema de Gestión Empresarial",
            font=("Arial", 11),
            text_color="#888888"
        )
        subtitulo.pack(pady=(0, 30))
        
        # Frame de login
        frame_login = ctk.CTkFrame(frame_principal, fg_color="#252525", corner_radius=10)
        frame_login.pack(padx=30, pady=20, fill="both", expand=True)
        
        # Label usuario
        label_usuario = ctk.CTkLabel(
            frame_login,
            text="Usuario",
            font=("Arial", 12, "bold"),
            text_color="#ffffff"
        )
        label_usuario.pack(anchor="w", padx=20, pady=(20, 5))
        
        # Entry usuario
        self.entry_usuario = ctk.CTkEntry(
            frame_login,
            placeholder_text="Ingrese su usuario",
            width=250,
            height=40,
            font=("Arial", 12),
            fg_color="#2d2d2d",
            text_color="#ffffff",
            border_color="#00a3ff",
            border_width=1
        )
        self.entry_usuario.pack(padx=20, pady=(0, 15))
        self.entry_usuario.bind('<Return>', lambda e: self._login())
        
        # Label contraseña
        label_contrasena = ctk.CTkLabel(
            frame_login,
            text="Contraseña",
            font=("Arial", 12, "bold"),
            text_color="#ffffff"
        )
        label_contrasena.pack(anchor="w", padx=20, pady=(20, 5))
        
        # Entry contraseña
        self.entry_contrasena = ctk.CTkEntry(
            frame_login,
            placeholder_text="Ingrese su contraseña",
            width=250,
            height=40,
            font=("Arial", 12),
            fg_color="#2d2d2d",
            text_color="#ffffff",
            border_color="#00a3ff",
            border_width=1,
            show="●"
        )
        self.entry_contrasena.pack(padx=20, pady=(0, 20))
        self.entry_contrasena.bind('<Return>', lambda e: self._login())
        
        # Botón login
        self.btn_login = ctk.CTkButton(
            frame_login,
            text="INICIAR SESIÓN",
            command=self._login,
            width=250,
            height=45,
            font=("Arial", 13, "bold"),
            fg_color="#00a3ff",
            hover_color="#0088cc",
            text_color="#ffffff",
            corner_radius=5
        )
        self.btn_login.pack(padx=20, pady=(10, 20))
        
        # Label error
        self.label_error = ctk.CTkLabel(
            frame_principal,
            text="",
            font=("Arial", 10),
            text_color="#ff4444"
        )
        self.label_error.pack(pady=(10, 0))
        
        # Información adicional
        info = ctk.CTkLabel(
            frame_principal,
            text="Usuario por defecto: admin | Contraseña: admin123",
            font=("Arial", 9),
            text_color="#666666"
        )
        info.pack(pady=(20, 10))
    
    def _login(self):
        """Realiza el login"""
        usuario = self.entry_usuario.get().strip()
        contrasena = self.entry_contrasena.get().strip()
        
        # Validaciones
        if not usuario or not contrasena:
            self.label_error.configure(text="Por favor ingrese usuario y contraseña")
            Logger.advertencia(f"Intento de login sin credenciales")
            return
        
        # Autenticar
        usuario_data = UsuariosDB.autenticar(usuario, contrasena)
        
        if usuario_data:
            Logger.exito(f"Usuario {usuario} inició sesión")
            self.usuario_logueado = usuario_data
            self.destroy()
        else:
            self.label_error.configure(text="Usuario o contraseña incorrectos")
            self.entry_contrasena.delete(0, "end")
            self.entry_usuario.select_range(0, "end")
            Logger.advertencia(f"Intento de login fallido para usuario: {usuario}")


def mostrar_login():
    """Muestra la ventana de login y retorna el usuario logueado"""
    login_window = LoginWindow()
    login_window.mainloop()
    return login_window.usuario_logueado
