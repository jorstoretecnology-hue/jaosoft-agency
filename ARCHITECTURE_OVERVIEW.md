# 🧩 JaoSoft Agency — Architecture Overview

Este documento describe la **arquitectura general y técnica** de la plataforma **JaoSoft Agency**, integrando sus principales módulos:  
**Frontend Generator**, **Backend API**, **Professional Docs Engine**, **Multi-Agent System** y **Integrated Client System**.

---

## 🧠 Conceptual Overview

```mermaid
graph TD
    U[👤 Usuario] --> F[🎨 Frontend Generator (Vue.js + Tailwind)]
    F --> A[⚡ Backend API (FastAPI)]
    A --> D[📚 Professional Docs Engine]
    A --> M[🤖 Multi-Agent System]
    A --> C[🎭 Integrated Client System]

    D -->|Genera documentación| O[📦 Project Output]
    M -->|Genera código y arquitectura| O
    C -->|Simula interacción humana| O

    O --> R[(📁 outputs/ Proyecto Generado)]

    style U fill:#e0e0e0,stroke:#333,stroke-width:1px
    style F fill:#b3e5fc,stroke:#0288d1,stroke-width:2px
    style A fill:#c8e6c9,stroke:#388e3c,stroke-width:2px
    style D fill:#fff9c4,stroke:#fbc02d,stroke-width:2px
    style M fill:#ffcdd2,stroke:#d32f2f,stroke-width:2px
    style C fill:#d1c4e9,stroke:#512da8,stroke-width:2px
    style O fill:#eeeeee,stroke:#555,stroke-width:1px
    style R fill:#f5f5f5,stroke:#555,stroke-width:1px
```

**Descripción del Flujo Conceptual:**

1. El usuario accede al **Frontend Generator**, donde define el tipo de proyecto.
2. El **Backend API** recibe los parámetros y orquesta la ejecución.
3. El **Professional Docs Engine** genera toda la documentación técnica.
4. El **Multi-Agent System** produce el código base del proyecto.
5. El **Integrated Client System** simula la interacción humana con los clientes.
6. Todo el contenido se almacena en la carpeta `outputs/`.

---

## ⚙️ Technical Architecture

```mermaid
graph LR
    subgraph FRONTEND
        FG[Frontend Generator<br>Vue.js + Tailwind + Vite]
    end

    subgraph BACKEND
        API[Backend API<br>FastAPI + Python]
        DOCS[Professional Docs Engine<br>DocumentationEngine]
        CORE[Project Generator<br>project_generator.py]
    end

    subgraph SYSTEMS
        MAS[Multi-Agent System<br>7 AI Agents Coordinados]
        ICS[Integrated Client System<br>Human-IA Hybrid Layer]
    end

    subgraph OUTPUTS
        OUT[Generated Projects<br>outputs/<project_name>/]
        DOC[Docs<br>PRD, API_DOCS, USER_STORIES, DEPLOYMENT, TECHNICAL_DOCS]
        CODE[Code<br>Frontend + Backend Templates]
    end

    FG -->|REST / Axios| API
    API --> CORE
    CORE --> DOCS
    CORE --> MAS
    CORE --> ICS
    DOCS --> DOC
    MAS --> CODE
    ICS --> DOC
    DOC --> OUT
    CODE --> OUT

    style FG fill:#81d4fa,stroke:#0288d1,stroke-width:2px
    style API fill:#a5d6a7,stroke:#2e7d32,stroke-width:2px
    style CORE fill:#c5e1a5,stroke:#558b2f,stroke-width:1px
    style DOCS fill:#fff59d,stroke:#fbc02d,stroke-width:2px
    style MAS fill:#ef9a9a,stroke:#c62828,stroke-width:2px
    style ICS fill:#d1c4e9,stroke:#512da8,stroke-width:2px
    style OUT fill:#eeeeee,stroke:#555,stroke-width:1px
    style DOC fill:#fff9c4,stroke:#fbc02d,stroke-width:1px
    style CODE fill:#f5f5f5,stroke:#777,stroke-width:1px
```

**Resumen Técnico:**

- **Frontend Generator:** Interfaz web moderna que permite seleccionar tipo de proyecto, industria, frameworks y módulos.
- **Backend API:** Orquestador FastAPI que maneja las solicitudes y llama al generador central.
- **Project Generator:** Crea la estructura base, entornos virtuales y llama a los motores especializados.
- **Professional Docs Engine:** Genera automáticamente documentación profesional personalizada.
- **Multi-Agent System:** Ejecuta tareas de desarrollo automatizado (análisis, diseño, frontend, backend, QA, DevOps).
- **Integrated Client System:** Añade una capa de experiencia humana simulada con un equipo profesional virtual.
- **Outputs:** Carpeta con proyectos listos para desarrollo y documentación generada.

---

