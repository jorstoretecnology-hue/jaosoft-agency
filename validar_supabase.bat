@echo off
title JaoSoft Agency - Validar Conexión Supabase
color 0E

echo ========================================
echo  🔍 Validación de Conexión Supabase
echo ========================================
echo.

REM Activar entorno virtual
if exist ".venv\Scripts\activate" (
    call .venv\Scripts\activate
    echo ✅ Entorno virtual activado
) else (
    echo ❌ Error: Entorno virtual no encontrado
    pause
    exit /b 1
)

echo.
echo Ejecutando validación completa...
echo.

REM Actualizar la ruta de Supabase CLI en el script de validación si es necesario
python scripts\validate_supabase_environment.py

echo.
echo ========================================
echo  📋 Resumen de Validación
echo ========================================
echo.
echo Si todo está OK, verás:
echo   ✅ Supabase CLI instalado
echo   ✅ Docker engine activo
echo   ✅ Contenedores Supabase corriendo
echo   ✅ API URL conectada
echo   ✅ Database URL conectada
echo.
echo URLs importantes:
echo   🌐 Supabase Studio: http://127.0.0.1:54323
echo   🔗 Supabase API:    http://127.0.0.1:54321
echo   🗃️  Base de Datos:   postgresql://postgres:postgres@127.0.0.1:54322/postgres
echo.

pause

