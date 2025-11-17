# 🗄️ Guía de Configuración de Supabase Local

## 📋 Estado Actual

Según la validación, necesitas configurar Supabase local. Aquí está el proceso completo:

---

## 🔧 Paso 1: Instalar Supabase CLI

⚠️ **IMPORTANTE**: Supabase CLI NO se puede instalar con `npm install -g`. Usa uno de estos métodos:

### Opción A: Con Scoop (Recomendado para Windows)
```powershell
# Instalar Scoop si no lo tienes
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
irm get.scoop.sh | iex

# Instalar Supabase CLI
scoop bucket add supabase https://github.com/supabase/scoop-bucket.git
scoop install supabase
```

### Opción B: Con Chocolatey (Si tienes Chocolatey)
```powershell
choco install supabase
```

### Opción C: Descarga Manual (Más Simple)
1. Ve a: https://github.com/supabase/cli/releases/latest
2. Descarga `supabase_windows_amd64.zip` (para procesadores Intel/AMD de 64 bits - la mayoría)
   - Si tienes un Surface Pro X o similar con ARM, descarga `supabase_windows_arm64.zip`
3. Extrae el archivo `supabase.exe`
4. Colócalo en `E:\jaosoft-agency\supabase\supabase.exe` (o cualquier ubicación)
5. Úsalo con la ruta completa: `E:\jaosoft-agency\supabase\supabase.exe --version`

### Verificar Instalación
```powershell
supabase --version
```

**Resultado esperado**: `supabase x.x.x` (alguna versión)

---

## 🐳 Paso 2: Instalar y Configurar Docker Desktop

1. **Descargar Docker Desktop**:
   - Ve a: https://www.docker.com/products/docker-desktop
   - Descarga e instala Docker Desktop para Windows

2. **Iniciar Docker Desktop**:
   - Abre Docker Desktop desde el menú de inicio
   - Espera a que se inicie completamente (ícono en la bandeja del sistema)

3. **Verificar Docker**:
```powershell
docker --version
docker info
```

**Resultado esperado**: Información de Docker sin errores

---

## 🚀 Paso 3: Inicializar Supabase Local

### 3.1. Inicializar Proyecto Supabase

Desde la raíz del proyecto (`E:\jaosoft-agency`):

```powershell
supabase init
```

Esto creará:
- Carpeta `supabase/` con configuración
- Archivo `supabase/config.toml`

### 3.2. Iniciar Supabase Local

```powershell
supabase start
```

**Esto iniciará**:
- ✅ Base de datos PostgreSQL (puerto 54322)
- ✅ API REST (puerto 54321)
- ✅ Supabase Studio (puerto 54323)
- ✅ Storage (puerto 54324)
- ✅ Auth (puerto 54325)

**Tiempo estimado**: 2-5 minutos (primera vez descarga imágenes)

