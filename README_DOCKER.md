# 🐳 Despliegue con Docker - Guía Rápida

## 🚀 Inicio Rápido

### 1. Subir a GitHub

```powershell
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/TU_USUARIO/jaosoft-agency.git
git push -u origin main
```

### 2. Desplegar con Docker

```powershell
# Opción A: Script automatizado (Windows)
.\desplegar_docker.bat

# Opción B: Comandos manuales
docker-compose build
docker-compose up -d
```

### 3. Verificar

- Frontend: http://localhost:5174
- Backend: http://localhost:8000
- API Docs: http://localhost:8000/docs

---

## 📋 Comandos Útiles

```powershell
# Ver estado
docker-compose ps

# Ver logs
docker-compose logs -f

# Detener
docker-compose down

# Reiniciar
docker-compose restart

# Limpiar todo
docker-compose down -v
```

---

## 📖 Documentación Completa

Ver `GUIA_DOCKER_GITHUB.md` para instrucciones detalladas.

