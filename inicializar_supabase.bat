@echo off
title JaoSoft Agency - Inicializar Supabase
color 0B

echo ========================================
echo  🚀 Inicializando Supabase Local
echo ========================================
echo.

REM Verificar que Docker esté corriendo
docker info >nul 2>&1
if errorlevel 1 (
    echo ❌ Docker Desktop no está corriendo
    echo.
    echo Por favor:
    echo 1. Abre Docker Desktop
    echo 2. Espera a que se inicie completamente
    echo 3. Ejecuta este script nuevamente
    echo.
    pause
    exit /b 1
)

echo ✅ Docker está corriendo
echo.

REM Verificar si ya está inicializado
if exist "supabase\config.toml" (
    echo ⚠️  Supabase ya está inicializado
    echo    Continuando con el inicio...
    echo.
) else (
    echo Inicializando proyecto Supabase...
    E:\jaosoft-agency\supabase\supabase.exe init
    
    if errorlevel 1 (
        echo ❌ Error al inicializar Supabase
        pause
        exit /b 1
    )
    
    echo ✅ Supabase inicializado
    echo.
)

echo Iniciando Supabase local...
echo Esto puede tardar 2-5 minutos la primera vez...
echo.

E:\jaosoft-agency\supabase\supabase.exe start

if errorlevel 1 (
    echo.
    echo ❌ Error al iniciar Supabase
    echo    Verifica que Docker Desktop esté corriendo
    pause
    exit /b 1
)

echo.
echo ========================================
echo  ✅ Supabase Iniciado Correctamente
echo ========================================
echo.
echo URLs importantes:
E:\jaosoft-agency\supabase\supabase.exe status
echo.
echo Próximos pasos:
echo 1. Ejecuta: .\validar_supabase.bat
echo 2. Configura la base de datos: python scripts\setup_jaosoft_database.py
echo.

pause

