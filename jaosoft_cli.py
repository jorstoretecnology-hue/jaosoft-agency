#!/usr/bin/env python3
"""
CLI Personalizada de Jaosoft Agency
Comando principal: jaosoft new <project-name> --stack <stack>

Ejemplos:
  python jaosoft_cli.py new mi-proyecto --stack vue-supabase
  python jaosoft_cli.py new mi-app --stack react-firebase
  python jaosoft_cli.py new mi-sistema --stack angular-express
"""

import argparse
import os
import sys
import subprocess
import json
from datetime import datetime
from pathlib import Path

class JaosoftCLI:
    """CLI principal de Jaosoft Agency"""

    def __init__(self):
        self.base_path = Path("e:/jaosoft-agency")
        self.outputs_path = self.base_path / "outputs"
        self.templates_path = self.base_path / "jaosoft_warp_lite_pro" / "templates"

        # Stacks disponibles
        self.available_stacks = {
            'vue-supabase': {'frontend': 'vue', 'backend': 'supabase'},
            'vue-firebase': {'frontend': 'vue', 'backend': 'firebase'},
            'vue-express': {'frontend': 'vue', 'backend': 'express'},
            'vue-nodejs': {'frontend': 'vue', 'backend': 'nodejs'},
            'react-supabase': {'frontend': 'react', 'backend': 'supabase'},
            'react-firebase': {'frontend': 'react', 'backend': 'firebase'},
            'react-express': {'frontend': 'react', 'backend': 'express'},
            'react-nodejs': {'frontend': 'react', 'backend': 'nodejs'},
            'angular-supabase': {'frontend': 'angular', 'backend': 'supabase'},
            'angular-firebase': {'frontend': 'angular', 'backend': 'firebase'},
            'angular-express': {'frontend': 'angular', 'backend': 'express'},
            'nextjs-supabase': {'frontend': 'nextjs', 'backend': 'supabase'},
            'nextjs-firebase': {'frontend': 'nextjs', 'backend': 'firebase'},
            'svelte-supabase': {'frontend': 'svelte', 'backend': 'supabase'},
            'vanilla-supabase': {'frontend': 'vanilla', 'backend': 'supabase'},
        }

    def validate_environment(self):
        """Valida que el entorno esté listo"""
        print("🔍 Validando entorno Jaosoft Agency...")

        # Verificar que el script de validación existe
        validation_script = self.base_path / "scripts" / "validate_supabase_environment.py"
        if not validation_script.exists():
            print("❌ Script de validación no encontrado")
            return False

        # Ejecutar validación
        try:
            result = subprocess.run([
                sys.executable, str(validation_script)
            ], capture_output=True, text=True, timeout=30)

            if result.returncode == 0:
                print("✅ Entorno validado exitosamente")
                return True
            else:
                print(f"❌ Error en validación: {result.stderr}")
                return False
        except Exception as e:
            print(f"❌ Error ejecutando validación: {e}")
            return False

    def create_project_structure(self, project_name: str, stack: str) -> dict:
        """Crea la estructura del proyecto"""
        print(f"🏗️ Creando estructura para proyecto: {project_name}")
        print(f"📚 Stack seleccionado: {stack}")

        # Obtener configuración del stack
        if stack not in self.available_stacks:
            print(f"❌ Stack '{stack}' no disponible")
            print(f"💡 Stacks disponibles: {', '.join(self.available_stacks.keys())}")
            return {'success': False, 'error': 'Stack no disponible'}

        stack_config = self.available_stacks[stack]
        frontend = stack_config['frontend']
        backend = stack_config['backend']

        # Crear directorio del proyecto
        project_path = self.outputs_path / project_name
        try:
            project_path.mkdir(parents=True, exist_ok=False)
            print(f"✅ Directorio creado: {project_path}")
        except FileExistsError:
            print(f"❌ El proyecto '{project_name}' ya existe")
            return {'success': False, 'error': 'Proyecto ya existe'}

        # Crear estructura base
        structure = {
            'frontend': project_path / 'frontend',
            'backend': project_path / 'backend',
            'docs': project_path / 'docs'
        }

        for dir_name, dir_path in structure.items():
            dir_path.mkdir(exist_ok=True)
            print(f"✅ Directorio {dir_name} creado")

        # Copiar templates
        self.copy_frontend_template(structure['frontend'], frontend)
        self.copy_backend_template(structure['backend'], backend)

        # Crear archivos de configuración
        self.create_project_config(project_path, project_name, stack_config)
        self.create_readme(project_path, project_name, stack_config)
        self.create_changelog(project_path, project_name)

        return {
            'success': True,
            'project_path': str(project_path),
            'frontend': frontend,
            'backend': backend,
            'stack': stack
        }

    def copy_frontend_template(self, target_path: Path, framework: str):
        """Copia la plantilla de frontend"""
        template_path = self.templates_path / 'frontend' / framework

        if not template_path.exists():
            print(f"⚠️ Plantilla de frontend '{framework}' no encontrada, creando estructura básica")
            self.create_basic_frontend(target_path, framework)
            return

        try:
            import shutil
            shutil.copytree(template_path, target_path, dirs_exist_ok=True)
            print(f"✅ Plantilla frontend '{framework}' copiada")
        except Exception as e:
            print(f"❌ Error copiando plantilla frontend: {e}")
            self.create_basic_frontend(target_path, framework)

    def copy_backend_template(self, target_path: Path, framework: str):
        """Copia la plantilla de backend"""
        template_path = self.templates_path / 'backend' / framework

        if not template_path.exists():
            print(f"⚠️ Plantilla de backend '{framework}' no encontrada, creando estructura básica")
            self.create_basic_backend(target_path, framework)
            return

        try:
            import shutil
            shutil.copytree(template_path, target_path, dirs_exist_ok=True)
            print(f"✅ Plantilla backend '{framework}' copiada")
        except Exception as e:
            print(f"❌ Error copiando plantilla backend: {e}")
            self.create_basic_backend(target_path, framework)

    def create_basic_frontend(self, target_path: Path, framework: str):
        """Crea una estructura básica de frontend"""
        # Crear package.json
        package_json = {
            "name": "frontend",
            "version": "1.0.0",
            "description": "Frontend generado por Jaosoft Agency",
            "main": "index.js",
            "scripts": {
                "dev": "vite",
                "build": "vite build",
                "preview": "vite preview"
            },
            "dependencies": {},
            "devDependencies": {
                "vite": "^5.0.0"
            }
        }

        # Agregar dependencias específicas del framework
        if framework == 'vue':
            package_json['dependencies']['vue'] = '^3.0.0'
            package_json['devDependencies']['@vitejs/plugin-vue'] = '^5.0.0'
        elif framework == 'react':
            package_json['dependencies']['react'] = '^18.0.0'
            package_json['dependencies']['react-dom'] = '^18.0.0'
            package_json['devDependencies']['@vitejs/plugin-react'] = '^4.0.0'
        elif framework == 'angular':
            package_json['dependencies']['@angular/core'] = '^17.0.0'
            package_json['dependencies']['@angular/platform-browser'] = '^17.0.0'

        with open(target_path / 'package.json', 'w') as f:
            json.dump(package_json, f, indent=2)

        # Crear index.html básico
        html_content = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Frontend - Jaosoft Agency</title>
