# 🚀 Pasos para Configurar Supabase - Guía Rápida

## ✅ Paso 1: Supabase CLI Instalado

Ya tienes Supabase CLI en: `E:\jaosoft-agency\supabase\supabase.exe`

Versión verificada: **2.58.5** ✅

---

## 🔧 Paso 2: Verificar Docker Desktop

Asegúrate de que Docker Desktop esté instalado y corriendo:

```powershell
docker --version
docker info
```

Si Docker no está instalado:
1. Descarga desde: https://www.docker.com/products/docker-desktop
2. Instala Docker Desktop
3. Inicia Docker Desktop
4. Espera a que se inicie completamente (ícono en la bandeja del sistema)

---

## 🚀 Paso 3: Inicializar Supabase

Ejecuta el script automatizado:
```powershell
.\inicializar_supabase.bat
```

O manualmente:
```powershell
# Inicializar (solo la primera vez)
E:\jaosoft-agency\supabase\supabase.exe init

# Iniciar Supabase
E:\jaosoft-agency\supabase\supabase.exe start
```

**Tiempo estimado**: 2-5 minutos (primera vez descarga imágenes de Docker)

**Resultado esperado**:
```
Started supabase local development setup.

         API URL: http://127.0.0.1:54321
     GraphQL URL: http://127.0.0.1:54321/graphql/v1
          DB URL: postgresql://postgres:postgres@127.0.0.1:54322/postgres
      Studio URL: http://127.0.0.1:54323
```

---

## ✅ Paso 4: Validar Conexión

```powershell
.\validar_supabase.bat
```

Deberías ver:
- ✅ Supabase CLI: 2.58.5
- ✅ Docker engine: activo
- ✅ Contenedores: 4-5 activos
- ✅ API URL: conectada
- ✅ Database URL: conectada

---

## 🗃️ Paso 5: Configurar Base de Datos

Una vez que Supabase esté corriendo, configura las tablas:

```powershell
.venv\Scripts\activate
python scripts\setup_jaosoft_database.py
```

Esto creará:
- ✅ Tabla `jaosoft_metrics`
- ✅ Tabla `jaosoft_projects`
- ✅ Tabla `jaosoft_activity_logs`
- ✅ Tabla `jaosoft_config`
- ✅ Tabla `jaosoft_system_config`

---

## 🎯 Verificación Final

### 1. Verificar Estado de Supabase
```powershell
E:\jaosoft-agency\supabase\supabase.exe status
```

### 2. Abrir Supabase Studio
Abre en tu navegador: http://127.0.0.1:54323

Deberías ver el panel de administración de Supabase.

### 3. Probar API
```powershell
curl http://127.0.0.1:54321/rest/v1/
```

---

## 📋 Comandos Útiles

### Ver Estado
```powershell
E:\jaosoft-agency\supabase\supabase.exe status
```

### Detener Supabase
```powershell
E:\jaosoft-agency\supabase\supabase.exe stop
```

### Reiniciar Supabase
```powershell
E:\jaosoft-agency\supabase\supabase.exe restart
```

### Ver Logs
```powershell
E:\jaosoft-agency\supabase\supabase.exe logs
```

### Resetear Base de Datos
```powershell
E:\jaosoft-agency\supabase\supabase.exe db reset
```

---

## ❌ Solución de Problemas

### Error: "Docker engine no disponible"
**Solución**: Inicia Docker Desktop y espera a que se inicie completamente.

### Error: "Port already in use"
**Solución**: 
```powershell
# Ver qué proceso usa el puerto
netstat -ano | findstr :54321
netstat -ano | findstr :54322

# O detén Supabase y reinicia
E:\jaosoft-agency\supabase\supabase.exe stop
E:\jaosoft-agency\supabase\supabase.exe start
```

### Error: "Failed to pull images"
**Solución**: 
1. Verifica tu conexión a internet
2. Reinicia Docker Desktop
3. Intenta nuevamente: `E:\jaosoft-agency\supabase\supabase.exe start`

---

## 🎉 ¡Listo!

Una vez completados estos pasos:
1. ✅ Supabase estará corriendo localmente
2. ✅ Las tablas estarán configuradas
3. ✅ El backend podrá conectarse a Supabase
4. ✅ El dashboard funcionará correctamente

**Próximo paso**: Inicia el backend y frontend para usar Supabase.

