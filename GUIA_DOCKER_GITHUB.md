# 🐳 Guía de Despliegue con Docker y GitHub

## 📋 Prerrequisitos

- ✅ Docker Desktop instalado y corriendo
- ✅ Git instalado
- ✅ Cuenta de GitHub
- ✅ Repositorio creado en GitHub

---

## 🔄 Paso 1: Subir Código a GitHub

### 1.1. Inicializar Git (si no está inicializado)

```powershell
# En la raíz del proyecto
git init
git add .
git commit -m "Initial commit: JaoSoft Agency v3.0"
```

### 1.2. Crear Repositorio en GitHub

1. Ve a https://github.com/new
2. Crea un nuevo repositorio (ej: `jaosoft-agency`)
3. **NO** inicialices con README, .gitignore o licencia (ya los tienes)

### 1.3. Conectar y Subir

```powershell
# Agregar remote
git remote add origin https://github.com/TU_USUARIO/jaosoft-agency.git

# Cambiar a main branch
git branch -M main

# Subir código
git push -u origin main
```

---

## 🐳 Paso 2: Configurar Docker

### 2.1. Verificar Archivos Docker

Asegúrate de tener estos archivos en la raíz:
- ✅ `Dockerfile`
- ✅ `docker-compose.yml`
- ✅ `.dockerignore`
- ✅ `docker/nginx.conf`
- ✅ `docker/start.sh`

### 2.2. Construir Imágenes

```powershell
# Construir todas las imágenes
docker-compose build

# O construir servicio específico
docker-compose build backend
docker-compose build frontend
```

### 2.3. Iniciar Servicios

```powershell
# Iniciar todos los servicios
docker-compose up -d

# Ver logs
docker-compose logs -f

# Ver estado
docker-compose ps
```

---

## 🚀 Paso 3: Desplegar desde GitHub

### Opción A: Clonar y Desplegar Localmente

```powershell
# Clonar repositorio
git clone https://github.com/TU_USUARIO/jaosoft-agency.git
cd jaosoft-agency

# Construir y ejecutar
docker-compose up -d --build
```

### Opción B: Desplegar en Servidor (VPS/Cloud)

#### En tu servidor:

```bash
# 1. Instalar Docker y Docker Compose
curl -fsSL https://get.docker.com -o get-docker.sh
sh get-docker.sh

# 2. Instalar Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/latest/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# 3. Clonar repositorio
git clone https://github.com/TU_USUARIO/jaosoft-agency.git
cd jaosoft-agency

# 4. Configurar variables de entorno
cp .env.example .env
nano .env  # Editar con tus valores

# 5. Construir y ejecutar
docker-compose up -d --build
```

---

## 🔧 Paso 4: Configuración de Variables de Entorno

### Crear archivo `.env`

```env
# Base de datos
DATABASE_URL=postgresql://postgres:postgres@db:5432/postgres

# Supabase (si usas Supabase local en Docker)
SUPABASE_URL=http://supabase:54321
SUPABASE_ANON_KEY=tu_clave_anon

# Frontend
VITE_API_BASE_URL=http://localhost:8000

# Entorno
NODE_ENV=production
PYTHONUNBUFFERED=1
```

### Usar en docker-compose

El archivo `docker-compose.yml` ya está configurado para leer `.env` automáticamente.

---

## 📊 Paso 5: Verificar Despliegue

### Verificar Servicios

```powershell
# Ver contenedores corriendo
docker-compose ps

# Ver logs
docker-compose logs backend
docker-compose logs frontend

# Verificar salud
curl http://localhost:8000/ping
curl http://localhost:5174
```

### URLs de Acceso

- **Frontend**: http://localhost:5174
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Base de Datos**: localhost:5432

---

## 🔄 Paso 6: Actualizar desde GitHub

### Cuando hagas cambios:

```powershell
# 1. Hacer cambios localmente
# 2. Commit y push
git add .
git commit -m "Descripción de cambios"
git push origin main

# 3. En el servidor, actualizar
git pull origin main
docker-compose up -d --build
```

