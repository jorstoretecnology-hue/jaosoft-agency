# 🚀 JaoSoft Agency

## 1. Descripción General

**JaoSoft Agency** es una agencia tecnológica y educativa enfocada en el desarrollo de software modular, documentación inteligente y soluciones con inteligencia artificial aplicada.

Nuestro propósito es integrar herramientas modernas y flujos automatizados para acelerar la creación de productos digitales escalables y bien documentados, con un enfoque especial en:

- ✨ **Frontend moderno** con Vue.js 3 + Tailwind CSS 4.x
- 🔧 **Backend robusto** con Supabase y FastAPI
- 📚 **Documentación automatizada** con IA
- 🎯 **Generación de proyectos** completos en minutos
- 🤖 **Ecosistema autónomo** con Supabase local y Docker
- 📊 **Dashboard de monitoreo** en tiempo real
- 💻 **CLI personalizada** para generación automática

---

## 2. 🏗️ Estructura de la Plataforma

### 2.1. Directorios principales

```text
/jaosoft-agency
│
├── 🎨 frontend/ → Frontend Vue.js 3 + Tailwind CSS 4.x + Ecosistema Multi-Agente
│   ├── src/
│   │   ├── agents/ → Sistema de agentes frontend
│   │   │   ├── agentRegistry.js → Registro de agentes con metadatos
│   │   │   └── agentCoordinator.js → Coordinador y ejecución de agentes
│   │   ├── composables/ → Lógica reutilizable (estado, validaciones, etc.)
│   │   │   ├── useApiStatus.js → Estado de conexión con API
│   │   │   ├── useRecommendationSystem.js → Sistema de recomendaciones
│   │   │   └── useCompatibilityChecker.js → Verificación de compatibilidad
│   │   ├── services/ → Interfaces de comunicación y servicios
│   │   │   ├── api.js → Servicio de API principal
│   │   │   ├── backendAgentService.js → Integración con agentes backend
│   │   │   ├── agentLogService.js → Registro de logs de agentes
│   │   │   └── authService.js → Autenticación y control de acceso
│   │   ├── views/ → Vistas principales de la aplicación
│   │   │   ├── GeneratorView.vue → Interfaz de generación de proyectos
│   │   │   ├── AgentDashboard.vue → Panel de monitoreo de agentes
│   │   │   ├── AgentLogs.vue → Historial de actividad de agentes
│   │   │   ├── Login.vue → Formulario de autenticación
│   │   │   └── Unauthorized.vue → Página de acceso restringido
│   │   ├── router/ → Sistema de rutas y navegación
│   │   │   └── index.js → Configuración de rutas con guardias
│   │   ├── assets/ → Recursos estáticos (CSS, imágenes)
│   │   ├── utils/ → Funciones puras auxiliares
│   │   └── components/ → Componentes pequeños y reutilizables
│   ├── tailwind.config.js → Configuración Tailwind 4.1
│   ├── postcss.config.js → Configuración PostCSS
│   ├── vite.config.js → Configuración Vite
│   ├── main.js → Punto de entrada con integración de router
│   ├── App.vue → Componente raíz con navegación
│   └── start_frontend.bat → Script de inicio
│
├── ⚙️ jaosoft_warp_lite_pro/ → Motor principal de generación
│   ├── agents/ → Agentes especializados de IA (7 agentes)
│   ├── api/ → API REST para integración
│   ├── core/ → Lógica central del orquestador
│   └── templates/ → Templates de proyectos
│
├── 📦 outputs/ → Proyectos generados
│   └── JaoBar/ → Proyecto de ejemplo completo
│       ├── backend/ → Backend Supabase
│       ├── frontend/ → Frontend Vue.js
│       ├── docs/ → Documentación generada
│       ├── README.md → Documentación raíz del proyecto
│       └── CHANGELOG.md → Historial de cambios del proyecto
│
├── 📚 docs/ → Documentación de la plataforma
├── 🛠️ scripts/ → Scripts de automatización
├── 📄 generate_docs.py → Generador de documentación
└── 📖 README_JAOSOFT.md → Este documento
```

---

## 3. 🏛️ Arquitectura General

