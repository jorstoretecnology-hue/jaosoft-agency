@echo off
title JaoSoft Agency - Frontend
color 0A

echo ========================================
echo  🚀 Iniciando Frontend (Vue.js)
echo ========================================
echo.

REM Verificar dependencias
if not exist "frontend\node_modules" (
    echo ⚠️  Dependencias no instaladas. Instalando...
    cd frontend
    npm install
    if errorlevel 1 (
        echo ❌ Error al instalar dependencias
        pause
        exit /b 1
    )
    cd ..
)

echo.
echo 🌐 Iniciando servidor en http://localhost:5174
echo ⏹️  Presiona Ctrl+C para detener
echo.

cd frontend
npm run dev

pause

