#!/bin/sh

# Iniciar backend en background
cd /app/backend
python3 -m uvicorn jaosoft_warp_lite_pro.api.main_api:app --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!

# Esperar a que el backend esté listo
sleep 5

# Iniciar Nginx en foreground
exec nginx -g "daemon off;"