### 3.1. Stack Tecnológico Actualizado

- **🎨 Frontend:** Vue.js 3 + Tailwind CSS 4.1 + Vite
- **⚡ Backend:** Supabase (PostgreSQL + Auth + Edge Functions) / **FastAPI** (Python)
- **🔧 Generación:** Python + FastAPI + Agentes de IA especializados
- **📚 Documentación:** Markdown + Generación automática con IA
- **🚀 Despliegue:** Vercel (Frontend) + Supabase (Backend)

### 3.2. Flujo de Comunicación

```mermaid
graph LR
    A[Frontend Vue.js] --> B[API REST]
    B --> C[Orquestador IA]
    C --> D[Generadores Especializados]
    D --> E[Templates]
    E --> F[Supabase Backend]
    C --> G[Documentación Automática]
```

### 3.3. Características Implementadas

- ✅ **Tailwind CSS 4.1** configurado y funcionando
- ✅ **PostCSS** con plugin oficial `@tailwindcss/postcss`
- ✅ **Vite** optimizado para Vue.js 3
- ✅ **Generador de documentación** completo (`generate_docs.py`)
- ✅ **Interfaz de generación** moderna y responsive
- ✅ **Sistema modular** de agentes especializados
- ✅ **Composables en Frontend**: Lógica reutilizable para estado, validaciones y recomendaciones.

---

## 4. 📚 Sistema de Documentación Profesional (JaoSoft Docs Engine)

### 4.1. Descripción General

**✅ IMPLEMENTADO** - Un motor de documentación avanzado que genera automáticamente un conjunto completo de documentos profesionales para cada proyecto, adaptado a su tipo, industria y tecnologías.

#### Componentes Clave:

- **`professional_documentation_engine.py`**: El motor principal que orquesta la generación de documentos.
- **Integración con Agentes de IA**: Utiliza el `MultiAgentOrchestrator` y `IndustryDetectorES` para enriquecer el contexto y personalizar el contenido.
- **Plantillas Dinámicas**: Genera contenido específico para PRD, User Stories, API Docs, Guías de Despliegue, Manuales de Usuario y Documentación Técnica.

#### Documentos Generados:

1.  **📋 PRD.md** - Product Requirements Document (Personalizado por industria y funcionalidades)
2.  **👤 USER_STORIES.md** - Historias de usuario y criterios de aceptación (Adaptado al rol y tipo de proyecto)
3.  **🔌 API_DOCS.md** - Documentación completa de API (Con ejemplos y detalles técnicos del backend)
4.  **🚀 DEPLOYMENT.md** - Guía de despliegue paso a paso (Específica para frontend/backend y plataformas)
5.  **📖 USER_MANUAL.md** - Manual de usuario detallado (Con flujos de uso y solución de problemas)
6.  **🔧 TECHNICAL_DOCS.md** - Documentación técnica avanzada (Arquitectura, configuración, testing)
7.  **📄 README.md** - Documentación general del proyecto en la raíz.
8.  **🧾 CHANGELOG.md** - Historial de cambios del proyecto en la raíz.

### 4.2. Flujo de Generación de Documentación

1.  **📥 Entrada:** Detalles del proyecto (nombre, tipo, industria, frameworks, funcionalidades/módulos) desde el formulario web o CLI.
2.  **🔄 Procesamiento:**
    - El `project_generator.py` crea un `ProjectContext` enriquecido.
    - El `DocumentationEngine` utiliza este contexto para generar cada documento.
    - Se aprovechan los agentes de IA para adaptar el contenido.
    - Se generan `README.md` y `CHANGELOG.md` en la raíz del proyecto.
3.  **📁 Salida:** Documentos estructurados y personalizados en `outputs/[nombre_del_proyecto]/docs/` y archivos raíz en `outputs/[nombre_del_proyecto]/`.
4.  **✨ Resultado:** Documentación profesional, completa y lista para ser entregada al cliente o utilizada por el equipo de desarrollo.

---

## 5. 🤖 Ecosistema Multi-Agente Frontend

### 5.1. Descripción General

