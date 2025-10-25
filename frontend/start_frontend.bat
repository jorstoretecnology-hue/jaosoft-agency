@echo off
title JaoSoft Agency - Frontend Vue.js
color 0A

echo ========================================
echo 🚀 JaoSoft Agency - Frontend Vue.js
echo ========================================
echo.
echo 📁 Directorio: %~dp0
echo 🎨 Stack: Vue.js 3 + Tailwind CSS 4.1 + Vite
echo 🌐 Puerto: 5174 (automático)
echo.

REM Cambiar al directorio del script
cd /d %~dp0

REM Verificar si existe package.json
if not exist package.json (
    echo ❌ Error: package.json no encontrado
    echo    Asegúrate de estar en el directorio correcto del frontend
    pause
    exit /b 1
)

REM Verificar si existe node_modules
if not exist node_modules (
    echo ⚠️  node_modules no encontrado. Instalando dependencias...
    echo.
    npm install
    if errorlevel 1 (
        echo ❌ Error al instalar dependencias
        pause
        exit /b 1
    )
)

echo ✅ Dependencias verificadas
echo 🚀 Iniciando servidor de desarrollo...
echo.
echo 🌐 Accede a: http://localhost:5174
echo ⏹️  Presiona Ctrl+C para detener
echo.

npm run dev

if errorlevel 1 (
    echo.
    echo ❌ Error al iniciar el servidor
    echo    Verifica que el puerto 5174 no esté en uso
    echo    o que no haya errores en el código
)

echo.
echo 👋 Servidor detenido
pause
