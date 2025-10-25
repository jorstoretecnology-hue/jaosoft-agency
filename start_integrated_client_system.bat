@echo off
echo ========================================
echo   JaoSoft Agency - Sistema Integrado
echo   Landing Page -> Desarrollo -> Entrega
echo ========================================
echo.

echo Selecciona una opcion:
echo.
echo 1. Procesar cliente completo (Landing -> Entrega)
echo 2. Capturar lead desde landing page
echo 3. Convertir lead a cliente
echo 4. Ver estadisticas de leads
echo 5. Ver dashboard de cliente
echo 6. Ver analiticas de agencia
echo 7. Ver ayuda
echo.

set /p choice="Ingresa tu opcion (1-7): "

if "%choice%"=="1" goto complete_client
if "%choice%"=="2" goto capture_lead
if "%choice%"=="3" goto convert_lead
if "%choice%"=="4" goto lead_stats
if "%choice%"=="5" goto client_dashboard
if "%choice%"=="6" goto agency_analytics
if "%choice%"=="7" goto help
goto invalid_choice

:complete_client
echo.
echo === Procesar Cliente Completo ===
echo Ingresa los datos del cliente:
echo.
set /p client_name="Nombre del cliente: "
set /p client_email="Email: "
set /p client_phone="Telefono: "
set /p client_company="Empresa: "
set /p project_interest="Tipo de proyecto [landing_page/ecommerce/web_app/crm/saas]: "
set /p budget_range="Presupuesto [low/medium/high]: "
set /p timeline="Timeline [1 month/2 months/3 months/6 months]: "
set /p description="Descripcion del proyecto: "

echo.
echo Procesando cliente completo...
echo (Esto puede tomar unos minutos)
echo.

cd jaosoft_warp_lite_pro
python -c "
import asyncio
from integrated_client_system import process_complete_client

form_data = {
    'name': '%client_name%',
    'email': '%client_email%',
    'phone': '%client_phone%',
    'company': '%client_company%',
    'project_interest': '%project_interest%',
    'budget_range': '%budget_range%',
    'timeline': '%timeline%',
    'description': '%description%',
    'source': 'direct_contact'
}

result = asyncio.run(process_complete_client(form_data))

if result.get('success'):
    print('')
    print('🎉 ¡Cliente procesado exitosamente!')
    print(f'👤 Cliente: {result[\"client_name\"]}')
    print(f'🎯 Proyecto: {result[\"project_type\"]}')
    print(f'📅 Timeline: {result[\"timeline\"]}')
    print(f'🕒 Entregado: {result[\"delivered_at\"]}')
else:
    print('')
    print(f'❌ Error: {result.get(\"error\", \"Error desconocido\")}')
"

pause
goto end

:capture_lead
echo.
echo === Capturar Lead ===
echo.
set /p lead_name="Nombre: "
set /p lead_email="Email: "
set /p lead_phone="Telefono: "
set /p lead_company="Empresa: "
set /p lead_interest="Interes [landing_page/ecommerce/web_app/crm/saas]: "
set /p lead_budget="Presupuesto [low/medium/high]: "
set /p lead_timeline="Timeline [1 month/2 months/3 months]: "
set /p lead_description="Descripcion: "

echo.
echo Capturando lead...

cd jaosoft_warp_lite_pro
python -c "
from landing_page_flow import capture_landing_page_lead

form_data = {
    'name': '%lead_name%',
    'email': '%lead_email%',
    'phone': '%lead_phone%',
    'company': '%lead_company%',
    'project_interest': '%lead_interest%',
    'budget_range': '%lead_budget%',
    'timeline': '%lead_timeline%',
    'description': '%lead_description%',
    'source': 'landing_page'
}

lead_id = capture_landing_page_lead(form_data)
print(f'')
print(f'🎯 Lead capturado: {lead_id}')
print('📧 Secuencia de seguimiento iniciada')
"

pause
goto end

:convert_lead
echo.
echo === Convertir Lead a Cliente ===
echo.
set /p lead_id="ID del lead: "
set /p industry="Industria: "
set /p additional_req="Requerimientos adicionales: "
set /p contact_pref="Preferencia de contacto [email/phone]: "

echo.
echo Convirtiendo lead...

cd jaosoft_warp_lite_pro
python -c "
import asyncio
from landing_page_flow import LandingPageFlow

flow = LandingPageFlow()
additional_info = {
    'industry': '%industry%',
    'additional_requirements': '%additional_req%',
    'contact_preference': '%contact_pref%'
}

client_data = flow.convert_lead_to_client('%lead_id%', additional_info)
if client_data:
    print('')
    print('🎉 Lead convertido a cliente:')
    print(f'👤 Nombre: {client_data[\"name\"]}')
    print(f'📧 Email: {client_data[\"email\"]}')
    print(f'🏢 Empresa: {client_data[\"company\"]}')
    print(f'🎯 Proyecto: {client_data[\"project_type\"]}')
else:
    print('❌ Error: Lead no encontrado')
"

pause
goto end

:lead_stats
echo.
echo === Estadisticas de Leads ===
echo.

cd jaosoft_warp_lite_pro
python -c "
from landing_page_flow import LandingPageFlow

flow = LandingPageFlow()
stats = flow.get_lead_stats()