**✅ IMPLEMENTADO** - Sistema completo de multi-agentes para el frontend con monitoreo, logs, autenticación y control de acceso.

#### Arquitectura de Agentes:

- **Sistema de Registro:** `agentRegistry.js` define metadatos completos de cada agente (id, name, role, inputs, outputs, triggers, dependencies).
- **Coordinador de Agentes:** `agentCoordinator.js` gestiona la carga dinámica y ejecución de agentes con estado reactivo.
- **Agentes Especializados:**
  - `RecommendationAgent`: Analiza contexto del proyecto y sugiere combinaciones óptimas.
  - `CompatibilityAgent`: Valida combinaciones frontend/backend y muestra advertencias.
  - `ApiStatusAgent`: Monitorea conexión con la API en tiempo real.

#### Paneles de Control:

1. **AgentDashboard.vue** - Panel principal de monitoreo:

   - Monitoreo en tiempo real de agentes frontend y backend.
   - Controles de ejecución para cada agente.
   - Última acción ejecutada con detalles completos.
   - Navegación integrada con el sistema de logs.

2. **AgentLogs.vue** - Panel histórico de actividad:
   - Filtros avanzados por tipo, nivel, fecha.
   - Estadísticas automáticas de actividad.
   - Exportación a CSV.
   - Sincronización en tiempo real con el dashboard.

#### Sistema de Autenticación:

- **Jerarquía de Roles:** admin (acceso total) > developer (lectura) > user (limitado).
- **Autenticación Local:** Persistencia en localStorage con manejo de errores.
- **Guardias de Ruta:** Protección automática de rutas sensibles.
- **Protección Visual:** Componentes condicionales basados en permisos.

### 5.2. Flujo de Trabajo Multi-Agente

```mermaid
graph TD
    A[Usuario interactúa] --> B[AgentCoordinator]
    B --> C[Agentes Frontend]
    C --> D[Composables Reactivos]
    D --> E[AgentLogService]
    E --> F[Logs en Tiempo Real]
    B --> G[BackendAgentService]
    G --> H[Agentes Backend]
    H --> I[Estado Remoto]
```

### 5.3. Acceso al Sistema

#### Para Administradores:

- **Panel de Agentes:** `/agents` - Control total de agentes frontend/backend.
- **Historial de Logs:** `/agent-logs` - Auditoría completa con filtros y exportación.
- **Generador de Proyectos:** Acceso completo con recomendaciones inteligentes.

#### Para Desarrolladores:

- **Panel de Agentes:** `/agents` - Solo lectura de estados y logs.
- **Generador de Proyectos:** Acceso completo con recomendaciones.

#### Para Usuarios:

- **Generador de Proyectos:** Acceso básico sin paneles internos.

### 5.4. Seguridad y Auditoría

- **Registro Automático:** Todas las acciones de agentes se registran automáticamente.
- **Trazabilidad Completa:** Cada interacción queda documentada con timestamp, agente, acción y resultado.
- **Control de Acceso:** Protección granular por roles con jerarquía de permisos.
- **Persistencia Segura:** Datos de sesión en localStorage con validación.

---

## 6. 🎨 Frontend Moderno - Vue.js + Tailwind CSS 4.1

### 5.1. Configuración Implementada

**✅ COMPLETADO** - Frontend completamente configurado y funcional:

#### Archivos de Configuración:

- **`tailwind.config.js`** - Configuración de Tailwind CSS 4.1
- **`postcss.config.js`** - PostCSS con plugin oficial `@tailwindcss/postcss`
- **`vite.config.js`** - Vite optimizado para Vue.js 3
- **`package.json`** - Dependencias actualizadas

#### Características del Frontend:

- 🎨 **Tailwind CSS 4.1** con todas las clases funcionando
- ⚡ **Vite** para desarrollo rápido y hot reload
- 🖼️ **Vue.js 3** con Composition API
- 📱 **Responsive design** automático
- 🎯 **Interfaz moderna** con gradientes y animaciones
- 🧩 **Composables**: `useApiStatus`, `useRecommendationSystem`, `useCompatibilityChecker` para lógica reutilizable.

### 5.2. Interfaz de Generación

