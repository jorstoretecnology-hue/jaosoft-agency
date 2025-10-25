@echo off
title JaoSoft Agency - JaoBar (Proyecto de Ejemplo)
color 0C

echo ========================================
echo 🚀 JaoSoft Agency - JaoBar
echo ========================================
echo.
echo 📁 Directorio: outputs\JaoBar\backend
echo ⚙️  Stack: FastAPI + Supabase + Python
echo 🌐 Puerto: 8001
echo 🔧 API: http://localhost:8001/docs
echo.

REM Cambiar al directorio del backend de JaoBar
cd outputs\JaoBar\backend

REM Verificar si existe el directorio
if not exist main.py (
    echo ❌ Error: main.py no encontrado en outputs\JaoBar\backend
    echo    El proyecto JaoBar no está generado correctamente
    pause
    exit /b 1
)

REM Verificar si existe el entorno virtual
if not exist venv\Scripts\activate (
    echo ❌ Error: Entorno virtual no encontrado
    echo    Ejecuta primero el generador de proyectos para crear JaoBar
    pause
    exit /b 1
)

echo ✅ Activando entorno virtual...
call venv\Scripts\activate

REM Verificar si uvicorn está instalado
python -c "import uvicorn" 2>nul
if errorlevel 1 (
    echo 📦 Instalando uvicorn...
    pip install uvicorn
)

echo ✅ Entorno configurado
echo 🚀 Iniciando servidor FastAPI...
echo.
echo 🌐 API disponible en: http://localhost:8001
echo 📚 Documentación: http://localhost:8001/docs
echo ⏹️  Presiona Ctrl+C para detener
echo.

uvicorn main:app --reload --port 8001

if errorlevel 1 (
    echo.
    echo ❌ Error al iniciar el servidor
    echo    Verifica que el puerto 8001 no esté en uso
    echo    o que no haya errores en el código Python
)

echo.
echo 👋 Servidor detenido
pause