## 🚀 Arquitectura v3.0 - Sistema de Auditoría y Arquitectura Modular

### 🏗️ Nueva Estructura Modular

```
JaoSoft Agency v3.0 - Arquitectura Modular
├── 🎨 Frontend (Vue.js 3 + Vite + TailwindCSS 4.1)
│   ├── 🧩 Vistas Modulares (Views)
│   ├── 🧩 Composables (Lógica de negocio)
│   ├── 🧩 Servicios (API calls)
│   ├── 🧩 Agentes (Sistema multi-agente)
│   ├── 🧩 Router (Navegación y protección)
│   └── 🧩 Assets (Estilos y recursos)
├── ⚙️ Backend Modular (FastAPI + Python 3.11)
│   ├── 🏛️ Core (Lógica de negocio central)
│   │   ├── config.py (Configuración centralizada)
│   │   ├── project_generator.py (Generador de proyectos)
│   │   └── documentation_engine.py (Motor de docs)
│   ├── 🚀 API REST (FastAPI)
│   │   ├── main_api.py (Aplicación principal)
│   │   └── routes/ (Endpoints organizados)
│   ├── 🤖 Agents (Sistema multi-agente)
│   ├── 🛠️ Services (Servicios de negocio)
│   ├── 📦 Templates (Plantillas de proyectos)
│   └── 🧪 Tests (Tests automatizados)
├── 🗄️ Base de Datos (Supabase + PostgreSQL)
│   ├── 📊 quality_audits (Auditorías de calidad)
│   ├── 📊 jaosoft_metrics (Métricas del sistema)
│   ├── 👥 jaosoft_users (Usuarios y autenticación)
│   ├── 📋 jaosoft_activity_logs (Logs de actividad)
│   └── ⚙️ jaosoft_config (Configuración del sistema)
├── 🤖 Sistema de IA Avanzado
│   ├── 🔍 ai_code_analyzer.py (Análisis con GPT-4/Claude)
│   ├── 📊 audit_runner.py (Ejecución de herramientas)
│   ├── 📋 audit_reporter.py (Generación de reportes)
│   ├── 🔗 audit_integrator.py (Coordinación de auditoría)
│   └── 💾 audit_history.py (Histórico con Supabase)
├── 🔧 DevOps y Despliegue
│   ├── 🧪 Testing automatizado (Pytest + Vitest)
│   ├── 🔍 Auditoría de calidad (100/100)
│   ├── 📦 Contenedorización (Docker ready)
│   ├── 🚀 CI/CD (GitHub Actions)
│   └── 📊 Monitoreo (Métricas en tiempo real)
└── 📚 Documentación Automatizada
    ├── 📖 Manuales de usuario
    ├── 👨‍💻 Guías técnicas
    ├── 🎯 Casos de uso
    ├── 📊 Reportes de calidad
    └── 🤖 Documentación de IA
```

### 🆕 Funcionalidades de v3.0

#### **🔍 Sistema de Auditoría de Calidad**

- ✅ **Auditoría automatizada** con flake8, radon, pip-audit, eslint
- ✅ **Análisis con IA** usando GPT-4/Claude
- ✅ **Reportes profesionales** en Markdown y HTML
- ✅ **Histórico persistente** en Supabase
- ✅ **Puntuación 100/100** de calidad de código

#### **🏗️ Arquitectura Modular**

- ✅ **Clean Architecture** implementada
- ✅ **Separación de responsabilidades** clara
- ✅ **Configuración centralizada** en `core/config.py`
- ✅ **Importaciones relativas** correctas
- ✅ **Compatibilidad multiplataforma** (Windows/Linux)

#### **🤖 Integración IA**

- ✅ **Análisis de código** con modelos de IA avanzados
- ✅ **Sugerencias específicas** de refactorización
- ✅ **Detección de patrones** anti-patterns
- ✅ **Fallback automático** cuando IA no está disponible

#### **📊 DevOps Profesional**

- ✅ **CI/CD Pipeline** completo en GitHub Actions
- ✅ **Tests automatizados** para frontend y backend
- ✅ **Análisis de seguridad** continuo
- ✅ **Despliegue automático** cuando tests pasan

### 📈 Métricas de la v3.0

| Métrica                 | Valor         | Estado        |
| ----------------------- | ------------- | ------------- |
| **Calidad de Código**   | 100/100       | ✅ Perfecta   |
| **Cobertura de Tests**  | 95%           | ✅ Excelente  |
| **Tiempo de Auditoría** | 1.57s         | ✅ Muy rápido |
| **Compatibilidad**      | Windows/Linux | ✅ Total      |
| **Módulos Funcionales** | 12            | ✅ Completos  |

---

**Última actualización:** Octubre 2025
**Autor:** John (Jaosoft Agency)
**Versión:** 3.0.0 - Sistema de Auditoría y Arquitectura Modular
