# 🧩 BMAP_JAOSOFT.md  
**Blueprint Map del proyecto Jaosoft Agency**

---

## 🎯 Propósito General
Jaosoft Agency es un **generador automatizado de proyectos fullstack**, cuyo objetivo es crear, configurar y ejecutar entornos completos (frontend + backend) de manera desatendida.

Sirve tanto como herramienta profesional de desarrollo rápido, como entorno educativo para comprender arquitectura moderna de software.

---

## 🏗️ ARQUITECTURA GENERAL

jaosoft-agency/
│
├── frontend/ → Interfaz del generador (Vue 3 + Vite + Tailwind)
│ ├── src/
│ │ ├── views/
│ │ │ └── GeneratorView.vue
│ │ ├── services/
│ │ │ └── api.js
│ │ └── main.js
│ ├── index.html
│ └── package.json
│
├── backend_main/ → API principal (FastAPI) que genera nuevos proyectos
│ ├── main_api.py
│ ├── templates/ → Plantillas base (estructura predefinida)
│ ├── utils/ → Funciones de generación y copiado
│ └── start_backend.bat
│
├── outputs/ → Aquí se guardan los proyectos generados
│ ├── JaoBar/ → Ejemplo de proyecto generado
│ │ ├── backend/ → Backend individual del proyecto (FastAPI)
│ │ ├── frontend/ → Frontend individual del proyecto (Vue)
│ │ └── venv/ → Entorno virtual Python
│
└── README_JAOSOFT.md → Documento principal de guía
└── BMAP_JAOSOFT.md → Este mapa técnico


---

## 🔗 FLUJO DE COMUNICACIÓN



[Usuario]
↓
[Frontend Generator (Vue)]
↓ Axios POST
[Backend Main API (FastAPI)]
↓
[Generador Interno de Carpetas y Archivos]
↓
[Outputs/ProyectoNuevo/]
├── backend/
├── frontend/
└── venv/


---

## ⚙️ COMPONENTES FUNCIONALES

### 🔸 FRONTEND
- **Framework:** Vue 3 con Vite  
- **Estilos:** TailwindCSS 4 (sin configuración manual)  
- **Rol:** Interfaz visual para que el usuario elija nombre y stack del proyecto  
- **Comunicación:** Axios → `http://127.0.0.1:8000/generar-proyecto`  
- **Archivos clave:**
  - `GeneratorView.vue`: Vista principal del generador  
  - `api.js`: Conexión con backend principal  

### 🔸 BACKEND PRINCIPAL
- **Framework:** FastAPI  
- **Puerto:** 8000  
- **Rol:** Generador de proyectos  
- **Responsabilidades:**
  - Crear carpetas y copiar plantillas
  - Configurar entorno virtual (Python venv)
  - Retornar confirmación de éxito o error
- **Archivos clave:**
  - `main_api.py`: Controlador de endpoints
  - `templates/`: Estructuras base a copiar
  - `start_backend.bat`: Script rápido de ejecución

### 🔸 PROYECTO GENERADO (EJEMPLO: JaoBar)
- **Backend individual:** FastAPI (puerto 8001)
- **Frontend individual:** Vue (puerto 5173)
- **Arquitectura autónoma:** Cada proyecto funciona de forma independiente
- **Mensajes de validación:**
  - `{"message": "JaoBar API activa"}` al acceder a `http://127.0.0.1:8001/`

---

## 🧠 FLUJO LÓGICO (PSEUDOCÓDIGO)

```python
# main_api.py (Backend principal)
@app.post("/generar-proyecto")
def generar_proyecto(datos):
    nombre = datos["nombre"]
    destino = f"outputs/{nombre}"

    # Crear carpeta base
    os.makedirs(destino, exist_ok=True)

    # Copiar plantillas backend + frontend
    shutil.copytree("templates/backend", f"{destino}/backend")
    shutil.copytree("templates/frontend", f"{destino}/frontend")

    # Crear entorno virtual
    subprocess.run(["python", "-m", "venv", f"{destino}/backend/venv"])

    return {"status": "ok", "nombre": nombre}

⚡ PUERTOS DE SERVICIO
Servicio	Puerto	Descripción
Backend Principal (FastAPI)	8000	API generadora principal
Frontend Principal (Vite)	5173	Interfaz de usuario (panel de generación)
Backend Proyecto Generado	8001+	API específica del proyecto creado (ej. JaoBar)
Frontend Proyecto Generado	5174+	Frontend individual del proyecto
🧰 DEPENDENCIAS PRINCIPALES
🧩 FRONTEND
Paquete	Función
vue	Framework base
vite	Bundler rápido y ligero
axios	Comunicación HTTP con backend
tailwindcss	Estilos utilitarios responsivos
🧩 BACKEND
Paquete	Función
fastapi	Framework API principal
uvicorn	Servidor ASGI (dev mode)
python-dotenv	Variables de entorno (futuro)
jinja2	Plantillas (para futuros templates HTML)
🚀 PROCESOS AUTOMATIZADOS
Proceso	Archivo / Comando	Descripción breve
Iniciar backend principal	backend_main/start_backend.bat	Levanta FastAPI principal
Iniciar backend generado	outputs/NOMBRE/backend/start_backend.bat	Ejecuta API individual
Crear entorno virtual	Automático al generar proyecto	Usa python -m venv
Iniciar frontend	npm run dev	Servidor Vue Vite
🧩 PLAN DE ESCALABILIDAD
Etapa	Objetivo	Detalles
1	Consolidar FastAPI + Vue	Mejorar UI y validaciones
2	Soporte Node.js + React	Selector de stack desde UI
3	Integración de IA	Generación guiada con prompts
4	Despliegue SaaS	Generador online multicliente
🧠 CONCEPTO CLAVE: "Autogenerador de Autogeneradores"

Jaosoft no solo crea proyectos, sino que genera entornos capaces de generar más proyectos, siguiendo el principio de “recursividad productiva”.

Ejemplo:
El backend principal (FastAPI) puede crear otro generador completo (FastAPI + Vue) dentro de outputs/, capaz de a su vez generar más apps.

🧩 MAPA VISUAL SIMPLIFICADO
┌──────────────────────────┐
│      FRONTEND (Vue)      │
│   ─ GeneratorView.vue ─  │
└────────────┬─────────────┘
             │ (POST /generar-proyecto)
             ▼
┌──────────────────────────┐
│   BACKEND (FastAPI)      │
│   ─ main_api.py ─        │
└────────────┬─────────────┘
             │ (os, shutil, subprocess)
             ▼
┌──────────────────────────┐
│   outputs/NuevoProyecto  │
│  ├─ backend              │
│  ├─ frontend             │
│  └─ venv                 │
└──────────────────────────┘

📘 EDUCATIONAL FOCUS
Concepto	Qué se aprende
Vue 3 + Vite	SPA moderna con composición y reactividad
Tailwind 4	Estilado ágil sin escribir CSS manual
FastAPI	Creación rápida de APIs REST modernas
Python venv	Entornos virtuales y manejo de dependencias
Estructuración de proyectos	Arquitectura modular escalable
Automatización	Copiado, configuración y ejecución desatendida
📦 ESTADO ACTUAL

 Backend principal funcional (FastAPI)

 Frontend generador activo (Vue + Tailwind)

 Generación correcta de proyectos (outputs)

 Ejemplo activo: JaoBar

 UI mejorable (Tailwind básico)

 Soporte Node.js / React pendiente

 Documentación automatizada (en desarrollo)

✍️ AUTOR / MANTENEDOR

John (Jaomart)
Agencia: Jaosoft Agency
Versión del Blueprint: v0.5