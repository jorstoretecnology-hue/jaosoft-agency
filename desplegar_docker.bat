@echo off
title JaoSoft Agency - Desplegar con Docker
color 0B

echo ========================================
echo  🐳 Despliegue con Docker
echo  JaoSoft Agency
echo ========================================
echo.

REM Verificar Docker
docker --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Docker no está instalado
    echo    Descarga Docker Desktop desde: https://www.docker.com/products/docker-desktop
    pause
    exit /b 1
)

echo ✅ Docker encontrado
echo.

REM Verificar que Docker esté corriendo
docker info >nul 2>&1
if errorlevel 1 (
    echo ❌ Docker Desktop no está corriendo
    echo    Por favor, inicia Docker Desktop y vuelve a intentar
    pause
    exit /b 1
)

echo ✅ Docker Desktop está corriendo
echo.

REM Opciones
echo Selecciona una opción:
echo.
echo [1] Construir imágenes
echo [2] Iniciar servicios
echo [3] Construir e iniciar (recomendado)
echo [4] Detener servicios
echo [5] Ver logs
echo [6] Ver estado
echo [7] Limpiar todo
echo [8] Salir
echo.

set /p opcion="Opción (1-8): "

if "%opcion%"=="1" goto construir
if "%opcion%"=="2" goto iniciar
if "%opcion%"=="3" goto construir_iniciar
if "%opcion%"=="4" goto detener
if "%opcion%"=="5" goto logs
if "%opcion%"=="6" goto estado
if "%opcion%"=="7" goto limpiar
if "%opcion%"=="8" goto salir

:construir
echo.
echo 🔨 Construyendo imágenes...
docker-compose build
if errorlevel 1 (
    echo ❌ Error al construir imágenes
    pause
    exit /b 1
)
echo ✅ Imágenes construidas exitosamente
goto fin

:iniciar
echo.
echo 🚀 Iniciando servicios...
docker-compose up -d
if errorlevel 1 (
    echo ❌ Error al iniciar servicios
    pause
    exit /b 1
)
echo ✅ Servicios iniciados
echo.
echo URLs disponibles:
echo   Frontend: http://localhost:5174
echo   Backend:  http://localhost:8000
echo   API Docs: http://localhost:8000/docs
goto fin

:construir_iniciar
echo.
echo 🔨 Construyendo imágenes...
docker-compose build
if errorlevel 1 (
    echo ❌ Error al construir imágenes
    pause
    exit /b 1
)
echo.
echo 🚀 Iniciando servicios...
docker-compose up -d
if errorlevel 1 (
    echo ❌ Error al iniciar servicios
    pause
    exit /b 1
)
echo.
echo ✅ Despliegue completado
echo.
echo URLs disponibles:
echo   Frontend: http://localhost:5174
echo   Backend:  http://localhost:8000
echo   API Docs: http://localhost:8000/docs
goto fin

:detener
echo.
echo ⏹️  Deteniendo servicios...
docker-compose down
echo ✅ Servicios detenidos
goto fin

:logs
echo.
echo 📋 Logs de servicios (Ctrl+C para salir)...
docker-compose logs -f
goto fin

:estado
echo.
echo 📊 Estado de servicios:
docker-compose ps
echo.
echo 📊 Uso de recursos:
docker stats --no-stream
goto fin

:limpiar
echo.
echo ⚠️  Esto eliminará todos los contenedores, imágenes y volúmenes
set /p confirmar="¿Estás seguro? (s/N): "
if /i not "%confirmar%"=="s" goto fin
echo.
echo 🧹 Limpiando...
docker-compose down -v
docker system prune -a -f
echo ✅ Limpieza completada
goto fin

:salir
exit /b 0

:fin
echo.
pause

