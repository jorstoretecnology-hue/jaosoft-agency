# 🔍 Diagnóstico de Problemas - JaoSoft Agency

## ✅ Problemas Encontrados y Corregidos

### 1. ❌ **CRÍTICO: `Json` no importado en `generate_routes.py`**

**Problema**: El archivo usa `Json()` de psycopg2 pero no lo importa, causando `NameError` al actualizar usuarios.

**Ubicación**: `jaosoft_warp_lite_pro/api/routes/generate_routes.py` líneas 595, 662, 709

**Solución**: ✅ **CORREGIDO** - Agregado `Json` a los imports:
```python
from psycopg2.extras import RealDictCursor, Json
```

---

### 2. ⚠️ **Puerto 8000 en uso**

**Problema**: Si el puerto 8000 ya está en uso, el backend no puede iniciar.

**Solución**:
1. Cerrar procesos que usen el puerto:
```powershell
netstat -ano | findstr :8000
taskkill /PID <PID_NUMBER> /F
```

2. O usar otro puerto:
```powershell
python -m uvicorn jaosoft_warp_lite_pro.api.main_api:app --reload --port 8001
```

---

### 3. ⚠️ **PowerShell requiere `.\` para scripts**

**Problema**: En PowerShell necesitas usar `.\script.bat` en lugar de `script.bat`

**Solución**: ✅ **DOCUMENTADO** en `INSTRUCCIONES_INICIO.md`

---

## 🧪 Verificación Paso a Paso

### Paso 1: Verificar que el backend puede importarse

```powershell
.venv\Scripts\Activate.ps1
python -c "from jaosoft_warp_lite_pro.api.main_api import app; print('✅ Backend OK')"
```

**Resultado esperado**: `✅ Backend OK`

---

### Paso 2: Verificar que no hay errores de sintaxis

```powershell
python -m py_compile jaosoft_warp_lite_pro/api/routes/generate_routes.py
```

**Resultado esperado**: Sin errores

---

### Paso 3: Verificar puertos disponibles

```powershell
netstat -ano | findstr ":8000"
netstat -ano | findstr ":5174"
```

**Resultado esperado**: Sin resultados (puertos libres)

---

### Paso 4: Iniciar backend en modo prueba

```powershell
.venv\Scripts\Activate.ps1
python -m uvicorn jaosoft_warp_lite_pro.api.main_api:app --port 8000 --log-level debug
```

**Resultado esperado**:
```
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://127.0.0.1:8000
```

---

### Paso 5: Probar endpoint

En otra terminal:
```powershell
curl http://localhost:8000/ping
```

**Resultado esperado**: `{"status":"ok","message":"pong"}`

---

## 🔧 Comandos de Diagnóstico Rápido

### Verificar todo de una vez:

```powershell
# 1. Activar entorno
.venv\Scripts\Activate.ps1

# 2. Verificar imports
python -c "from jaosoft_warp_lite_pro.api.main_api import app; print('✅ Imports OK')"

# 3. Verificar sintaxis
python -m py_compile jaosoft_warp_lite_pro/api/routes/*.py

# 4. Verificar puertos
netstat -ano | findstr ":8000 :5174"

# 5. Verificar dependencias
pip list | findstr "fastapi uvicorn psycopg2"
```

---

## 📋 Checklist de Inicio

- [ ] Entorno virtual activado (debes ver `(.venv)` en el prompt)
- [ ] Dependencias del backend instaladas (`pip install -r jaosoft_warp_lite_pro/requirements.txt`)
- [ ] Dependencias del frontend instaladas (`cd frontend && npm install`)
- [ ] Puerto 8000 libre
- [ ] Puerto 5174 libre (o Vite usará otro automáticamente)
- [ ] No hay errores de importación
- [ ] Base de datos accesible (si usas Supabase local, Docker debe estar corriendo)

---

## 🚨 Errores Comunes y Soluciones

### Error: `ModuleNotFoundError: No module named 'jaosoft_warp_lite_pro'`

**Causa**: No estás en el directorio correcto o el entorno virtual no está activado.

**Solución**:
```powershell
cd E:\jaosoft-agency
.venv\Scripts\Activate.ps1
```

---

### Error: `NameError: name 'Json' is not defined`

**Causa**: ✅ **CORREGIDO** - `Json` ahora está importado en `generate_routes.py`

Si aún aparece, verifica que el archivo esté guardado y reinicia el servidor.

---

### Error: `[Errno 10048] error while attempting to bind on address`

**Causa**: El puerto ya está en uso.

**Solución**:
```powershell
# Encontrar proceso
netstat -ano | findstr :8000

# Matar proceso (reemplaza <PID> con el número)
taskkill /PID <PID> /F
```

---

### Error: `Failed to fetch` en el frontend

**Causa**: El backend no está corriendo o hay problema de CORS.

**Solución**:
1. Verifica que el backend esté corriendo: http://localhost:8000/docs
2. Verifica la consola del navegador para ver el error exacto
3. Verifica que `VITE_API_BASE_URL` esté configurado correctamente

---

## 📞 Siguiente Paso

Si después de seguir este diagnóstico aún no funciona:

1. Copia el **mensaje de error completo** de la consola
2. Ejecuta el diagnóstico completo y copia la salida
3. Verifica qué paso del checklist falla

