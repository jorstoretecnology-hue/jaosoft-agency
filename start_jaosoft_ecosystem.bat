@echo off
title JaoSoft Agency - Ecosistema Autonomo Completo
color 0F

echo =========================================
echo  🚀 JaoSoft Agency - Ecosistema Autonomo
echo =========================================
echo.

echo Iniciando ecosistema completo...
echo.

REM Verificar si Supabase esta funcionando
echo Verificando Supabase local...
python scripts/validate_supabase_environment.py

if %errorlevel% neq 0 (
    echo ❌ Error en validacion de Supabase
    echo 💡 Asegurese de que Docker Desktop este ejecutandose
    pause
    exit /b 1
)

echo.
echo Configurando base de datos de metricas...
python scripts/setup_jaosoft_database.py

if %errorlevel% neq 0 (
    echo ⚠️ Error en configuracion de base de datos, continuando...
) else (
    echo ✅ Base de datos configurada exitosamente
)

echo.
echo Iniciando servicios...
echo.

REM Iniciar backend API
echo Iniciando Backend API (FastAPI)...
start "Backend API" powershell.exe -NoExit -Command "python -m uvicorn jaosoft_warp_lite_pro.api.main_api:app --reload --port 8000"

timeout /t 3 /nobreak > nul

REM Iniciar frontend
echo Iniciando Frontend (Vue.js + Dashboard)...
start "Frontend Dashboard" powershell.exe -NoExit -Command "cd frontend; npm run dev"

timeout /t 5 /nobreak > nul

echo.
echo =========================================
echo  🎉 ECOSISTEMA JAOSOFT AGENCY LISTO!
echo =========================================
echo.

echo 📊 URLs disponibles:
echo.
echo 🌐 Frontend Principal:     http://localhost:5174
echo 🔧 Dashboard Autonomo:     http://localhost:5174/dashboard
echo 🔌 Backend API:           http://localhost:8000
echo 📚 Documentacion API:     http://localhost:8000/docs
echo 🗄️ Supabase Studio:       http://127.0.0.1:54323
echo 🔗 Supabase API:          http://127.0.0.1:54321
echo 🗃️ Base de Datos:         postgresql://postgres:postgres@127.0.0.1:54322/postgres
echo.

echo 💻 Comandos CLI disponibles:
echo.
echo python jaosoft_cli.py new mi-proyecto --stack vue-supabase
echo python jaosoft_cli.py new mi-app --stack react-firebase
echo python scripts/validate_supabase_environment.py
echo.

echo 🎯 Para generar proyectos:
echo   1. Accede al dashboard: http://localhost:5174/dashboard
echo   2. Usa la CLI: python jaosoft_cli.py new [nombre] --stack [stack]
echo   3. O usa el formulario web: http://localhost:5174
echo.

echo 📁 Proyectos generados se crearan en: outputs/
echo 📊 Metricas se registraran automaticamente en Supabase local
echo 🤖 Agentes IA coordinaran la generacion y documentacion
echo.

echo Presiona cualquier tecla para abrir el dashboard...
pause > nul

REM Abrir dashboard en el navegador
start http://localhost:5174/dashboard

echo.
echo Dashboard abierto en el navegador.
echo.
echo Mantén esta ventana abierta para monitorear el sistema.
echo Presiona Ctrl+C para detener todos los servicios.
echo.

REM Mantener la ventana abierta
cmd /k
