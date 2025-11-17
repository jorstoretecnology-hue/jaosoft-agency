# 🚀 Guía de Inicio Rápido - JaoSoft Agency

## 📋 Requisitos Previos

Antes de iniciar, asegúrate de tener instalado:

- ✅ **Node.js** (v18 o superior) - [Descargar](https://nodejs.org/)
- ✅ **Python** (v3.9 o superior) - [Descargar](https://www.python.org/)
- ✅ **Git** (opcional, para clonar repositorios)

## 🔧 Configuración Inicial

### Paso 1: Verificar Instalaciones

Abre PowerShell o CMD y verifica:

```bash
node --version
python --version
```

### Paso 2: Configurar Backend (Python)

1. **Crear entorno virtual** (si no existe):

```bash
cd E:\jaosoft-agency
python -m venv .venv
```

2. **Activar entorno virtual**:

```bash
.venv\Scripts\activate
```

3. **Instalar dependencias del backend**:

```bash
cd jaosoft_warp_lite_pro
pip install -r requirements.txt
```

4. **Volver a la raíz**:

```bash
cd ..
```

### Paso 3: Configurar Frontend (Node.js)

1. **Ir al directorio frontend**:

```bash
cd frontend
```

2. **Instalar dependencias**:

```bash
npm install
```

3. **Volver a la raíz**:

```bash
cd ..
```

## 🚀 Iniciar el Proyecto

### Opción A: Iniciar Todo Junto (Recomendado)

Ejecuta desde la raíz del proyecto:

```bash
start_all_services.bat
```

Esto iniciará:

- ✅ Frontend en http://localhost:5174
- ✅ Backend en http://localhost:8000

### Opción B: Iniciar por Separado

**Terminal 1 - Backend:**

```bash
cd E:\jaosoft-agency
.venv\Scripts\activate
python -m uvicorn jaosoft_warp_lite_pro.api.main_api:app --reload --port 8000
```

**Terminal 2 - Frontend:**

```bash
cd E:\jaosoft-agency\frontend
npm run dev
```

## 🔍 Verificar que Todo Funciona

1. **Backend**: Abre http://localhost:8000/docs

   - Deberías ver la documentación de la API (Swagger UI)

2. **Frontend**: Abre http://localhost:5174

   - Deberías ver la interfaz de JaoSoft Agency

3. **Probar conexión**: En el frontend, intenta generar un proyecto de prueba

## ❌ Solución de Problemas Comunes

### Error: "ModuleNotFoundError"

**Solución**: Asegúrate de que el entorno virtual esté activado y las dependencias instaladas:

```bash
.venv\Scripts\activate
pip install -r jaosoft_warp_lite_pro\requirements.txt
```

### Error: "Puerto 8000 ya está en uso"

**Solución**: Cierra otros procesos que usen el puerto o cambia el puerto:

```bash
python -m uvicorn jaosoft_warp_lite_pro.api.main_api:app --reload --port 8001
```

### Error: "Puerto 5174 ya está en uso"

**Solución**: Vite usará automáticamente otro puerto, o puedes especificarlo:

```bash
npm run dev -- --port 5175
```

### Error: "node_modules no encontrado"

**Solución**: Instala las dependencias:

```bash
cd frontend
npm install
```

### Error: "No se puede conectar con la API"

**Solución**:

1. Verifica que el backend esté corriendo en http://localhost:8000
2. Verifica que no haya errores en la consola del backend
3. Revisa la configuración de CORS en `main_api.py`

## 📝 Notas Importantes

- ⚠️ **Base de Datos**: Si usas Supabase local, asegúrate de tener Docker corriendo
- ⚠️ **Variables de Entorno**: Para producción, configura `VITE_API_BASE_URL` en Vercel
- ⚠️ **Puertos**: Los puertos 8000 (backend) y 5174 (frontend) deben estar libres

## 🆘 ¿Necesitas Ayuda?

Si sigues teniendo problemas:

1. Revisa los logs en las consolas de PowerShell
2. Verifica que todas las dependencias estén instaladas
3. Asegúrate de estar en el directorio correcto al ejecutar los comandos