</head>
<body>
    <div id="app">
        <h1>🚀 Frontend generado por Jaosoft Agency</h1>
        <p>Framework: {framework}</p>
        <p>¡Listo para desarrollo!</p>
    </div>
    <script type="module" src="/src/main.js"></script>
</body>
</html>"""

        with open(target_path / 'index.html', 'w', encoding='utf-8') as f:
            f.write(html_content)

        # Crear vite.config.js
        vite_config = """import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue' // si usas Vue
// import react from '@vitejs/plugin-react' // si usas React

export default defineConfig({
  plugins: [
    // vue(), // descomenta para Vue
    // react(), // descomenta para React
  ],
  server: {
    port: 3000,
    open: true
  }
})"""

        with open(target_path / 'vite.config.js', 'w') as f:
            f.write(vite_config)

        # Crear src/main.js básico
        main_js = """// Frontend generado por Jaosoft Agency
console.log('🚀 Jaosoft Agency - Frontend iniciado')

// Ejemplo básico - reemplaza con tu código
const app = document.getElementById('app')
if (app) {
  app.innerHTML = `
    <div style="padding: 20px; font-family: Arial, sans-serif;">
      <h1>🚀 ¡Bienvenido a Jaosoft Agency!</h1>
      <p>Tu frontend está listo para desarrollo.</p>
      <p><strong>Framework:</strong> ${framework}</p>
      <p><strong>Fecha:</strong> ${new Date().toLocaleDateString()}</p>
    </div>
  `
}"""

        src_path = target_path / 'src'
        src_path.mkdir(exist_ok=True)

        with open(src_path / 'main.js', 'w') as f:
            f.write(main_js)

    def create_basic_backend(self, target_path: Path, framework: str):
        """Crea una estructura básica de backend"""
        # Crear package.json
        package_json = {
            "name": "backend",
            "version": "1.0.0",
            "description": "Backend generado por Jaosoft Agency",
            "main": "server.js",
            "scripts": {
                "start": "node server.js",
                "dev": "nodemon server.js"
            },
            "dependencies": {},
            "devDependencies": {
                "nodemon": "^3.0.0"
            }
        }

        # Agregar dependencias específicas
        if framework == 'express':
            package_json['dependencies']['express'] = '^4.18.0'
        elif framework == 'supabase':
            package_json['dependencies']['@supabase/supabase-js'] = '^2.0.0'

        with open(target_path / 'package.json', 'w') as f:
            json.dump(package_json, f, indent=2)

        # Crear server.js básico
        server_content = f"""// Backend generado por Jaosoft Agency
