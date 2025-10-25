#!/usr/bin/env python3
"""
Generador de Documentación Técnica - JaoSoft Agency
Genera documentación completa para proyectos de software
"""

import os
import sys
import json
import argparse
from datetime import datetime
from pathlib import Path

class DocumentationGenerator:
    def __init__(self, project_name, project_type="Sistema Web", features=None):
        self.project_name = project_name
        self.project_type = project_type
        self.features = features or []
        self.output_dir = Path("outputs") / project_name / "docs"
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
    def ensure_output_dir(self):
        """Crea el directorio de salida si no existe"""
        self.output_dir.mkdir(parents=True, exist_ok=True)
        print(f"📁 Directorio creado: {self.output_dir}")
        
    def generate_prd(self):
        """Genera el PRD (Product Requirements Document)"""
        # Procesar features - pueden venir como string separado por comas o como lista
        if isinstance(self.features, str):
            features = [f.strip() for f in self.features.split(',')]
        elif isinstance(self.features, list):
            # Si es una lista, puede que tenga un solo string con comas
            if len(self.features) == 1 and ',' in str(self.features[0]):
                features = [f.strip() for f in str(self.features[0]).split(',')]
            else:
                features = [str(f).strip() for f in self.features]
        else:
            features = []
        
        # Si features está vacío, usar funcionalidades por defecto
        if not features:
            features = [
                "Autenticación de usuarios",
                "Dashboard principal", 
                "Gestión de datos",
                "Reportes y estadísticas",
                "Configuración del sistema"
            ]
        
        features_list = "\n".join([f"- [x] {feature}" for feature in features])
        
        prd_content = f"""# PRD: {self.project_name} — {self.project_type}

## 📋 Información del Proyecto
- **Nombre**: {self.project_name}
- **Tipo**: {self.project_type}
- **Fecha de creación**: {self.created_at}
- **Versión**: 1.0.0

## 🎯 Visión
Crear un {self.project_type.lower()} profesional y escalable para {self.project_name}, con funcionalidades modernas y una experiencia de usuario excepcional.

## ✨ Funcionalidades Principales
{features_list}

## 🎨 Diseño y UX
- Interfaz intuitiva y responsive
- Diseño moderno con Tailwind CSS
- Experiencia de usuario optimizada
- Compatible con dispositivos móviles

## 🔧 Arquitectura Técnica
- **Frontend**: Vue.js 3 + Tailwind CSS + Vite
- **Backend**: Supabase (PostgreSQL + Auth + Edge Functions)
- **Despliegue**: Vercel + Supabase
- **Estado**: Pinia para gestión de estado
- **Routing**: Vue Router

## 📊 Métricas de Éxito
- Tiempo de carga < 2 segundos
- 99.9% de disponibilidad
- Soporte para 1000+ usuarios concurrentes
- Experiencia móvil optimizada

## 🚀 Roadmap
### Fase 1 (MVP)
- [ ] Funcionalidades básicas implementadas
- [ ] Autenticación y autorización
- [ ] Interfaz principal

### Fase 2 (Mejoras)
- [ ] Optimizaciones de rendimiento
- [ ] Funcionalidades avanzadas
- [ ] Integraciones adicionales

### Fase 3 (Escalabilidad)
- [ ] Monitoreo y analytics
- [ ] Internacionalización
- [ ] API pública

## 📝 Notas Adicionales
- Desarrollo ágil con entregas semanales
- Documentación técnica completa
- Testing automatizado
- Código limpio y mantenible
"""
        
        self._write_file("PRD.md", prd_content)
        
    def generate_user_stories(self):
        """Genera las User Stories"""
        user_stories_content = f"""# User Stories: {self.project_name}

## 👤 Administrador
- Como administrador, quiero gestionar todos los aspectos del sistema para mantener el control total.
- Como administrador, quiero ver reportes detallados para tomar decisiones informadas.
- Como administrador, quiero gestionar usuarios y permisos para mantener la seguridad.

## 🎨 Usuario Estándar
- Como usuario, quiero acceder fácilmente a las funcionalidades principales para ser productivo.
- Como usuario, quiero una interfaz intuitiva para no perder tiempo aprendiendo.
- Como usuario, quiero que mis datos se guarden automáticamente para no perder trabajo.

## 📱 Usuario Móvil
- Como usuario móvil, quiero acceder a todas las funciones desde mi dispositivo.
- Como usuario móvil, quiero una experiencia táctil optimizada para usar el sistema cómodamente.

## 🔐 Gestión de Acceso
- Como sistema, debo autenticar usuarios de forma segura para proteger los datos.
- Como sistema, debo autorizar acciones según roles para mantener la integridad.

## 📊 Criterios de Aceptación
- [ ] Sistema responde en menos de 2 segundos
- [ ] Interfaz funciona correctamente en móviles
- [ ] Datos se sincronizan en tiempo real
- [ ] Usuarios pueden recuperar sesión automáticamente
- [ ] Sistema maneja errores de conexión graciosamente

## 🧪 Casos de Prueba
### Flujo Principal
1. Usuario accede al sistema
2. Autenticación exitosa
3. Dashboard principal se carga
4. Usuario puede navegar entre secciones
5. Datos se guardan automáticamente

### Flujo de Error
1. Usuario intenta acceder sin permisos
2. Sistema redirige a login
3. Mensaje de error claro
4. Usuario puede intentar nuevamente
"""
        
        self._write_file("USER_STORIES.md", user_stories_content)
        
    def generate_api_docs(self):
        """Genera la documentación de la API"""
        api_content = f"""# API Documentation: {self.project_name}

## 🌐 Base URL
```
https://your-project.supabase.co
```

## 🔑 Autenticación
Todos los endpoints requieren autenticación JWT en el header:
```
Authorization: Bearer <jwt_token>
```

## 📊 Endpoints Principales

### 👤 Usuarios
#### GET /users
Obtiene lista de usuarios
```json
{{
  "users": [
    {{
      "id": "uuid",
      "email": "user@example.com",
      "name": "Usuario",
      "role": "admin",
      "created_at": "2024-01-01T00:00:00Z"
    }}
  ]
}}
```

#### POST /users
Crea un nuevo usuario
```json
{{
  "email": "user@example.com",
  "password": "secure_password",
  "name": "Usuario",
  "role": "user"
}}
```

### 📝 Datos Principales
#### GET /{self.project_name.lower().replace(' ', '_')}
Obtiene los datos principales del sistema
```json
{{
  "data": [
    {{
      "id": "uuid",
      "title": "Título",
      "description": "Descripción",
      "status": "active",
      "created_at": "2024-01-01T00:00:00Z"
    }}
  ],
  "total": 100,
  "page": 1,
  "limit": 20
}}
```

#### POST /{self.project_name.lower().replace(' ', '_')}
Crea un nuevo registro
```json
{{
  "title": "Nuevo título",
  "description": "Nueva descripción",
  "status": "active"
}}
```

#### PUT /{self.project_name.lower().replace(' ', '_')}/:id
Actualiza un registro existente
```json
{{
  "title": "Título actualizado",
  "description": "Descripción actualizada"
}}
```

#### DELETE /{self.project_name.lower().replace(' ', '_')}/:id
Elimina un registro

### 📊 Reportes
#### GET /reports/summary
Obtiene resumen general
```json
{{
  "total_users": 150,
  "active_sessions": 25,
  "total_data": 1000,
  "growth_rate": 15.5
}}
```

#### GET /reports/export
Exporta datos en formato CSV
```
Content-Type: text/csv
Content-Disposition: attachment; filename="report.csv"
```

## 🔧 Edge Functions

### notify-user
Notifica a usuarios sobre cambios importantes
```javascript
// Supabase Edge Function
export default async function handler(req) {{
  const {{ email, message }} = await req.json()
  
  // Lógica de notificación
  return new Response(JSON.stringify({{ success: true }}))
}}
```

## 📱 Webhooks
### user-created
Se ejecuta cuando se crea un nuevo usuario
```json
{{
  "event": "user.created",
  "data": {{
    "user_id": "uuid",
    "email": "user@example.com"
  }}
}}
```

## 🚨 Códigos de Error
- `400` - Bad Request: Datos inválidos
- `401` - Unauthorized: Token inválido o expirado
- `403` - Forbidden: Sin permisos para la acción
- `404` - Not Found: Recurso no encontrado
- `500` - Internal Server Error: Error del servidor

## 📝 Rate Limiting
- 100 requests por minuto por IP
- 1000 requests por hora por usuario autenticado
"""
        
        self._write_file("API_DOCS.md", api_content)
        
    def generate_deployment_guide(self):
        """Genera la guía de despliegue"""
        deployment_content = f"""# Deployment Guide: {self.project_name}

## 🚀 Despliegue Completo

### 📋 Prerrequisitos
- Cuenta en [Vercel](https://vercel.com)
- Cuenta en [Supabase](https://supabase.com)
- GitHub repository configurado
- Node.js 18+ instalado

### 1. 🎨 Frontend (Vercel)

#### Configuración Automática
1. Ir a [Vercel Dashboard](https://vercel.com/dashboard)
2. Click **"New Project"**
3. Importar desde GitHub: `outputs/{self.project_name}/frontend`
4. Configurar variables de entorno:
   ```
   VITE_SUPABASE_URL=your_supabase_url
   VITE_SUPABASE_ANON_KEY=your_supabase_anon_key
   ```
5. Click **"Deploy"**

#### Configuración Manual
```bash
cd outputs/{self.project_name}/frontend
npm install
npm run build
vercel --prod
```

### 2. 🗄️ Backend (Supabase)

#### Crear Proyecto
1. Ir a [Supabase Dashboard](https://app.supabase.com)
2. Click **"New Project"**
3. Configurar:
   - **Name**: {self.project_name}
   - **Database Password**: Generar contraseña segura
   - **Region**: Seleccionar más cercana

#### Configurar Base de Datos
1. Ir a **"SQL Editor"**
2. Ejecutar script de inicialización:
```sql
-- Crear tablas principales
CREATE TABLE users (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  email TEXT UNIQUE NOT NULL,
  name TEXT NOT NULL,
  role TEXT DEFAULT 'user',
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE TABLE {self.project_name.lower().replace(' ', '_')} (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  title TEXT NOT NULL,
  description TEXT,
  status TEXT DEFAULT 'active',
  user_id UUID REFERENCES users(id),
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Configurar RLS (Row Level Security)
ALTER TABLE users ENABLE ROW LEVEL SECURITY;
ALTER TABLE {self.project_name.lower().replace(' ', '_')} ENABLE ROW LEVEL SECURITY;

-- Políticas de seguridad
CREATE POLICY "Users can view own data" ON users
  FOR SELECT USING (auth.uid() = id);

CREATE POLICY "Users can view own records" ON {self.project_name.lower().replace(' ', '_')}
  FOR SELECT USING (auth.uid() = user_id);
```

#### Configurar Edge Functions
1. Ir a **"Edge Functions"**
2. Crear función `notify-user`:
```bash
supabase functions deploy notify-user --project-ref your-project-ref
```

### 3. 🔐 Variables de Entorno

#### Frontend (.env.local)
```env
VITE_SUPABASE_URL=https://your-project.supabase.co
VITE_SUPABASE_ANON_KEY=your_anon_key
VITE_APP_NAME={self.project_name}
VITE_APP_VERSION=1.0.0
```

#### Backend (Supabase Dashboard → Settings → API)
```env
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_SERVICE_ROLE_KEY=your_service_role_key
SUPABASE_ANON_KEY=your_anon_key
```

### 4. 🌐 Dominio Personalizado

#### Vercel
1. Ir a **"Domains"** en el proyecto
2. Agregar dominio: `{self.project_name.lower().replace(' ', '')}.com`
3. Configurar DNS:
   ```
   A     @     76.76.19.19
   CNAME www   cname.vercel-dns.com
   ```

### 5. 📊 Monitoreo

#### Vercel Analytics
- Activar en **"Analytics"** tab
- Configurar eventos personalizados

#### Supabase Monitoring
- Revisar **"Logs"** regularmente
- Configurar alertas en **"Alerts"**

### 6. 🔄 CI/CD

#### GitHub Actions
Crear `.github/workflows/deploy.yml`:
```yaml
name: Deploy
on:
  push:
    branches: [main]
jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Deploy to Vercel
        uses: amondnet/vercel-action@v20
        with:
          vercel-token: ${{{{ secrets.VERCEL_TOKEN }}}}
          vercel-org-id: ${{{{ secrets.VERCEL_ORG_ID }}}}
          vercel-project-id: ${{{{ secrets.VERCEL_PROJECT_ID }}}}
```

### 7. ✅ Verificación Post-Despliegue

#### Checklist
- [ ] Frontend carga correctamente
- [ ] Autenticación funciona
- [ ] Base de datos conecta
- [ ] API responde correctamente
- [ ] Mobile responsive
- [ ] SSL certificado activo
- [ ] Analytics funcionando

#### URLs de Verificación
- Frontend: https://{self.project_name.lower().replace(' ', '')}-jaosoft.vercel.app
- Supabase Dashboard: https://app.supabase.com/project/your-project
- API Health: https://your-project.supabase.co/rest/v1/

## 🆘 Troubleshooting

### Error: "Invalid API Key"
- Verificar variables de entorno
- Regenerar keys en Supabase

### Error: "Database Connection Failed"
- Verificar URL de Supabase
- Revisar políticas RLS

### Error: "Build Failed"
- Verificar dependencias en package.json
- Revisar logs en Vercel
"""
        
        self._write_file("DEPLOYMENT.md", deployment_content)
        
    def generate_user_manual(self):
        """Genera el manual de usuario"""
        manual_content = f"""# Manual de Usuario: {self.project_name}

## 🎯 Bienvenido
Este manual te guiará paso a paso para usar {self.project_name} de manera efectiva.

## 🚀 Primeros Pasos

### Acceder al Sistema
1. Abre tu navegador web
2. Ve a: https://{self.project_name.lower().replace(' ', '')}-jaosoft.vercel.app
3. Haz clic en **"Iniciar Sesión"**

### Crear Cuenta
1. Click **"Registrarse"**
2. Completa el formulario:
   - Email válido
   - Contraseña segura (mínimo 8 caracteres)
   - Nombre completo
3. Click **"Crear Cuenta"**
4. Verifica tu email

## 🏠 Dashboard Principal

### Navegación
- **🏠 Dashboard**: Vista general del sistema
- **📊 Datos**: Gestión de información principal
- **👤 Perfil**: Configuración personal
- **⚙️ Configuración**: Ajustes del sistema

### Widgets Principales
- **Resumen**: Estadísticas generales
- **Actividad Reciente**: Últimas acciones
- **Notificaciones**: Alertas importantes
- **Accesos Rápidos**: Enlaces frecuentes

## 📝 Gestión de Datos

### Crear Nuevo Registro
1. Ve a **"Datos"** en el menú
2. Click **"Nuevo"** (botón verde)
3. Completa el formulario:
   - Título (requerido)
   - Descripción
   - Estado
4. Click **"Guardar"**

### Editar Registro Existente
1. En la lista de datos, click en el registro
2. Click **"Editar"** (ícono de lápiz)
3. Modifica los campos necesarios
4. Click **"Actualizar"**

### Eliminar Registro
1. Selecciona el registro
2. Click **"Eliminar"** (ícono de papelera)
3. Confirma la acción

### Filtros y Búsqueda
- **Búsqueda**: Usa el campo de búsqueda superior
- **Filtros**: Click en "Filtros" para opciones avanzadas
- **Ordenar**: Click en encabezados de columnas

## 👤 Gestión de Perfil

### Información Personal
1. Ve a **"Perfil"**
2. Edita:
   - Nombre
   - Email
   - Foto de perfil
3. Click **"Guardar Cambios"**

### Cambiar Contraseña
1. En **"Perfil"**, click **"Seguridad"**
2. Ingresa:
   - Contraseña actual
   - Nueva contraseña
   - Confirmar nueva contraseña
3. Click **"Actualizar Contraseña"**

## 📱 Uso en Móvil

### Aplicación Web
- Accede desde cualquier navegador móvil
- La interfaz se adapta automáticamente
- Usa gestos táctiles para navegar

### Funciones Táctiles
- **Deslizar**: Para navegar entre secciones
- **Tocar y mantener**: Para opciones contextuales
- **Pellizcar**: Para zoom (en gráficos)

## 🔔 Notificaciones

### Tipos de Notificaciones
- **Sistema**: Actualizaciones y mantenimiento
- **Actividad**: Acciones de otros usuarios
- **Recordatorios**: Tareas pendientes

### Configurar Notificaciones
1. Ve a **"Configuración"**
2. Click **"Notificaciones"**
3. Selecciona qué notificaciones recibir
4. Elige el método (email, push, in-app)

## 📊 Reportes y Exportación

### Ver Reportes
1. Ve a **"Dashboard"**
2. Scroll hasta **"Reportes"**
3. Selecciona período y tipo
4. Click **"Generar Reporte"**

### Exportar Datos
1. En cualquier lista, click **"Exportar"**
2. Selecciona formato:
   - **CSV**: Para Excel
   - **PDF**: Para impresión
   - **JSON**: Para desarrolladores
3. Click **"Descargar"**

## 🆘 Solución de Problemas

### No Puedo Iniciar Sesión
- Verifica email y contraseña
- Click **"¿Olvidaste tu contraseña?"**
- Revisa tu carpeta de spam

### La Página No Carga
- Verifica tu conexión a internet
- Actualiza la página (F5)
- Limpia caché del navegador

### Datos No Se Guardan
- Verifica conexión a internet
- Intenta guardar nuevamente
- Contacta soporte si persiste

### Error en Móvil
- Actualiza el navegador
- Usa modo horizontal para tablas
- Verifica espacio de almacenamiento

## 📞 Soporte Técnico

### Contacto
- **Email**: soporte@{self.project_name.lower().replace(' ', '')}.com
- **WhatsApp**: +57 300 123 4567
- **Horario**: Lunes a Viernes 8AM - 6PM

### Recursos Adicionales
- **FAQ**: Preguntas frecuentes
- **Video Tutoriales**: Canal de YouTube
- **Documentación Técnica**: Para desarrolladores

## 🔒 Seguridad

### Mejores Prácticas
- Usa contraseñas únicas y seguras
- No compartas tus credenciales
- Cierra sesión en computadoras públicas
- Mantén tu navegador actualizado

### Privacidad
- Tus datos están encriptados
- Solo tú puedes ver tu información
- Cumplimos con normativas de privacidad
- Puedes solicitar eliminación de datos

---

**Última actualización**: {self.created_at}
**Versión del manual**: 1.0.0
"""
        
        self._write_file("USER_MANUAL.md", manual_content)
        
    def generate_technical_docs(self):
        """Genera documentación técnica adicional"""
        tech_content = f"""# Documentación Técnica: {self.project_name}

## 🏗️ Arquitectura del Sistema

### Frontend (Vue.js 3)
```
src/
├── components/          # Componentes reutilizables
│   ├── ui/             # Componentes de UI base
│   └── forms/          # Formularios específicos
├── views/              # Páginas principales
├── stores/             # Gestión de estado (Pinia)
├── services/           # Servicios de API
├── router/             # Configuración de rutas
└── assets/             # Recursos estáticos
```

### Backend (Supabase)
```
supabase/
├── migrations/         # Scripts de base de datos
├── functions/          # Edge Functions
├── policies/           # Row Level Security
└── seeds/             # Datos iniciales
```

## 🔧 Configuración de Desarrollo

### Requisitos
- Node.js 18+
- npm o yarn
- Git
- Cuenta Supabase

### Instalación
```bash
# Clonar repositorio
git clone <repository-url>
cd {self.project_name}

# Instalar dependencias
npm install

# Configurar variables de entorno
cp .env.example .env.local
# Editar .env.local con tus valores

# Iniciar desarrollo
npm run dev
```

### Scripts Disponibles
```json
{{
  "dev": "vite",
  "build": "vite build",
  "preview": "vite preview",
  "test": "vitest",
  "lint": "eslint src --ext .vue,.js,.ts",
  "format": "prettier --write src"
}}
```

## 🗄️ Base de Datos

### Esquema Principal
```sql
-- Usuarios
CREATE TABLE users (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  email TEXT UNIQUE NOT NULL,
  name TEXT NOT NULL,
  role TEXT DEFAULT 'user',
  avatar_url TEXT,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Datos principales del sistema
CREATE TABLE {self.project_name.lower().replace(' ', '_')} (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  title TEXT NOT NULL,
  description TEXT,
  status TEXT DEFAULT 'active',
  metadata JSONB,
  user_id UUID REFERENCES users(id),
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Índices para rendimiento
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_data_user_id ON {self.project_name.lower().replace(' ', '_')}(user_id);
CREATE INDEX idx_data_status ON {self.project_name.lower().replace(' ', '_')}(status);
```

### Políticas de Seguridad (RLS)
```sql
-- Usuarios pueden ver solo su propia información
CREATE POLICY "Users can view own profile" ON users
  FOR SELECT USING (auth.uid() = id);

-- Usuarios pueden editar solo su perfil
CREATE POLICY "Users can update own profile" ON users
  FOR UPDATE USING (auth.uid() = id);

-- Datos son privados por usuario
CREATE POLICY "Users can view own data" ON {self.project_name.lower().replace(' ', '_')}
  FOR SELECT USING (auth.uid() = user_id);

CREATE POLICY "Users can insert own data" ON {self.project_name.lower().replace(' ', '_')}
  FOR INSERT WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Users can update own data" ON {self.project_name.lower().replace(' ', '_')}
  FOR UPDATE USING (auth.uid() = user_id);

CREATE POLICY "Users can delete own data" ON {self.project_name.lower().replace(' ', '_')}
  FOR DELETE USING (auth.uid() = user_id);
```

## 🔐 Autenticación y Autorización

### Flujo de Autenticación
1. Usuario ingresa credenciales
2. Supabase valida y retorna JWT
3. Token se almacena en localStorage
4. Todas las requests incluyen token
5. Supabase valida token automáticamente

### Roles y Permisos
```javascript
// Roles disponibles
const ROLES = {{
  ADMIN: 'admin',
  USER: 'user',
  VIEWER: 'viewer'
}};

// Middleware de autorización
function requireRole(role) {{
  return async (to, from, next) => {{
    const user = await supabase.auth.getUser();
    if (user.data.user?.user_metadata?.role !== role) {{
      next('/unauthorized');
    }} else {{
      next();
    }}
  }};
}}
```

## 📡 API y Servicios

### Cliente Supabase
```javascript
import {{ createClient }} from '@supabase/supabase-js';

const supabaseUrl = import.meta.env.VITE_SUPABASE_URL;
const supabaseKey = import.meta.env.VITE_SUPABASE_ANON_KEY;

export const supabase = createClient(supabaseUrl, supabaseKey);
```

### Servicios Principales
```javascript
// Servicio de autenticación
export const authService = {{
  async signUp(email, password, name) {{
    const {{ data, error }} = await supabase.auth.signUp({{
      email,
      password,
      options: {{ data: {{ name }} }}
    }});
    return {{ data, error }};
  }},
  
  async signIn(email, password) {{
    const {{ data, error }} = await supabase.auth.signInWithPassword({{
      email,
      password
    }});
    return {{ data, error }};
  }},
  
  async signOut() {{
    const {{ error }} = await supabase.auth.signOut();
    return {{ error }};
  }}
}};

// Servicio de datos
export const dataService = {{
  async getAll(userId) {{
    const {{ data, error }} = await supabase
      .from('{self.project_name.lower().replace(' ', '_')}')
      .select('*')
      .eq('user_id', userId)
      .order('created_at', {{ ascending: false }});
    return {{ data, error }};
  }},
  
  async create(item) {{
    const {{ data, error }} = await supabase
      .from('{self.project_name.lower().replace(' ', '_')}')
      .insert([item])
      .select();
    return {{ data, error }};
  }},
  
  async update(id, updates) {{
    const {{ data, error }} = await supabase
      .from('{self.project_name.lower().replace(' ', '_')}')
      .update(updates)
      .eq('id', id)
      .select();
    return {{ data, error }};
  }},
  
  async delete(id) {{
    const {{ error }} = await supabase
      .from('{self.project_name.lower().replace(' ', '_')}')
      .delete()
      .eq('id', id);
    return {{ error }};
  }}
}};
```

## 🎨 UI/UX Guidelines

### Sistema de Diseño
- **Colores**: Paleta consistente con Tailwind CSS
- **Tipografía**: Inter font family
- **Espaciado**: Sistema de 8px (0.5rem)
- **Componentes**: Reutilizables y accesibles

### Responsive Design
```css
/* Breakpoints */
sm: 640px   /* Móvil grande */
md: 768px   /* Tablet */
lg: 1024px  /* Desktop pequeño */
xl: 1280px  /* Desktop */
2xl: 1536px /* Desktop grande */
```

### Accesibilidad
- Contraste mínimo 4.5:1
- Navegación por teclado
- Textos alternativos en imágenes
- ARIA labels en componentes

## 🧪 Testing

### Unit Tests (Vitest)
```javascript
import {{ describe, it, expect }} from 'vitest';
import {{ mount }} from '@vue/test-utils';
import MyComponent from './MyComponent.vue';

describe('MyComponent', () => {{
  it('renders correctly', () => {{
    const wrapper = mount(MyComponent);
    expect(wrapper.exists()).toBe(true);
  }});
}});
```

### E2E Tests (Playwright)
```javascript
import {{ test, expect }} from '@playwright/test';

test('user can login', async ({{ page }}) => {{
  await page.goto('/login');
  await page.fill('[data-testid="email"]', 'user@example.com');
  await page.fill('[data-testid="password"]', 'password');
  await page.click('[data-testid="submit"]');
  await expect(page).toHaveURL('/dashboard');
}});
```

## 📊 Performance

### Optimizaciones Frontend
- Lazy loading de componentes
- Code splitting por rutas
- Imágenes optimizadas
- Caching de API responses

### Métricas Objetivo
- **First Contentful Paint**: < 1.5s
- **Largest Contentful Paint**: < 2.5s
- **Cumulative Layout Shift**: < 0.1
- **First Input Delay**: < 100ms

## 🔄 CI/CD

### GitHub Actions
```yaml
name: CI/CD Pipeline
on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-node@v3
        with:
          node-version: '18'
      - run: npm ci
      - run: npm run test
      - run: npm run lint
      
  deploy:
    needs: test
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    steps:
      - uses: actions/checkout@v3
      - name: Deploy to Vercel
        uses: amondnet/vercel-action@v20
        with:
          vercel-token: ${{{{ secrets.VERCEL_TOKEN }}}}
          vercel-org-id: ${{{{ secrets.VERCEL_ORG_ID }}}}
          vercel-project-id: ${{{{ secrets.VERCEL_PROJECT_ID }}}}
```

## 📚 Recursos Adicionales

### Documentación
- [Vue.js 3 Docs](https://vuejs.org/)
- [Supabase Docs](https://supabase.com/docs)
- [Tailwind CSS](https://tailwindcss.com/)
- [Vite](https://vitejs.dev/)

### Herramientas de Desarrollo
- **Vue DevTools**: Extensión de navegador
- **Supabase Dashboard**: Panel de administración
- **Vercel Dashboard**: Monitoreo de despliegues
- **GitHub**: Control de versiones

---

**Generado automáticamente**: {self.created_at}
**Versión**: 1.0.0
"""
        
        self._write_file("TECHNICAL_DOCS.md", tech_content)
        
    def _write_file(self, filename, content):
        """Escribe un archivo con el contenido dado"""
        file_path = self.output_dir / filename
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"✅ {filename} generado")
        
    def generate_all(self):
        """Genera toda la documentación"""
        print(f"🚀 Generando documentación para: {self.project_name}")
        print("=" * 50)
        
        self.ensure_output_dir()
        self.generate_prd()
        self.generate_user_stories()
        self.generate_api_docs()
        self.generate_deployment_guide()
        self.generate_user_manual()
        self.generate_technical_docs()
        
        print("=" * 50)
        print(f"🎉 Documentación completa generada en: {self.output_dir}")
        print("\n📁 Archivos creados:")
        for file in self.output_dir.glob("*.md"):
            print(f"   - {file.name}")


def main():
    """Función principal del script"""
    parser = argparse.ArgumentParser(
        description="Generador de Documentación Técnica - JaoSoft Agency",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos de uso:
  python generate_docs.py "Mi Proyecto" --type "Sistema de Reservas"
  python generate_docs.py "App Móvil" --features "login,chat,notificaciones"
  python generate_docs.py "E-commerce" --type "Tienda Online" --features "productos,carrito,pagos"
        """
    )
    
    parser.add_argument(
        "project_name",
        help="Nombre del proyecto"
    )
    
    parser.add_argument(
        "--type", "-t",
        default="Sistema Web",
        help="Tipo de proyecto (default: Sistema Web)"
    )
    
    parser.add_argument(
        "--features", "-f",
        nargs="+",
        default=[],
        help="Lista de funcionalidades del proyecto"
    )
    
    parser.add_argument(
        "--version", "-v",
        action="version",
        version="generate_docs.py 1.0.0"
    )
    
    args = parser.parse_args()
    
    # Crear generador y ejecutar
    generator = DocumentationGenerator(
        project_name=args.project_name,
        project_type=args.type,
        features=args.features
    )
    
    try:
        generator.generate_all()
    except Exception as e:
        print(f"❌ Error generando documentación: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
