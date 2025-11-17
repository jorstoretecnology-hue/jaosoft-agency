# 🐳 Docker Desktop - Iniciar Servidor

## ⚠️ Problema Detectado

Docker está instalado pero el servidor no está corriendo.

**Error**: `error during connect: Get "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/v1.51/info"`

## ✅ Solución

1. **Abre Docker Desktop**:
   - Busca "Docker Desktop" en el menú de inicio
   - O busca el ícono de Docker en la bandeja del sistema (systray)

2. **Espera a que se inicie completamente**:
   - Verás el ícono de Docker en la bandeja del sistema
   - Cuando esté listo, el ícono dejará de animarse
   - Puede tardar 30-60 segundos

3. **Verifica que esté corriendo**:
```powershell
docker info
```

**Resultado esperado**: Deberías ver información del servidor sin errores.

## 🚀 Una vez que Docker esté corriendo

Ejecuta:
```powershell
E:\jaosoft-agency\supabase\supabase.exe init
```

Cuando pregunte sobre VS Code settings, responde: **N** (No)

Luego:
```powershell
E:\jaosoft-agency\supabase\supabase.exe start
```

