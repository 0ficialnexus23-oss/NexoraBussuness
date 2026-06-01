# GUÍA DE INSTALACIÓN - NEXORA BUSINESS

## 📋 Requisitos Previos

- Windows 7 o superior (Windows 10/11 recomendado)
- Python 3.8 o superior
- Conexión a Internet (solo para instalar dependencias)
- 500 MB de espacio en disco

## ⚡ Instalación Rápida (Recomendado)

### Opción 1: Ejecutar el script setup.bat (Windows)

1. Abra el Explorador de archivos
2. Navegue a la carpeta `NexoraBusiness`
3. Haga doble clic en `setup.bat`
4. El script instalará automáticamente todo lo necesario
5. Cuando termine, presione cualquier tecla

### Opción 2: Instalación Manual

#### Paso 1: Instalar Python

1. Descargue Python desde: https://www.python.org/downloads/
2. Ejecute el instalador
3. **IMPORTANTE**: Marque la opción "Add Python to PATH"
4. Complete la instalación

Verifique la instalación abriendo PowerShell/CMD y ejecute:
```bash
python --version
```

#### Paso 2: Instalar Dependencias

1. Abra PowerShell o CMD como Administrador
2. Navegue a la carpeta del proyecto:
   ```bash
   cd "ruta\a\NexoraBusiness"
   ```

3. Cree un entorno virtual (opcional pero recomendado):
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

4. Instale las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Ejecutar la Aplicación

### Primera vez:

1. Abra PowerShell/CMD en la carpeta del proyecto
2. Si creó entorno virtual, active:
   ```bash
   venv\Scripts\activate
   ```
3. Ejecute:
   ```bash
   python main.py
   ```

### Veces posteriores:

- Opción 1: Haga doble clic en `main.py` (si Python está configurado)
- Opción 2: Abra PowerShell y execute `python main.py`

## 🔐 Primer Acceso

**Credenciales:**
- Usuario: `admin`
- Contraseña: `admin123`

> ⚠️ **IMPORTANTE**: Cambiar la contraseña inmediatamente
> 
> Pasos:
> 1. Acceda a Configuración → Usuarios
> 2. Seleccione el usuario admin
> 3. Cambiar contraseña

## ✅ Verificación de Instalación

Para verificar que todo está correcto:

1. Ejecute `python main.py`
2. Debería ver la ventana de login
3. Inicie sesión con admin/admin123
4. Verifique que aparezca el dashboard

## 🆘 Solución de Problemas

### Error: "python: command not found" o "No such file or directory"

**Solución:**
- Python no está en PATH
- Reinstale Python marcando "Add Python to PATH"
- O ejecute desde CMD exactamente:
  ```bash
  C:\Python\python.exe main.py
  ```
  (Reemplace C:\Python\ con su ruta de instalación)

### Error: "No module named 'customtkinter'"

**Solución:**
```bash
pip install customtkinter
```

### Error: "sqlite3.OperationalError"

**Solución:**
- Elimine el archivo `nexora_business.db`
- Reinicie la aplicación (recreará la BD)
- Esto perderá todos los datos anteriores

### Interfaz gráfica se ve extraña

**Solución:**
- Actualice CustomTkinter:
  ```bash
  pip install --upgrade customtkinter
  ```

### La aplicación va lenta

**Solución:**
- Verifique: Configuración → Backups
- Elimine backups antiguos (más de 30 días)

## 📦 Archivo requirements.txt

El archivo contiene:
- customtkinter: Interfaz gráfica moderna
- openpyxl: Exportación a Excel
- reportlab: Generación de PDFs
- matplotlib: Gráficos
- Pillow: Procesamiento de imágenes

Para actualizar dependencias:
```bash
pip install -r requirements.txt --upgrade
```

## 💾 Datos y Backups

- **Base de datos**: `nexora_business.db` (en el directorio raíz)
- **Backups**: Carpeta `backups/`
- **Reportes**: Carpeta `reports/`
- **Logs**: `system.log`

Para hacer backup manual:
1. Copie el archivo `nexora_business.db`
2. Guárdelo en un lugar seguro

## 🗑️ Desinstalación

Para desinstalar:
1. Elimine la carpeta `NexoraBusiness` completa
2. Ejecute en CMD:
   ```bash
   pip uninstall customtkinter openpyxl reportlab matplotlib pillow
   ```

## 📞 Soporte

Si encuentra problemas:
1. Revise esta guía nuevamente
2. Verifique que Python 3.8+ esté instalado
3. Elimine la carpeta `venv` y reinstale
4. Contacte al administrador

## ✨ Próximos Pasos

Después de instalar:
1. Cambie la contraseña del admin
2. Configure los datos de su empresa
3. Cree usuarios para empleados
4. Comience a registrar productos
5. Inicie el sistema de ventas

---

**¡Gracias por usar Nexora Business!**
