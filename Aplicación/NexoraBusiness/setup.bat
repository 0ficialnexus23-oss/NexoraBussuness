@echo off
REM Script de instalación para Nexora Business
REM Requiere Python 3.8 o superior

echo.
echo ========================================
echo NEXORA BUSINESS - Setup
echo ========================================
echo.

REM Verificar si Python está instalado
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python no está instalado o no está en PATH
    echo Descargue Python desde: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✓ Python detectado
echo.

REM Crear entorno virtual
echo Creando entorno virtual...
python -m venv venv
if %errorlevel% neq 0 (
    echo ERROR: No se pudo crear el entorno virtual
    pause
    exit /b 1
)

echo ✓ Entorno virtual creado
echo.

REM Activar entorno virtual
echo Activando entorno virtual...
call venv\Scripts\activate.bat
if %errorlevel% neq 0 (
    echo ERROR: No se pudo activar el entorno virtual
    pause
    exit /b 1
)

echo ✓ Entorno virtual activado
echo.

REM Actualizar pip
echo Actualizando pip...
python -m pip install --upgrade pip

echo ✓ pip actualizado
echo.

REM Instalar dependencias
echo Instalando dependencias...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: No se pudieron instalar las dependencias
    pause
    exit /b 1
)

echo ✓ Dependencias instaladas
echo.

echo ========================================
echo Instalación completada exitosamente!
echo ========================================
echo.
echo Para ejecutar la aplicación, use:
echo    python main.py
echo.
pause
