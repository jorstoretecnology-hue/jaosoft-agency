# 🚀 Inicio Rápido - PowerShell

## ⚡ Comandos Rápidos para PowerShell

### 🔴 Importante: En PowerShell usa `.\` antes del nombre del script

---

## 📋 Iniciar el Proyecto (2 Ventanas)

### Ventana 1 - Backend:
```powershell
.\iniciar_backend.bat
```

### Ventana 2 - Frontend:
```powershell
.\iniciar_frontend.bat
```

---

## 🔍 Verificar Instalación

```powershell
.\verificar_instalacion.bat
```

---

## 🛠️ Comandos Manuales (si prefieres)

### Backend:
```powershell
.venv\Scripts\Activate.ps1
python -m uvicorn jaosoft_warp_lite_pro.api.main_api:app --reload --port 8000
```

### Frontend:
```powershell
cd frontend
npm run dev
```

---

## ⚠️ Nota sobre PowerShell

PowerShell requiere el prefijo `.\` para ejecutar scripts en el directorio actual por seguridad. Esto es normal y esperado.

Si prefieres usar CMD en lugar de PowerShell, los scripts funcionarán sin el `.\`

---

## ✅ Verificar que Funciona

1. **Backend**: http://localhost:8000/docs
2. **Frontend**: http://localhost:5174