print('📊 ESTADISTICAS DE LEADS')
print('=' * 30)
print(f'Total de leads: {stats[\"total_leads\"]}')
print(f'Tasa de conversion: {stats[\"conversion_rate\"]}')
print('')
print('📈 Por prioridad:')
print(f'  🔥 Alta prioridad: {stats[\"high_priority_leads\"]}')
print(f'  📧 Media prioridad: {stats[\"medium_priority_leads\"]}')
print(f'  🌱 Baja prioridad: {stats[\"low_priority_leads\"]}')
print('')
print('📋 Por estado:')
for status, count in stats['status_breakdown'].items():
    print(f'  {status}: {count}')
"

pause
goto end

:client_dashboard
echo.
echo === Dashboard de Cliente ===
echo.
set /p client_email="Email del cliente: "

echo.
echo Cargando dashboard...

cd jaosoft_warp_lite_pro
python -c "
from integrated_client_system import IntegratedClientSystem

system = IntegratedClientSystem()
dashboard_data = system.get_client_dashboard_data('%client_email%')

if 'error' not in dashboard_data:
    client = dashboard_data['client_info']
    project = dashboard_data['project_status']
    
    print('')
    print('👤 DASHBOARD DEL CLIENTE')
    print('=' * 40)
    print(f'Cliente: {client[\"name\"]}')
    print(f'Empresa: {client[\"company\"]}')
    print(f'Proyecto: {client[\"project_type\"]}')
    print('')
    print(f'📊 Estado: {project[\"status\"]}')
    print(f'📈 Progreso: {project[\"progress\"]}')
    print(f'✅ Hitos completados: {project[\"completed_milestones\"]}/{project[\"total_milestones\"]}')
    print('')
    print('📞 Contacto principal:')
    contact = dashboard_data['contact_info']
    print(f'  {contact[\"primary_contact\"]}')
    print(f'  📧 {contact[\"email\"]}')
    print(f'  📱 {contact[\"phone\"]}')
else:
    print(f'❌ {dashboard_data[\"error\"]}')
"

pause
goto end

:agency_analytics
echo.
echo === Analiticas de Agencia ===
echo.

cd jaosoft_warp_lite_pro
python -c "
from integrated_client_system import IntegratedClientSystem

system = IntegratedClientSystem()
analytics = system.get_agency_analytics()

print('')
print('📊 ANALITICAS DE AGENCIA')
print('=' * 40)
print('')
print('🎯 LEADS:')
leads = analytics['leads']
print(f'  Total: {leads[\"total_leads\"]}')
print(f'  Conversion: {leads[\"conversion_rate\"]}')
print(f'  Alta prioridad: {leads[\"high_priority_leads\"]}')
print(f'  Media prioridad: {leads[\"medium_priority_leads\"]}')
print(f'  Baja prioridad: {leads[\"low_priority_leads\"]}')
print('')
print('🚀 PROYECTOS:')
projects = analytics['projects']
print(f'  Total: {projects[\"total_projects\"]}')
print(f'  Entregados: {projects[\"delivered_projects\"]}')
print(f'  Activos: {projects[\"active_projects\"]}')
print('')
print('📈 TIPOS DE PROYECTOS:')
for project_type, count in projects['project_types'].items():
    print(f'  {project_type}: {count}')
print('')
print('🏭 INDUSTRIAS:')
for industry, count in projects['industries'].items():
    print(f'  {industry}: {count}')
print('')
print('⭐ RENDIMIENTO:')
performance = analytics['performance']
print(f'  Tiempo promedio entrega: {performance[\"average_delivery_time\"]}')
print(f'  Satisfaccion cliente: {performance[\"client_satisfaction\"]}')
print(f'  Clientes recurrentes: {performance[\"repeat_clients\"]}')
"

pause
goto end

:help
echo.
echo === Ayuda del Sistema Integrado ===
echo.
echo El Sistema Integrado de JaoSoft Agency maneja todo el flujo:
echo.
echo 1. PROCESAR CLIENTE COMPLETO:
echo    - Captura lead desde landing page
echo    - Calificacion y seguimiento automatico
echo    - Conversion a cliente
echo    - Onboarding con equipo humano
echo    - Desarrollo con agentes IA
echo    - Entrega final
echo.
echo 2. CAPTURAR LEAD:
echo    - Captura lead desde formulario
echo    - Calificacion automatica
echo    - Inicia secuencia de seguimiento
echo.
echo 3. CONVERTIR LEAD:
echo    - Convierte lead calificado en cliente
echo    - Inicia proceso de onboarding
echo.
echo 4. ESTADISTICAS DE LEADS:
echo    - Muestra metricas de leads capturados
echo    - Tasa de conversion
echo    - Distribucion por prioridad
echo.
echo 5. DASHBOARD DE CLIENTE:
echo    - Estado actual del proyecto
echo    - Progreso y hitos
echo    - Informacion de contacto
echo.
echo 6. ANALITICAS DE AGENCIA:
echo    - Metricas generales
echo    - Rendimiento por tipo de proyecto
echo    - Satisfaccion de clientes
echo.
echo FLUJO TIPICO:
echo Landing Page -> Lead Capture -> Calificacion -> 
echo Conversion -> Onboarding -> Desarrollo IA -> Entrega
echo.
pause
goto end

:invalid_choice
echo.
echo Opcion invalida. Por favor selecciona 1-7.
pause
goto end

:end
echo.
echo Presiona cualquier tecla para salir...
pause > nul













