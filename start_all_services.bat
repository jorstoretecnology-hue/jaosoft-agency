@echo off
title JaoSoft Agency - Iniciar Servicios Principales
color 0F

echo =========================================
echo  JaoSoft Agency - Iniciando Servicios
echo =========================================
echo.

echo Iniciando stack principal (Frontend + Backend)...
echo.

REM Activar entorno virtual principal
if exist ".venv\Scripts\activate" (
    echo Activando entorno virtual principal...
    call ".venv\Scripts\activate"
) else (
    echo Error: Entorno virtual principal ^(.venv^) no encontrado.
    echo    Por favor, asegúrate de que el entorno virtual esté configurado correctamente en la raíz del proyecto.
    pause
    exit /b 1
)

echo Frontend Vue.js...
start "Frontend Vue.js" powershell.exe -NoExit -Command "cd frontend; .\\start_frontend.bat"

echo Backend Principal (Warp IA)...
REM Se modificó la forma de iniciar el backend para resolver ModuleNotFoundError.
REM Ahora se ejecuta uvicorn directamente desde el directorio raíz,
REM asegurando que el entorno virtual esté activado y la ruta al módulo sea explícita.
start "Backend Principal" powershell.exe -NoExit -Command "python -m uvicorn jaosoft_warp_lite_pro.api.main_api:app --reload --port 8000"

echo.
echo Stack principal iniciado
echo Frontend: http://localhost:5174
echo Backend: http://localhost:8000
