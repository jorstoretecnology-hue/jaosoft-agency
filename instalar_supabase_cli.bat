@echo off
title Instalar Supabase CLI - JaoSoft Agency
color 0B

echo ========================================
echo  📦 Instalación de Supabase CLI
echo ========================================
echo.
echo ⚠️  IMPORTANTE: npm install -g NO funciona
echo    Usa uno de estos métodos:
echo.

echo [1] Scoop (Recomendado)
echo [2] Chocolatey
echo [3] Descarga Manual
echo [4] Cancelar
echo.

set /p opcion="Selecciona una opción (1-4): "

if "%opcion%"=="1" goto scoop
if "%opcion%"=="2" goto chocolatey
if "%opcion%"=="3" goto manual
if "%opcion%"=="4" goto cancelar

:scoop
echo.
echo Instalando con Scoop...
echo.

REM Verificar si Scoop está instalado
where scoop >nul 2>&1
if errorlevel 1 (
    echo Scoop no está instalado. Instalando Scoop...
    echo.
    powershell -Command "Set-ExecutionPolicy RemoteSigned -Scope CurrentUser -Force"
    powershell -Command "irm get.scoop.sh | iex"
    
    if errorlevel 1 (
        echo ❌ Error instalando Scoop
        pause
        exit /b 1
    )
    
    echo ✅ Scoop instalado
    echo.
    echo Por favor, cierra y vuelve a abrir esta ventana, luego ejecuta:
    echo   scoop bucket add supabase https://github.com/supabase/scoop-bucket.git
    echo   scoop install supabase
    pause
    exit /b 0
) else (
    echo ✅ Scoop ya está instalado
    echo.
    echo Agregando bucket de Supabase...
    scoop bucket add supabase https://github.com/supabase/scoop-bucket.git
    if errorlevel 1 (
        echo ⚠️  El bucket puede que ya exista, continuando...
    )
    
    echo.
    echo Instalando Supabase CLI...
    scoop install supabase
    
    if errorlevel 1 (
        echo ❌ Error instalando Supabase CLI
        pause
        exit /b 1
    )
    
    echo.
    echo ✅ Supabase CLI instalado exitosamente
    echo.
    supabase --version
    goto fin
)

:chocolatey
echo.
echo Instalando con Chocolatey...
echo.

REM Verificar si Chocolatey está instalado
where choco >nul 2>&1
if errorlevel 1 (
    echo ❌ Chocolatey no está instalado
    echo.
    echo Instala Chocolatey desde: https://chocolatey.org/install
    echo Luego ejecuta: choco install supabase
    pause
    exit /b 1
)

choco install supabase -y

if errorlevel 1 (
    echo ❌ Error instalando Supabase CLI
    pause
    exit /b 1
)

echo.
echo ✅ Supabase CLI instalado exitosamente
supabase --version
goto fin

:manual
echo.
echo ========================================
echo  Descarga Manual de Supabase CLI
echo ========================================
echo.
echo 1. Abre tu navegador
echo 2. Ve a: https://github.com/supabase/cli/releases/latest
echo 3. Descarga: supabase_windows_amd64.zip
echo 4. Extrae supabase.exe
echo 5. Colócalo en una de estas ubicaciones:
echo    - E:\jaosoft-agency\supabase.exe
echo    - C:\Windows\System32\supabase.exe
echo    - O cualquier carpeta en tu PATH
echo.
echo Luego ejecuta: supabase --version
echo.
pause
goto fin

:cancelar
echo.
echo Instalación cancelada
goto fin

:fin
echo.
echo ========================================
echo  Próximos Pasos
echo ========================================
echo.
echo 1. Verifica la instalación:
echo    supabase --version
echo.
echo 2. Inicializa Supabase:
echo    supabase init
echo.
echo 3. Inicia Supabase:
echo    supabase start
echo.
echo 4. Valida la conexión:
echo    .\validar_supabase.bat
echo.
pause

