# Dockerfile para JaoSoft Agency - Backend
FROM python:3.11-slim

WORKDIR /app

# Instalar dependencias del sistema
RUN apt-get update && apt-get install -y \
    gcc \
    postgresql-client \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copiar requirements
COPY jaosoft_warp_lite_pro/requirements.txt /app/requirements.txt

# Instalar dependencias Python
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código del backend
COPY jaosoft_warp_lite_pro/ /app/jaosoft_warp_lite_pro/
COPY scripts/ /app/scripts/
COPY outputs/ /app/outputs/

# Exponer puerto del backend
EXPOSE 8000

# Comando por defecto
CMD ["python", "-m", "uvicorn", "jaosoft_warp_lite_pro.api.main_api:app", "--host", "0.0.0.0", "--port", "8000"]