**Resultado esperado**:
```
Started supabase local development setup.

         API URL: http://127.0.0.1:54321
     GraphQL URL: http://127.0.0.1:54321/graphql/v1
          DB URL: postgresql://postgres:postgres@127.0.0.1:54322/postgres
      Studio URL: http://127.0.0.1:54323
    Inbucket URL: http://127.0.0.1:54324
      JWT secret: super-secret-jwt-token-with-at-least-32-characters-long
        anon key: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
service_role key: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

---

## ✅ Paso 4: Validar Conexión

### 4.1. Ejecutar Script de Validación

```powershell
.\validar_supabase.bat
```

O manualmente:
```powershell
.venv\Scripts\activate
python scripts\validate_supabase_environment.py
```

### 4.2. Verificar Endpoints

**Supabase Studio** (Interfaz Web):
- Abre: http://127.0.0.1:54323
- Deberías ver el panel de administración de Supabase

**API REST**:
```powershell
curl http://127.0.0.1:54321/rest/v1/
```

**Base de Datos**:
```powershell
psql postgresql://postgres:postgres@127.0.0.1:54322/postgres -c "SELECT version();"
```

---

## 🗃️ Paso 5: Configurar Base de Datos JaoSoft

Una vez que Supabase esté corriendo, configura las tablas:

```powershell
.venv\Scripts\activate
python scripts\setup_jaosoft_database.py
```

**Esto creará**:
- ✅ Tabla `jaosoft_metrics`
- ✅ Tabla `jaosoft_projects`
- ✅ Tabla `jaosoft_activity_logs`
- ✅ Tabla `jaosoft_config`
- ✅ Tabla `jaosoft_system_config`
- ✅ Funciones y triggers necesarios

---

## 🔍 Verificación Completa

### Checklist de Validación:

- [ ] Supabase CLI instalado (`supabase --version`)
- [ ] Docker Desktop instalado y corriendo
- [ ] Supabase iniciado (`supabase start`)
- [ ] Contenedores Docker activos (4-5 contenedores)
- [ ] Supabase Studio accesible (http://127.0.0.1:54323)
- [ ] API REST respondiendo (http://127.0.0.1:54321/rest/v1/)
- [ ] Base de datos conectable
- [ ] Tablas JaoSoft creadas

### Comandos de Verificación Rápida:

```powershell
# 1. Verificar Supabase CLI
supabase --version

# 2. Verificar Docker
docker ps

# 3. Verificar estado de Supabase
supabase status

# 4. Validar conexión completa
.\validar_supabase.bat
```

---

## 🛠️ Comandos Útiles de Supabase

### Ver Estado
```powershell
supabase status
```

### Detener Supabase
```powershell
supabase stop
```

### Reiniciar Supabase
```powershell
supabase restart
```

### Ver Logs
```powershell
supabase logs
```

### Resetear Base de Datos
```powershell
supabase db reset
```

---

## ❌ Solución de Problemas

### Error: "Supabase CLI no está instalado"
**Solución**: Instala Supabase CLI (ver Paso 1)

### Error: "Docker engine no disponible"
**Solución**: 
1. Instala Docker Desktop
2. Inicia Docker Desktop
3. Espera a que se inicie completamente

### Error: "Connection refused" en puertos 54321/54322
**Solución**:
1. Verifica que Supabase esté corriendo: `supabase status`
2. Si no está corriendo: `supabase start`
3. Verifica que los puertos no estén en uso

### Error: "Failed to pull images"
**Solución**:
1. Verifica conexión a internet
2. Intenta: `supabase stop` y luego `supabase start`
3. Si persiste, reinicia Docker Desktop

### Error: "Port already in use"
**Solución**:
1. Identifica qué proceso usa el puerto:
```powershell
netstat -ano | findstr :54321
netstat -ano | findstr :54322
```
2. Cierra el proceso o cambia los puertos en `supabase/config.toml`

---

## 📝 Variables de Entorno

El script de validación crea automáticamente un archivo `.env` con:

```env
SUPABASE_URL=http://127.0.0.1:54321
SUPABASE_ANON_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
DATABASE_URL=postgresql://postgres:postgres@127.0.0.1:54322/postgres
```

Estas variables se usan automáticamente por el backend.

---

## 🎯 Próximos Pasos

Una vez que Supabase esté configurado:

1. ✅ Ejecuta `.\validar_supabase.bat` para confirmar
2. ✅ Configura las tablas: `python scripts\setup_jaosoft_database.py`
3. ✅ Inicia el backend: `.\iniciar_backend.bat`
4. ✅ Inicia el frontend: `.\iniciar_frontend.bat`
5. ✅ Accede al dashboard: http://localhost:5174/dashboard

---

## 📞 ¿Necesitas Ayuda?

Si después de seguir esta guía aún hay problemas:

1. Ejecuta `.\validar_supabase.bat` y copia la salida completa
2. Verifica los logs de Docker: `docker logs supabase_db`
3. Verifica el estado de Supabase: `supabase status`
4. Revisa que Docker Desktop esté corriendo

