@echo off
REM Script de actualización para Nexora Business
REM Actualiza las dependencias a las versiones más recientes

echo.
echo ========================================
echo NEXORA BUSINESS - Actualización
echo ========================================
echo.

REM Verificar si Python está instalado
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python no está instalado
    pause
    exit /b 1
)

echo ✓ Python detectado
echo.

REM Activar entorno virtual si existe
if exist venv\Scripts\activate.bat (
    echo Activando entorno virtual...
    call venv\Scripts\activate.bat
)

echo.
echo Actualizando pip...
python -m pip install --upgrade pip

echo.
echo Actualizando dependencias...
pip install --upgrade -r requirements.txt

echo.
echo ========================================
echo Actualización completada
echo ========================================
echo.
pause
