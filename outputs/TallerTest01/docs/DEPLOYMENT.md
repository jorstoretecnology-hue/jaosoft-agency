# Deployment Guide: TallerTest01

## 🚀 Despliegue Completo

### 📋 Prerrequisitos
- Cuenta en [Vercel](https://vercel.com)
- Cuenta en [Supabase](https://supabase.com) (si aplica)
- GitHub repository configurado
- Node.js 18+ instalado
- Python 3.9+ (si aplica backend Python)

### 1. 🎨 Frontend (Vercel)

#### Configuración Automática
1. Ir a [Vercel Dashboard](https://vercel.com/dashboard)
2. Click **"New Project"**
3. Importar desde GitHub: `outputs/TallerTest01/frontend`
4. Configurar variables de entorno (ejemplo para Supabase):
   ```
   VITE_SUPABASE_URL=your_supabase_url
   VITE_SUPABASE_ANON_KEY=your_supabase_anon_key
   ```
5. Click **"Deploy"**

#### Configuración Manual
```bash
cd outputs/TallerTest01/frontend
npm install
npm run build
vercel --prod
```

### 2. 🗄️ Backend (Supabase)

#### Crear Proyecto (ejemplo Supabase)
1. Ir a [Supabase Dashboard](https://app.supabase.com)
2. Click **"New Project"**
3. Configurar:
   - **Name**: TallerTest01
   - **Database Password**: Generar contraseña segura
   - **Region**: Seleccionar más cercana

#### Configurar Base de Datos (ejemplo Supabase)
1. Ir a **"SQL Editor"**
2. Ejecutar script de inicialización (si existe en `backend/supabase/migrations/`):
```sql
-- Ejemplo de tabla de usuarios
CREATE TABLE users (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  email TEXT UNIQUE NOT NULL,
  name TEXT NOT NULL,
  role TEXT DEFAULT 'user',
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Ejemplo de tabla principal del proyecto
CREATE TABLE tallertest01 (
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
ALTER TABLE tallertest01 ENABLE ROW LEVEL SECURITY;

-- Políticas de seguridad
CREATE POLICY "Users can view own data" ON users
  FOR SELECT USING (auth.uid() = id);

CREATE POLICY "Users can view own records" ON tallertest01
  FOR SELECT USING (auth.uid() = user_id);
```

#### Configurar Edge Functions (ejemplo Supabase)
1. Ir a **"Edge Functions"**
2. Crear función `notify-user` (si aplica):
```bash
supabase functions deploy notify-user --project-ref your-project-ref
```

### 3. 🔐 Variables de Entorno

#### Frontend (.env.local)
```env
VITE_SUPABASE_URL=https://your-project.supabase.co
VITE_SUPABASE_ANON_KEY=your_anon_key
VITE_APP_NAME=TallerTest01
VITE_APP_VERSION=1.0.0
```

#### Backend (Supabase Dashboard → Settings → API o .env para Node.js/FastAPI)
```env
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_SERVICE_ROLE_KEY=your_service_role_key
SUPABASE_ANON_KEY=your_anon_key
DATABASE_URL=postgresql://user:password@host:port/database (para FastAPI/Node.js)
```

### 4. 🌐 Dominio Personalizado

#### Vercel
1. Ir a **"Domains"** en el proyecto
2. Agregar dominio: `tallertest01.com`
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
          vercel-token: ${{ secrets.VERCEL_TOKEN }}
          vercel-org-id: ${{ secrets.VERCEL_ORG_ID }}
          vercel-project-id: ${{ secrets.VERCEL_PROJECT_ID }}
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
- Frontend: https://tallertest01-jaosoft.vercel.app
- Supabase Dashboard: https://app.supabase.com/project/your-project (si aplica)
- API Health: https://your-project.supabase.co/rest/v1/ (si aplica)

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