---

## 🛠️ Comandos Útiles de Docker

### Gestión de Contenedores

```powershell
# Iniciar servicios
docker-compose up -d

# Detener servicios
docker-compose down

# Reiniciar servicios
docker-compose restart

# Ver logs en tiempo real
docker-compose logs -f

# Ver logs de un servicio específico
docker-compose logs -f backend

# Reconstruir sin cache
docker-compose build --no-cache

# Eliminar todo (incluyendo volúmenes)
docker-compose down -v
```

### Gestión de Imágenes

```powershell
# Ver imágenes
docker images

# Eliminar imágenes no usadas
docker image prune -a

# Ver uso de recursos
docker stats
```

### Acceso a Contenedores

```powershell
# Entrar al contenedor del backend
docker-compose exec backend bash

# Entrar al contenedor de la base de datos
docker-compose exec db psql -U postgres -d postgres

# Ejecutar comando en contenedor
docker-compose exec backend python -m jaosoft_warp_lite_pro.cli
```

---

## 🌐 Paso 7: Desplegar en Producción (Opcional)

### Con Docker Swarm

```powershell
# Inicializar swarm
docker swarm init

# Desplegar stack
docker stack deploy -c docker-compose.yml jaosoft

# Ver servicios
docker service ls
```

### Con Kubernetes

1. Convertir `docker-compose.yml` a Kubernetes manifests
2. Usar herramientas como `kompose`:
```powershell
kompose convert
kubectl apply -f .
```

---

## 🔐 Paso 8: Seguridad en Producción

### Recomendaciones

1. **No exponer puertos directamente**:
   - Usa un reverse proxy (Nginx, Traefik)
   - Configura SSL/TLS

2. **Variables de entorno**:
   - No commitees `.env` a Git
   - Usa secretos de Docker o servicios de gestión de secretos

3. **Firewall**:
   - Solo expón puertos necesarios (80, 443)
   - Bloquea acceso directo a base de datos

4. **Backups**:
   - Configura backups automáticos de volúmenes
   - Usa `docker volume backup`

---

## 📝 Archivos de Configuración Creados

- ✅ `Dockerfile` - Imagen multi-stage optimizada
- ✅ `docker-compose.yml` - Orquestación de servicios
- ✅ `.dockerignore` - Archivos a excluir del build
- ✅ `docker/nginx.conf` - Configuración de Nginx
- ✅ `docker/start.sh` - Script de inicio

---

## 🆘 Solución de Problemas

### Error: "Port already in use"

```powershell
# Ver qué usa el puerto
netstat -ano | findstr :8000

# O cambiar puertos en docker-compose.yml
ports:
  - "8001:8000"  # Cambiar puerto externo
```

### Error: "Cannot connect to database"

```powershell
# Verificar que la base de datos esté corriendo
docker-compose ps db

# Ver logs de la base de datos
docker-compose logs db

# Verificar variables de entorno
docker-compose exec backend env | grep DATABASE
```

### Error: "Build failed"

```powershell
# Limpiar cache y reconstruir
docker-compose build --no-cache

# Ver logs detallados
docker-compose build --progress=plain
```

---

## ✅ Checklist de Despliegue

- [ ] Código subido a GitHub
- [ ] Docker Desktop corriendo
- [ ] Archivos Docker creados
- [ ] Variables de entorno configuradas
- [ ] Imágenes construidas (`docker-compose build`)
- [ ] Servicios iniciados (`docker-compose up -d`)
- [ ] Frontend accesible (http://localhost:5174)
- [ ] Backend accesible (http://localhost:8000)
- [ ] Base de datos conectada
- [ ] Logs sin errores críticos

---

## 🎉 ¡Listo!

Tu aplicación JaoSoft Agency está desplegada en Docker y lista para usar.

**Próximos pasos**:
- Configurar dominio personalizado
- Configurar SSL/TLS
- Configurar CI/CD con GitHub Actions
- Configurar monitoreo y alertas

