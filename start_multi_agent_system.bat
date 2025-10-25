@echo off
echo ========================================
echo    JaoSoft Agency - Multi-Agent System
echo ========================================
echo.

echo Selecciona una opcion:
echo.
echo 1. Configurar nuevo proyecto de cliente
echo 2. Ejecutar pipeline completo
echo 3. Ejecutar agente individual
echo 4. Listar agentes disponibles
echo 5. Ver ayuda
echo.

set /p choice="Ingresa tu opcion (1-5): "

if "%choice%"=="1" goto setup_project
if "%choice%"=="2" goto full_pipeline
if "%choice%"=="3" goto single_agent
if "%choice%"=="4" goto list_agents
if "%choice%"=="5" goto help
goto invalid_choice

:setup_project
echo.
echo === Configuracion de Nuevo Proyecto ===
cd jaosoft_warp_lite_pro
python client_project_setup.py
pause
goto end

:full_pipeline
echo.
echo === Pipeline Completo ===
echo Ingresa los datos del proyecto:
echo.
set /p project_name="Nombre del proyecto: "
set /p client_name="Nombre del cliente: "
set /p project_type="Tipo de proyecto [Web Application]: "
if "%project_type%"=="" set project_type=Web Application

set /p industry="Industria [Technology]: "
if "%industry%"=="" set industry=Technology

set /p features="Funcionalidades (separadas por comas): "
set /p timeline="Timeline [3 months]: "
if "%timeline%"=="" set timeline=3 months

set /p budget="Presupuesto [Medium]: "
if "%budget%"=="" set budget=Medium

set /p team_size="Tamaño del equipo [5]: "
if "%team_size%"=="" set team_size=5

echo.
echo Ejecutando pipeline completo...
cd jaosoft_warp_lite_pro
python cli_multi_agent.py full-pipeline --project-name "%project_name%" --client-name "%client_name%" --type "%project_type%" --industry "%industry%" --features "%features%" --timeline "%timeline%" --budget "%budget%" --team-size %team_size%
pause
goto end

:single_agent
echo.
echo === Agente Individual ===
echo Agentes disponibles:
echo   - product_manager
echo   - ux_ui_designer
echo   - architect
echo   - frontend_developer
echo   - backend_developer
echo   - qa_tester
echo   - devops
echo.
set /p agent="Selecciona el agente: "
set /p project_name="Nombre del proyecto: "
set /p client_name="Nombre del cliente: "
set /p project_type="Tipo de proyecto [Web Application]: "
if "%project_type%"=="" set project_type=Web Application

set /p industry="Industria [Technology]: "
if "%industry%"=="" set industry=Technology

echo.
echo Ejecutando agente %agent%...
cd jaosoft_warp_lite_pro
python cli_multi_agent.py single-agent --agent "%agent%" --project-name "%project_name%" --client-name "%client_name%" --type "%project_type%" --industry "%industry%"
pause
goto end

:list_agents
echo.
echo === Agentes Disponibles ===
cd jaosoft_warp_lite_pro
python cli_multi_agent.py list-agents
pause
goto end

:help
echo.
echo === Ayuda del Sistema ===
echo.
echo El Sistema de Multiples Agentes de JaoSoft Agency te permite:
echo.
echo 1. CONFIGURAR PROYECTO: Crea la estructura base para un nuevo proyecto
echo 2. PIPELINE COMPLETO: Ejecuta todos los agentes en secuencia
echo 3. AGENTE INDIVIDUAL: Ejecuta un agente especifico
echo 4. LISTAR AGENTES: Muestra todos los agentes disponibles
echo.
echo Cada agente se especializa en una fase del desarrollo:
echo   - Product Manager: Analisis de requisitos
echo   - UX/UI Designer: Diseno de interfaz
echo   - Architect: Arquitectura tecnica
echo   - Frontend Developer: Desarrollo frontend
echo   - Backend Developer: Desarrollo backend
echo   - QA Tester: Testing y calidad
echo   - DevOps: Despliegue y CI/CD
echo.
pause
goto end

:invalid_choice
echo.
echo Opcion invalida. Por favor selecciona 1-5.
pause
goto end

:end
echo.
echo Presiona cualquier tecla para salir...
pause > nul