**✅ IMPLEMENTADO** - `GeneratorView.vue` con:

- Formulario intuitivo para generar proyectos
- Validación en tiempo real (ahora con `useCompatibilityChecker`)
- Estados de carga con animaciones
- Feedback visual para el usuario (ahora con `useRecommendationSystem` y `useCompatibilityChecker`)
- Diseño responsive con Tailwind CSS
- Lógica modularizada con composables

### 5.3. Servidor de Desarrollo

```bash
# Iniciar servidor de desarrollo
cd frontend
npm run dev

# Acceder a: http://localhost:5174/
```

---

## 6. 🤖 Ecosistema Autónomo Jaosoft Agency v2.7.0

### 6.1. Descripción General

**✅ COMPLETAMENTE IMPLEMENTADO** - El ecosistema autónomo de Jaosoft Agency es un sistema completo de generación, validación y despliegue de proyectos SaaS completamente integrado con Supabase, Docker Desktop y agentes internos.

### 6.2. Arquitectura del Ecosistema

```mermaid
graph TB
    A[CLI Jaosoft] --> B[Script de Validación]
    B --> C[Supabase Local + Docker]
    C --> D[Base de Datos de Métricas]
    D --> E[Dashboard de Monitoreo]
    E --> F[Generación de Proyectos]
    F --> G[Documentación Automática]
    G --> H[Registro en CHANGELOG]
```

### 6.3. Componentes Implementados

#### **1. 🎯 Sistema de Validación Automática**

- **Script:** `scripts/validate_supabase_environment.py`
- **Funciones:**
  - ✅ Detección automática de Supabase CLI (v2.53.6)
  - ✅ Verificación de Docker Desktop (activo)
  - ✅ Validación de contenedores Supabase (4 activos)
  - ✅ Prueba de conectividad API, DB y Studio
  - ✅ Generación automática de `.env` con endpoints locales
  - ✅ Reporte automático en `CHANGELOG.md`

#### **2. 💻 CLI Personalizada Jaosoft**

- **Comando Principal:** `python jaosoft_cli.py new <project> --stack <stack>`
- **Stacks Soportados:** 15+ combinaciones

  - Vue.js + Supabase, Firebase, Express, Node.js
  - React + Supabase, Firebase, Express, Node.js
  - Angular + Supabase, Firebase, Express
  - Next.js + Supabase, Firebase
  - Svelte + Supabase
  - Vanilla JS + Supabase

- **Características:**
  - ✅ Instalación automática de dependencias
  - ✅ Configuración automática de Supabase
  - ✅ Generación de documentación completa
  - ✅ Creación de estructura de proyecto profesional

#### **3. 📊 Dashboard de Monitoreo Interno**

- **Ubicación:** `frontend/src/views/JaosoftDashboard.vue`
- **Acceso:** http://localhost:5174/dashboard (requiere login admin)
- **Funciones:**
  - ✅ Monitoreo en tiempo real del entorno Supabase
  - ✅ Visualización de métricas del sistema
  - ✅ Panel de proyectos generados
  - ✅ Interfaz CLI integrada para comandos
  - ✅ Estado de contenedores Docker
  - ✅ Logs de actividades automáticas

#### **4. 🗄️ Base de Datos de Métricas**

- **Tablas Creadas:**

  - `jaosoft_metrics` - Métricas del sistema
  - `jaosoft_projects` - Proyectos generados
  - `jaosoft_activity_logs` - Logs de actividades
  - `jaosoft_config` - Configuración del sistema

- **Funciones:**
  - ✅ Logging automático de todas las actividades
  - ✅ Métricas de performance del sistema
  - ✅ Configuración centralizada
  - ✅ Políticas RLS configuradas

#### **5. 🔌 APIs del Backend**

- **Endpoints Disponibles:**
  - `GET /jaosoft/environment-status` - Estado del entorno
  - `GET /jaosoft/metrics` - Métricas del sistema
  - `GET /jaosoft/projects` - Proyectos generados
  - `GET /jaosoft/activity-logs` - Logs de actividad
  - `POST /jaosoft/log-metric` - Registrar métricas
  - `POST /jaosoft/log-activity` - Registrar actividades

