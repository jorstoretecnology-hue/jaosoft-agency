@echo off
title JaoSoft Agency - Backend
color 0B

echo ========================================
echo  🚀 Iniciando Backend (FastAPI)
echo ========================================
echo.

REM Activar entorno virtual
if exist ".venv\Scripts\activate" (
    call .venv\Scripts\activate
    echo ✅ Entorno virtual activado
) else (
    echo ❌ Error: Entorno virtual no encontrado
    echo    Ejecuta primero: python -m venv .venv
    pause
    exit /b 1
)

echo.
echo 🌐 Iniciando servidor en http://localhost:8000
echo 📚 Documentación: http://localhost:8000/docs
echo ⏹️  Presiona Ctrl+C para detener
echo.

python -m uvicorn jaosoft_warp_lite_pro.api.main_api:app --reload --port 8000

pause