const express = require('express');
const app = express();
const PORT = process.env.PORT || 5000;

app.use(express.json());

// Middleware de CORS
app.use((req, res, next) => {{
  res.header('Access-Control-Allow-Origin', '*');
  res.header('Access-Control-Allow-Headers', 'Origin, X-Requested-With, Content-Type, Accept');
  res.header('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS');
  next();
}});

// Rutas básicas
app.get('/', (req, res) => {{
  res.json({{
    message: '🚀 Backend Jaosoft Agency',
    framework: '{framework}',
    timestamp: new Date().toISOString(),
    status: 'activo'
  }});
}});

app.get('/health', (req, res) => {{
  res.json({{
    status: 'OK',
    uptime: process.uptime(),
    timestamp: new Date().toISOString()
  }});
}});

// Iniciar servidor
app.listen(PORT, () => {{
  console.log(`🚀 Servidor {framework} ejecutándose en puerto ${{PORT}}`);
  console.log(`📊 Health check: http://localhost:${{PORT}}/health`);
}});

module.exports = app;"""

        with open(target_path / 'server.js', 'w') as f:
            f.write(server_content)

    def create_project_config(self, project_path: Path, project_name: str, stack_config: dict):
        """Crea archivo de configuración del proyecto"""
        config = {
            "project_name": project_name,
            "created_at": datetime.now().isoformat(),
            "stack": {
                "frontend": stack_config['frontend'],
                "backend": stack_config['backend']
            },
            "endpoints": {
                "frontend": "http://localhost:3000",
                "backend": "http://localhost:5000",
                "supabase": {
                    "api": "http://127.0.0.1:54321",
                    "db": "postgresql://postgres:postgres@127.0.0.1:54322/postgres",
                    "studio": "http://127.0.0.1:54323"
                }
            },
            "generated_by": "Jaosoft Agency CLI v2.7.0"
        }

        with open(project_path / 'jaosoft-config.json', 'w') as f:
            json.dump(config, f, indent=2)

        print("✅ Archivo de configuración creado")

    def create_readme(self, project_path: Path, project_name: str, stack_config: dict):
        """Crea README.md del proyecto"""
        readme_content = f"""# 🚀 {project_name}

**Proyecto generado por Jaosoft Agency**

## 📊 Información del Proyecto

- **Nombre:** {project_name}
- **Frontend:** {stack_config['frontend']}
- **Backend:** {stack_config['backend']}
- **Generado:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- **Versión:** 1.0.0

## 🏗️ Stack Tecnológico

### Frontend
- **Framework:** {stack_config['frontend'].title()}
- **Puerto:** 3000
- **URL:** http://localhost:3000

### Backend
- **Framework:** {stack_config['backend'].title()}
- **Puerto:** 5000
- **URL:** http://localhost:5000

### Base de Datos (Supabase Local)
- **API:** http://127.0.0.1:54321
- **Studio:** http://127.0.0.1:54323
- **Database:** postgresql://postgres:postgres@127.0.0.1:54322/postgres

## 🚀 Inicio Rápido

### 1. Instalar dependencias

```bash
# Frontend
cd frontend
npm install

# Backend
cd backend
npm install
```

### 2. Configurar variables de entorno

Crea un archivo `.env` en el directorio backend:

```env
NODE_ENV=development
PORT=5000

# Supabase (si usas backend Supabase)
SUPABASE_URL=http://127.0.0.1:54321
SUPABASE_ANON_KEY=tu_clave_anonima
```

### 3. Iniciar servicios

```bash
# Terminal 1 - Frontend
cd frontend
npm run dev

# Terminal 2 - Backend
cd backend
npm run dev
```

## 📁 Estructura del Proyecto

```
{project_name}/
├── frontend/           # Código del frontend
├── backend/            # Código del backend
├── docs/              # Documentación
├── jaosoft-config.json # Configuración del proyecto
├── README.md          # Este archivo
└── CHANGELOG.md       # Historial de cambios
```

## 🔧 Comandos Disponibles