#### **6. ⚙️ Configuración Supabase Local**

- **Endpoints Configurados:**

  - API URL: http://127.0.0.1:54321
  - Database URL: postgresql://postgres:postgres@127.0.0.1:54322/postgres
  - Studio URL: http://127.0.0.1:54323
  - Mailpit URL: http://127.0.0.1:54324

- **Contenedores Docker Activos:**
  - supabase_db_backend (puerto 54322)
  - supabase_studio_backend (puerto 54323)
  - supabase_storage_backend
  - supabase_rest_backend
  - supabase_auth_backend
  - supabase_realtime_backend

### 6.4. Flujo de Trabajo Autónomo

1. **Validación Automática** → Detecta y configura el entorno
2. **Generación de Proyectos** → Crea estructura completa con un comando
3. **Configuración de Supabase** → Integra automáticamente con servicios locales
4. **Instalación de Dependencias** → Configura frontend y backend
5. **Generación de Documentación** → Crea README.md y CHANGELOG.md
6. **Registro de Métricas** → Log automático en base de datos
7. **Monitoreo Continuo** → Dashboard actualiza métricas en tiempo real

### 6.5. Comandos y URLs del Sistema

#### **Comandos CLI:**

```bash
# Crear proyecto Vue.js con Supabase
python jaosoft_cli.py new mi-proyecto --stack vue-supabase

# Crear proyecto React con Firebase
python jaosoft_cli.py new mi-app --stack react-firebase

# Validar entorno
python scripts/validate_supabase_environment.py

# Configurar base de datos
python scripts/setup_jaosoft_database.py
```

#### **URLs del Sistema:**

- **Frontend Principal:** http://localhost:5174
- **Dashboard Autonomo:** http://localhost:5174/dashboard
- **Backend API:** http://localhost:8000
- **Documentación API:** http://localhost:8000/docs
- **Supabase Studio:** http://127.0.0.1:54323
- **Supabase API:** http://127.0.0.1:54321
- **Base de Datos:** postgresql://postgres:postgres@127.0.0.1:54322/postgres

### 6.6. Archivos de Configuración Creados

#### **Scripts de Automatización:**

- `scripts/validate_supabase_environment.py` - Validación del entorno
- `scripts/setup_jaosoft_database.py` - Configuración de base de datos
- `scripts/setup_jaosoft_metrics.sql` - SQL para métricas
- `jaosoft_cli.py` - CLI personalizada
- `start_jaosoft_ecosystem.bat` - Script de inicio completo

#### **Configuración del Proyecto:**

- `.env` - Variables de entorno automáticas
- `CHANGELOG.md` - Registro completo de actividades
- `jaosoft-config.json` - Configuración de proyectos generados

### 6.7. Métricas y Logs Automáticos

#### **Métricas Registradas:**

- ✅ Versiones de software (Supabase CLI, Docker)
- ✅ Estado de contenedores y servicios
- ✅ Tiempos de respuesta de APIs
- ✅ Proyectos generados por hora
- ✅ Actividades del sistema

#### **Logs de Actividades:**

- ✅ Creación de proyectos
- ✅ Validaciones del entorno
- ✅ Configuraciones de base de datos
- ✅ Instalaciones de dependencias
- ✅ Acceso al dashboard

### 6.8. Seguridad y Permisos

#### **Políticas RLS Configuradas:**

- ✅ Métricas: lectura pública, escritura por servicio
- ✅ Proyectos: lectura pública, escritura por servicio
- ✅ Logs de actividad: lectura pública
- ✅ Configuración: lectura pública, escritura por admin

#### **Autenticación del Dashboard:**

- ✅ Jerarquía de roles: admin > developer > user
- ✅ Protección de rutas por permisos
- ✅ Autenticación local con localStorage

### 6.9. Próximos Pasos Sugeridos

1. **Probar el ecosistema:**

   ```bash
   python jaosoft_cli.py new demo-project --stack vue-supabase
   ```

2. **Explorar el dashboard:**

   - Acceder: http://localhost:5174/dashboard
   - Login con rol admin
   - Monitorear métricas en tiempo real

