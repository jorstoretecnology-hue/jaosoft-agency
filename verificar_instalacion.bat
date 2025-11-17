@echo off
title JaoSoft Agency - Verificador de Instalación
color 0E

echo =========================================
echo  🔍 Verificador de Instalación
echo  JaoSoft Agency
echo =========================================
echo.

REM Verificar Node.js
echo [1/6] Verificando Node.js...
node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js NO está instalado
    echo    Descarga Node.js desde: https://nodejs.org/
    set ERROR=1
) else (
    for /f "tokens=*" %%i in ('node --version') do set NODE_VERSION=%%i
    echo ✅ Node.js instalado: %NODE_VERSION%
)

echo.

REM Verificar Python
echo [2/6] Verificando Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python NO está instalado
    echo    Descarga Python desde: https://www.python.org/
    set ERROR=1
) else (
    for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
    echo ✅ Python instalado: %PYTHON_VERSION%
)

echo.

REM Verificar entorno virtual
echo [3/6] Verificando entorno virtual...
if exist ".venv\Scripts\activate" (
    echo ✅ Entorno virtual encontrado
) else (
    echo ⚠️  Entorno virtual NO encontrado
    echo    Creando entorno virtual...
    python -m venv .venv
    if errorlevel 1 (
        echo ❌ Error al crear entorno virtual
        set ERROR=1
    ) else (
        echo ✅ Entorno virtual creado
    )
)

echo.

REM Verificar dependencias del backend
echo [4/6] Verificando dependencias del backend...
if exist "jaosoft_warp_lite_pro\requirements.txt" (
    echo ✅ requirements.txt encontrado
    if exist ".venv\Scripts\activate" (
        call .venv\Scripts\activate
        python -c "import fastapi" >nul 2>&1
        if errorlevel 1 (
            echo ⚠️  Dependencias del backend NO instaladas
            echo    Instalando dependencias...
            cd jaosoft_warp_lite_pro
            pip install -r requirements.txt
            if errorlevel 1 (
                echo ❌ Error al instalar dependencias del backend
                set ERROR=1
            ) else (
                echo ✅ Dependencias del backend instaladas
            )
            cd ..
        ) else (
            echo ✅ Dependencias del backend instaladas
        )
    )
) else (
    echo ❌ requirements.txt NO encontrado
    set ERROR=1
)

echo.

REM Verificar dependencias del frontend
echo [5/6] Verificando dependencias del frontend...
if exist "frontend\package.json" (
    echo ✅ package.json encontrado
    if exist "frontend\node_modules" (
        echo ✅ node_modules encontrado
    ) else (
        echo ⚠️  node_modules NO encontrado
        echo    Instalando dependencias...
        cd frontend
        npm install
        if errorlevel 1 (
            echo ❌ Error al instalar dependencias del frontend
            set ERROR=1
        ) else (
            echo ✅ Dependencias del frontend instaladas
        )
        cd ..
    )
) else (
    echo ❌ package.json NO encontrado
    set ERROR=1
)

echo.

REM Verificar puertos
echo [6/6] Verificando puertos...
netstat -ano | findstr ":8000" >nul 2>&1
if errorlevel 1 (
    echo ✅ Puerto 8000 (backend) disponible
) else (
    echo ⚠️  Puerto 8000 (backend) está en uso
    echo    Cierra otros procesos que usen este puerto
)

netstat -ano | findstr ":5174" >nul 2>&1
if errorlevel 1 (
    echo ✅ Puerto 5174 (frontend) disponible
) else (
    echo ⚠️  Puerto 5174 (frontend) está en uso
    echo    Vite usará automáticamente otro puerto
)

echo.
echo =========================================
if defined ERROR (
    echo ❌ Se encontraron problemas
    echo    Revisa los mensajes anteriores
) else (
    echo ✅ Todo está configurado correctamente
    echo    Puedes iniciar el proyecto con: start_all_services.bat
)
echo =========================================
echo.
pause