### Frontend
- `npm run dev` - Iniciar servidor de desarrollo
- `npm run build` - Construir para producción
- `npm run preview` - Vista previa de producción

### Backend
- `npm start` - Iniciar servidor
- `npm run dev` - Iniciar con nodemon

## 📚 Documentación

- [Studio de Supabase](http://127.0.0.1:54323) - Gestión de base de datos
- [API de Supabase](http://127.0.0.1:54321) - Documentación de API
- [Jaosoft Agency](https://github.com/jorstoretecnology-hue/jaosoft-agency) - Plataforma generadora

## 🤝 Contribución

Este proyecto fue generado automáticamente por **Jaosoft Agency**, una plataforma de generación de proyectos fullstack con integración de Supabase.

## 📄 Licencia

MIT License - Libre uso con atribución.

---

**Generado por Jaosoft Agency CLI v2.7.0** 🚀
"""

        with open(project_path / 'README.md', 'w', encoding='utf-8') as f:
            f.write(readme_content)

        print("✅ README.md creado")

    def create_changelog(self, project_path: Path, project_name: str):
        """Crea CHANGELOG.md del proyecto"""
        changelog_content = f"""# 🧾 CHANGELOG - {project_name}

**Historial de cambios del proyecto {project_name}**

---

## 🚀 v1.0.0 - Proyecto Inicial (Generado por Jaosoft Agency)

📅 **{datetime.now().strftime('%Y-%m-%d')}**
🎯 _Proyecto generado automáticamente por Jaosoft Agency._

### ✨ Características Iniciales

- ✅ Estructura de proyecto completa
- ✅ Configuración de frontend y backend
- ✅ Integración con Supabase local
- ✅ Scripts de desarrollo listos
- ✅ Documentación automática generada

### 📁 Archivos Creados

- `frontend/` - Código del frontend
- `backend/` - Código del backend
- `docs/` - Documentación del proyecto
- `README.md` - Guía de instalación y uso
- `jaosoft-config.json` - Configuración del proyecto

### 🔧 Configuración

- **Frontend:** Listo para desarrollo en puerto 3000
- **Backend:** Listo para desarrollo en puerto 5000
- **Supabase:** Configurado con endpoints locales
- **Variables de entorno:** Archivo `.env` template creado

---

## 📘 Próximos Pasos

1. **Instalar dependencias:**
   ```bash
   cd frontend && npm install
   cd backend && npm install
   ```

2. **Configurar variables de entorno:**
   - Copia `.env.example` a `.env`
   - Configura las claves de Supabase si es necesario

3. **Iniciar desarrollo:**
   ```bash
   # Frontend
   cd frontend && npm run dev

   # Backend
   cd backend && npm start
   ```

4. **Explorar Supabase:**
   - Abre [Studio](http://127.0.0.1:54323) para gestionar la base de datos
   - Revisa la [API](http://127.0.0.1:54321) para endpoints disponibles

---

**Generado automáticamente por Jaosoft Agency** 🤖
"""

        with open(project_path / 'CHANGELOG.md', 'w', encoding='utf-8') as f:
            f.write(changelog_content)

        print("✅ CHANGELOG.md creado")

    def create_supabase_config(self, project_path: Path, project_name: str):
        """Crea configuración específica de Supabase si es necesario"""
        backend_path = project_path / 'backend'

        if (backend_path / 'supabase').exists():
            print("✅ Configuración de Supabase ya existe")
            return

        # Crear directorio supabase
        supabase_path = backend_path / 'supabase'
        supabase_path.mkdir(exist_ok=True)

        # Crear config.toml básico
        config_content = f"""# Configuración de Supabase para {project_name}
project_id = "jaosoft-agency"

[api]
enabled = true
port = 54321
schemas = ["public", "graphql_public"]
extra_search_path = ["public", "extensions"]
max_rows = 1000

[db]
port = 54322
shadow_port = 54320
major_version = 15

[studio]
enabled = true
port = 54323
api_url = "http://localhost:54321"

[inbucket]
enabled = true
port = 54324
smtp_port = 54325
pop3_port = 54326

[auth]
enabled = true
port = 9999
site_url = "http://localhost:3000"
additional_redirect_urls = ["https://localhost:3000"]
jwt_expiry = 3600
enable_signup = true
enable_anonymous_sign_ins = false

[auth.email]
enable_signup = true
double_confirm_changes = true
enable_confirmations = false

[auth.sms]
enable_signup = true
enable_confirmations = false
"""

        with open(supabase_path / 'config.toml', 'w') as f:
            f.write(config_content)

        print("✅ Configuración de Supabase creada")

    def run_command(self, command: str, cwd: str = None):
        """Ejecuta un comando del sistema"""
        try:
            result = subprocess.run(command, shell=True, cwd=cwd,
                                  capture_output=True, text=True)
            return result.returncode == 0, result.stdout, result.stderr
        except Exception as e:
            return False, "", str(e)

    def new_project(self, project_name: str, stack: str = 'vue-supabase'):
        """Crea un nuevo proyecto con el stack especificado"""
        print(f"\n🚀 Jaosoft Agency - Generando nuevo proyecto")
        print("=" * 50)
        print(f"📁 Proyecto: {project_name}")
        print(f"📚 Stack: {stack}")
        print("=" * 50)

        # 1. Validar entorno
        if not self.validate_environment():
            print("❌ Entorno no válido. Ejecuta validación manual primero.")
            return False

        # 2. Crear estructura del proyecto
        result = self.create_project_structure(project_name, stack)

        if not result['success']:
            print(f"❌ Error creando proyecto: {result['error']}")
            return False

        project_path = result['project_path']

        # 3. Configuración específica de Supabase
        if 'supabase' in stack:
            self.create_supabase_config(Path(project_path), project_name)

        # 4. Instalar dependencias automáticamente
        print("\n📦 Instalando dependencias...")

        # Frontend
        frontend_path = Path(project_path) / 'frontend'
        if frontend_path.exists():
            success, stdout, stderr = self.run_command('npm install', str(frontend_path))
            if success:
                print("✅ Dependencias frontend instaladas")
            else:
                print(f"⚠️ Error instalando frontend: {stderr}")

        # Backend
        backend_path = Path(project_path) / 'backend'
        if backend_path.exists():
            success, stdout, stderr = self.run_command('npm install', str(backend_path))
            if success:
                print("✅ Dependencias backend instaladas")
            else:
                print(f"⚠️ Error instalando backend: {stderr}")

        # 5. Mostrar resumen final
        self.show_project_summary(result)

        return True

    def show_project_summary(self, result: dict):
        """Muestra el resumen del proyecto creado"""
        print("\n" + "=" * 60)
        print("PROYECTO CREADO EXITOSAMENTE!")
        print("=" * 60)

        print(f"Ubicacion: {result['project_path']}")
        print(f"Frontend: {result['frontend']}")
        print(f"Backend: {result['backend']}")
        print(f"Stack: {result['stack']}")

        print("\nArchivos creados:")
        print(f"   README.md - Guia de instalacion")
        print(f"   CHANGELOG.md - Historial de cambios")
        print(f"   jaosoft-config.json - Configuracion")
        print(f"   package.json - Dependencias")

        print("\nSiguientes pasos:")
        print(f"   1. cd {Path(result['project_path']).name}")
        print(f"   2. cd frontend && npm run dev")
        print(f"   3. cd backend && npm start")
        print(f"   4. Abrir http://localhost:3000")

        print("\nComandos utiles:")
        print(f"   Supabase Studio: http://127.0.0.1:54323")
        print(f"   Supabase API: http://127.0.0.1:54321")
        print(f"   Documentacion: {result['project_path']}/README.md")

        print(f"\nProyecto '{Path(result['project_path']).name}' listo para desarrollo!")
        print("=" * 60)

def main():
    """Función principal de la CLI"""
    parser = argparse.ArgumentParser(
        description="Jaosoft Agency CLI - Generador de proyectos fullstack",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos de uso:

  # Crear proyecto Vue.js con Supabase
  python jaosoft_cli.py new mi-proyecto --stack vue-supabase

  # Crear proyecto React con Firebase
  python jaosoft_cli.py new mi-app --stack react-firebase

  # Crear proyecto Angular con Express
  python jaosoft_cli.py new mi-sistema --stack angular-express

  # Ver stacks disponibles
  python jaosoft_cli.py new --help

Stacks disponibles:
  vue-supabase, vue-firebase, vue-express, vue-nodejs
  react-supabase, react-firebase, react-express, react-nodejs
  angular-supabase, angular-firebase, angular-express
  nextjs-supabase, nextjs-firebase, svelte-supabase, vanilla-supabase
        """
    )

    parser.add_argument('command', choices=['new'], help='Comando a ejecutar')
    parser.add_argument('project_name', help='Nombre del proyecto')
    parser.add_argument('--stack', default='vue-supabase',
                       choices=list(JaosoftCLI().available_stacks.keys()),
                       help='Stack tecnológico (default: vue-supabase)')

    args = parser.parse_args()

    if args.command == 'new':
        cli = JaosoftCLI()
        success = cli.new_project(args.project_name, args.stack)
        sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