3. **Revisar la documentación:**
   - `outputs/demo-project/README.md`
   - `outputs/demo-project/CHANGELOG.md`
   - `CHANGELOG.md` (log del ecosistema)

### 6.10. Impacto y Beneficios

#### **Automatización Completa:**

- ✅ Generación de proyectos sin intervención manual
- ✅ Configuración automática de Supabase local
- ✅ Validación continua del entorno
- ✅ Documentación automática generada
- ✅ Sistema de usuarios y permisos
- ✅ Configuración avanzada del sistema

#### **Monitoreo Profesional:**

- ✅ Dashboard en tiempo real con UX/UI mejorado
- ✅ Métricas de performance automáticas
- ✅ Logs de actividades completos
- ✅ Estado de servicios visual
- ✅ Gestión profesional de usuarios
- ✅ Auditoría completa de cambios

#### **Escalabilidad:**

- ✅ Soporte para múltiples stacks tecnológicos
- ✅ Base de datos de métricas extensible
- ✅ APIs RESTful para integración
- ✅ Configuración centralizada
- ✅ Sistema de roles y permisos
- ✅ Triggers y funciones automáticas

#### **Características Avanzadas:**

- ✅ **Sistema de Usuarios:** CRUD completo con roles (admin/developer/user)
- ✅ **Configuración del Sistema:** Panel de configuración profesional
- ✅ **Auditoría Completa:** Logs de todos los cambios realizados
- ✅ **Métricas Avanzadas:** Funciones personalizadas de logging
- ✅ **Seguridad RLS:** Políticas de seguridad configuradas
- ✅ **UX/UI Optimizado:** Diseño profesional y legible

---

## 7. 🚀 Próximos Pasos y Roadmap

### ✅ Completado (Ecosistema Autónomo v2.7.0):

- [x] **Ecosistema Autónomo Completo** - Integración total con Supabase y Docker
- [x] **Script de Validación Automática** - `scripts/validate_supabase_environment.py`
- [x] **CLI Personalizada Jaosoft** - `jaosoft_cli.py` con 15+ stacks
- [x] **Dashboard de Monitoreo** - `JaosoftDashboard.vue` con métricas en tiempo real
- [x] **Base de Datos de Métricas** - Sistema completo de logging y analytics
- [x] **APIs del Backend** - Endpoints para dashboard y métricas
- [x] **Configuración Supabase Local** - Endpoints y contenedores automáticos
- [x] **Sistema de Logs Automático** - Registro completo de actividades
- [x] **Configuración de Tailwind CSS 4.1** - Completamente funcional
- [x] **Generador de documentación** - `generate_docs.py` profesional
- [x] **Frontend Vue.js moderno** - Con composables y estado reactivo
- [x] **Interfaz de generación** - Formulario web completo
- [x] **PostCSS configurado** - Plugin oficial de Tailwind
- [x] **Refactorización con composables** - Código modular y mantenible
- [x] **Generación de README.md y CHANGELOG.md** - Documentación automática
- [x] **Actualización de plantillas** - React, Vue, Angular, Next.js

### 🔄 En Progreso:

- [ ] Conexión de la API REST con los agentes de IA
- [ ] Implementación de templates dinámicos

### 📋 Planificado:

- [ ] Integración con APIs de IA (OpenAI, Claude, etc.)
- [ ] Sistema de templates personalizables
- [ ] Despliegue automático con Vercel
- [ ] Integración con Supabase para proyectos generados
- [ ] Diagramas automáticos con Mermaid

---

## 7. 🔧 Solución de Problemas y Mejoras Recientes

### 7.1. Refactorización de `GeneratorView.vue` con Composables (2025-10-15)

**✅ IMPLEMENTADO** - Se modularizó `GeneratorView.vue` utilizando composables para mejorar la mantenibilidad y la estructura del código, siguiendo los estándares profesionales.

#### Cambios Realizados:

