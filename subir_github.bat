@echo off
title Subir a GitHub - JaoSoft Agency
color 0A

echo ========================================
echo  📤 Subir Código a GitHub
echo ========================================
echo.

REM Verificar que estamos en un repositorio Git
git status >nul 2>&1
if errorlevel 1 (
    echo ❌ No estás en un repositorio Git
    echo    Ejecuta primero: git init
    pause
    exit /b 1
)

echo ✅ Repositorio Git detectado
echo.

REM Mostrar remote actual
echo 📍 Repositorio remoto configurado:
git remote -v
echo.

REM Agregar todos los archivos
echo 📦 Agregando archivos...
git add .

if errorlevel 1 (
    echo ❌ Error al agregar archivos
    pause
    exit /b 1
)

echo ✅ Archivos agregados
echo.

REM Mostrar resumen
echo 📋 Resumen de cambios:
git status --short
echo.

REM Preguntar por mensaje de commit
set /p mensaje="Mensaje de commit (Enter para usar mensaje por defecto): "

if "%mensaje%"=="" set mensaje="Actualización: Configuración Docker y mejoras"

echo.
echo 💾 Haciendo commit...
git commit -m "%mensaje%"

if errorlevel 1 (
    echo ❌ Error al hacer commit
    pause
    exit /b 1
)

echo ✅ Commit realizado
echo.

REM Preguntar si hacer push
set /p hacer_push="¿Subir cambios a GitHub? (S/n): "

if /i "%hacer_push%"=="n" (
    echo.
    echo ⏭️  Push cancelado. Puedes hacerlo manualmente con:
    echo    git push origin main
    goto fin
)

echo.
echo 🚀 Subiendo a GitHub...
git push origin main

if errorlevel 1 (
    echo.
    echo ⚠️  Error al subir. Posibles causas:
    echo    - No tienes permisos en el repositorio
    echo    - Necesitas autenticarte
    echo    - El repositorio remoto no existe
    echo.
    echo 💡 Intenta manualmente:
    echo    git push origin main
    pause
    exit /b 1
)

echo.
echo ========================================
echo  ✅ CÓDIGO SUBIDO EXITOSAMENTE
echo ========================================
echo.
echo 📍 Repositorio: 
git remote get-url origin
echo.
echo 🌐 Puedes verlo en GitHub ahora
echo.

:fin
pause

