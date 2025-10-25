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

**Última actualización:** Octubre 2025  
**Autor:** John (Jaosoft Agency)
