# Documentación Técnica: TallerTest01

## 🏗️ Arquitectura del Sistema

### Frontend (vue)
```
src/
├── components/          # Componentes reutilizables
│   ├── ui/             # Componentes de UI base
│   └── forms/          # Formularios específicos
├── views/              # Páginas principales
├── stores/             # Gestión de estado (Pinia si Vue, Redux si React, etc.)
├── services/           # Servicios de API
├── router/             # Configuración de rutas
└── assets/             # Recursos estáticos
```

### Backend (supabase)
```
supabase/               # Si es Supabase
├── migrations/         # Scripts de base de datos
├── functions/          # Edge Functions
├── policies/           # Row Level Security
└── seeds/             # Datos iniciales

# O para FastAPI/Node.js
backend/
├── app/                # Lógica principal de la aplicación
├── api/                # Endpoints de la API
├── models/             # Modelos de datos
├── services/           # Lógica de negocio
└── core/               # Configuración y utilidades
```

## 🔧 Configuración de Desarrollo

### Requisitos
- Node.js 18+
- npm o yarn
- Git
- Cuenta Supabase (si aplica)
- Python 3.9+ (si aplica backend Python)

### Instalación
```bash
# Clonar repositorio
git clone <repository-url>
cd TallerTest01

# Instalar dependencias Frontend
cd frontend
npm install
cd ..

# Instalar dependencias Backend (si aplica Python)
python -m venv .venv
.\.venv\Scriptsctivate
pip install -r backend/requirements.txt

# Configurar variables de entorno
cp .env.example .env.local
# Editar .env.local con tus valores

# Iniciar desarrollo
# Frontend: cd frontend && npm run dev
# Backend: .\.venv\Scripts\python.exe -m uvicorn backend.main:app --reload --port 8000
```

### Scripts Disponibles (Frontend)
```json
{
  "dev": "vite",
  "build": "vite build",
  "preview": "vite preview",
  "test": "vitest",
  "lint": "eslint src --ext .vue,.js,.ts",
  "format": "prettier --write src"
}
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
CREATE TABLE tallertest01 (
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
CREATE INDEX idx_data_user_id ON tallertest01(user_id);
CREATE INDEX idx_data_status ON tallertest01(status);
```

### Políticas de Seguridad (RLS - si aplica Supabase)
```sql
-- Usuarios pueden ver solo su propia información
CREATE POLICY "Users can view own profile" ON users
  FOR SELECT USING (auth.uid() = id);

-- Usuarios pueden editar solo su perfil
CREATE POLICY "Users can update own profile" ON users
  FOR UPDATE USING (auth.uid() = id);

-- Datos son privados por usuario
CREATE POLICY "Users can view own data" ON tallertest01
  FOR SELECT USING (auth.uid() = user_id);

CREATE POLICY "Users can insert own data" ON tallertest01
  FOR INSERT WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Users can update own data" ON tallertest01
  FOR UPDATE USING (auth.uid() = user_id);

CREATE POLICY "Users can delete own data" ON tallertest01
  FOR DELETE USING (auth.uid() = user_id);
```

## 🔐 Autenticación y Autorización

### Flujo de Autenticación
1. Usuario ingresa credenciales
2. supabase valida y retorna JWT
3. Token se almacena en localStorage
4. Todas las requests incluyen token
5. supabase valida token automáticamente

### Roles y Permisos
```javascript
// Roles disponibles
const ROLES = {
  ADMIN: 'admin',
  USER: 'user',
  VIEWER: 'viewer'
};

// Middleware de autorización (ejemplo Vue Router)
function requireRole(role) {
  return async (to, from, next) => {
    const user = await authService.getCurrentUser(); // Asumiendo un servicio de auth
    if (user?.role !== role) {
      next('/unauthorized');
    } else {
      next();
    }
  };
}
```

## 📡 API y Servicios

### Cliente supabase (ejemplo Supabase)
```javascript
import { createClient } from '@supabase/supabase-js';

const supabaseUrl = import.meta.env.VITE_SUPABASE_URL;
const supabaseKey = import.meta.env.VITE_SUPABASE_ANON_KEY;

export const supabase = createClient(supabaseUrl, supabaseKey);
```

### Servicios Principales (ejemplo)
```javascript
// Servicio de autenticación
export const authService = {
  async signUp(email, password, name) {
    // Lógica de registro
  },
  
  async signIn(email, password) {
    // Lógica de inicio de sesión
  },
  
  async signOut() {
    // Lógica de cierre de sesión
  }
};

// Servicio de datos
export const dataService = {
  async getAll(userId) {
    // Lógica para obtener todos los datos
  },
  
  async create(item) {
    // Lógica para crear un nuevo item
  },
  
  async update(id, updates) {
    // Lógica para actualizar un item
  },
  
  async delete(id) {
    // Lógica para eliminar un item
  }
};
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

### Unit Tests (Vitest/Pytest)
```javascript
// Frontend (Vitest)
import { describe, it, expect } from 'vitest';
import { mount } from '@vue/test-utils';
import MyComponent from './MyComponent.vue';

describe('MyComponent', () => {
  it('renders correctly', () => {
    const wrapper = mount(MyComponent);
    expect(wrapper.exists()).toBe(true);
  });
});

# Backend (Pytest)
import pytest
from fastapi.testclient import TestClient
from your_app.main import app # Ajusta la importación

client = TestClient(app)

def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Warp IA API activa"}
```

### E2E Tests (Playwright)
```javascript
import { test, expect } from '@playwright/test';

test('user can login', async ({ page }) => {
  await page.goto('/login');
  await page.fill('[data-testid="email"]', 'user@example.com');
  await page.fill('[data-testid="password"]', 'password');
  await page.click('[data-testid="submit"]');
  await expect(page).toHaveURL('/dashboard');
});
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
      - name: Deploy to vue
        uses: amondnet/vercel-action@v20 # O acción para otro proveedor
        with:
          vercel-token: ${{ secrets.VERCEL_TOKEN }}
          vercel-org-id: ${{ secrets.VERCEL_ORG_ID }}
          vercel-project-id: ${{ secrets.VERCEL_PROJECT_ID }}
```

## 📚 Recursos Adicionales

### Documentación
- [vue Docs](https://vuejs.org/)
- [supabase Docs](https://supabase.com/docs)
- [Tailwind CSS](https://tailwindcss.com/)
- [Vite](https://vitejs.dev/)

### Herramientas de Desarrollo
- **vue DevTools**: Extensión de navegador
- **supabase Dashboard**: Panel de administración
- **Vercel Dashboard**: Monitoreo de despliegues
- **GitHub**: Control de versiones

---

**Generado automáticamente**: 2025-10-21 14:48:21
**Versión**: 1.0.0
