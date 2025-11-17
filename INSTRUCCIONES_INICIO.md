# 📖 Instrucciones para Iniciar el Proyecto

## 🎯 Método Más Simple (Recomendado)

### Paso 1: Abre DOS ventanas de PowerShell o CMD

### Paso 2: En la Primera Ventana (Backend)

**En PowerShell, ejecuta:**

```powershell
.\iniciar_backend.bat
```

**O en CMD, ejecuta:**

```cmd
iniciar_backend.bat
```

**O manualmente:**

```bash
.venv\Scripts\activate
python -m uvicorn jaosoft_warp_lite_pro.api.main_api:app --reload --port 8000
```

**Espera a ver este mensaje:**

```
INFO:     Uvicorn running on http://127.0.0.1:8000
```

### Paso 3: En la Segunda Ventana (Frontend)

**En PowerShell, ejecuta:**

```powershell
.\iniciar_frontend.bat
```

**O en CMD, ejecuta:**

```cmd
iniciar_frontend.bat
```

**O manualmente:**

```bash
cd frontend
npm run dev
```

**Espera a ver este mensaje:**

```
VITE v7.x.x  ready in xxx ms
➜  Local:   http://localhost:5174/
```

### Paso 4: Abre tu Navegador

- **Frontend**: http://localhost:5174
- **Backend API**: http://localhost:8000/docs

---

## 🔧 Si Algo No Funciona

### Error: "Entorno virtual no encontrado"

**Solución:**

```bash
python -m venv .venv
.venv\Scripts\activate
cd jaosoft_warp_lite_pro
pip install -r requirements.txt
cd ..
```

### Error: "ModuleNotFoundError"

**Solución:**

1. Asegúrate de que el entorno virtual esté activado (debes ver `(.venv)` al inicio de la línea)
2. Instala las dependencias:

```bash
cd jaosoft_warp_lite_pro
pip install -r requirements.txt
cd ..
```

### Error: "node_modules no encontrado"

**Solución:**

```bash
cd frontend
npm install
cd ..
```

### Error: "Puerto 8000 ya está en uso"

**Solución:**

1. Cierra otros programas que usen el puerto 8000
2. O cambia el puerto del backend a 8001:

```bash
python -m uvicorn jaosoft_warp_lite_pro.api.main_api:app --reload --port 8001
```

3. Actualiza `frontend/src/services/api.js` para usar el puerto 8001

### Error: "No se puede conectar con la API"

**Solución:**

1. Verifica que el backend esté corriendo (debe mostrar "Uvicorn running")
2. Abre http://localhost:8000/ping en el navegador - debe responder `{"status":"ok","message":"pong"}`
3. Si no responde, revisa los errores en la consola del backend

---

## ✅ Verificación Rápida

1. **Backend funcionando**: Abre http://localhost:8000/docs - Debe mostrar la documentación de la API
2. **Frontend funcionando**: Abre http://localhost:5174 - Debe mostrar la interfaz de JaoSoft
3. **Conexión**: En el frontend, intenta hacer clic en cualquier botón que llame a la API

---

## 📞 ¿Necesitas Más Ayuda?

Si sigues teniendo problemas:

1. Copia el mensaje de error completo
2. Verifica que Node.js y Python estén instalados correctamente
3. Asegúrate de estar en el directorio correcto (`E:\jaosoft-agency`)