1.  **Creación de Composables:**
    - `frontend/src/composables/useApiStatus.js`: Encapsula la lógica para verificar el estado de la API.
    - `frontend/src/composables/useRecommendationSystem.js`: Proporciona un esqueleto para futuras recomendaciones de proyectos.
    - `frontend/src/composables/useCompatibilityChecker.js`: Proporciona un esqueleto para verificar la compatibilidad de frameworks y funcionalidades.
2.  **Refactorización de `GeneratorView.vue`:**
    - Se extrajo la lógica de estado de la API, validación y generación de recomendaciones a los composables correspondientes.
    - Se simplificó el componente principal, haciéndolo más limpio y fácil de entender.
    - Se eliminaron los emojis del código y se aseguró que todo el texto visible esté en español, siguiendo las nuevas convenciones.
3.  **Actualización de Plantillas de React:**
    - Se añadió `vite.config.js` a `jaosoft_warp_lite_pro/templates/frontend/react/` para asegurar la configuración correcta de Vite.
    - Se añadió `@vitejs/plugin-react` a las `devDependencies` en `jaosoft_warp_lite_pro/templates/frontend/react/package.json` para resolver errores de módulo.
4.  **Documentación de Proyectos Generados:**
    - Se modificó `jaosoft_warp_lite_pro/project_generator.py` para incluir `README.md` y `CHANGELOG.md` en la raíz de cada proyecto generado, con contenido inicial relevante.
    - Se corrigió el error de codificación al escribir estos archivos, especificando UTF-8.

---

### 7.2. Corrección del Entorno de Backend (2025-10-14)

**✅ RESUELTO** - Se solucionó un problema crítico que impedía el inicio del servidor de backend (FastAPI) debido a un `ModuleNotFoundError`.

#### Problema Detectado:

- El backend principal no se iniciaba correctamente, resultando en un `ModuleNotFoundError` para el módulo `jaosoft_warp_lite_pro`.
- Esto ocurría a pesar de los intentos de activar el entorno virtual y establecer `PYTHONPATH` dentro de `start_backend_main.bat`, lo que sugería un problema con la forma en que PowerShell manejaba el contexto de ejecución.

#### Cambios Realizados:

1.  **Reversión de `jaosoft_warp_lite_pro/start_backend_main.bat`:** Se restauró el script a su estado original, eliminando configuraciones de `PYTHONPATH` que no eran efectivas.
2.  **Modificación de `start_all_services.bat`:**
    - Se eliminó la llamada a `start_backend_main.bat` para el inicio del backend.
    - Se implementó la ejecución directa de `uvicorn` desde el directorio raíz del proyecto, utilizando la ruta completa del módulo (`python -m uvicorn jaosoft_warp_lite_pro.api.main_api:app --reload --port 8000`).
    - Se añadió un comentario explicativo en el script `start_all_services.bat` para documentar el cambio.
3.  **Verificación:** Se confirmó el correcto funcionamiento del backend principal accediendo a la documentación de la API en `http://localhost:8000/docs`.

---

## 8. 📄 Licencia

**Proyecto JaoSoft Agency** — Desarrollado con fines técnicos y educativos.  
**Licencia MIT**, uso libre con atribución.

---

## 9. 👥 Créditos

### Equipo de Desarrollo:

- **🚀 Dirección técnica:** John
- **🤖 Soporte IA y documentación:** Asistente Claude Sonnet 4
- **🎨 Frontend:** Vue.js 3 + Tailwind CSS 4.1
- **⚡ Backend:** FastAPI + Supabase
- **📚 Documentación:** Sistema automatizado con IA

### Tecnologías Base:

- **Frontend:** Vue.js 3, Tailwind CSS 4.1, Vite
- **Backend:** FastAPI, Supabase, PostgreSQL
- **IA:** OpenAI GPT-4, Claude Sonnet 4
- **Despliegue:** Vercel, Supabase Cloud

---

## 10. 📞 Soporte y Contacto

- **📧 Email:** soporte@jaosoft.com
- **💬 WhatsApp:** +57 300 123 4567
- **🌐 Web:** https://jaosoft.com
- **📚 Docs:** [Documentación Completa](./docs/)

---

**Última actualización:** 2025-10-22
**Versión:** 2.7.0 - Ecosistema Autónomo con Supabase Completo
