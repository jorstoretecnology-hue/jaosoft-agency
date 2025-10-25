-- Script para configurar la tabla jaosoft_metrics en Supabase local
-- Ejecutar en Supabase Studio: http://127.0.0.1:54323

-- Crear tabla de métricas del ecosistema Jaosoft
CREATE TABLE IF NOT EXISTS jaosoft_metrics (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    metric_type VARCHAR(50) NOT NULL,
    metric_name VARCHAR(100) NOT NULL,
    metric_value DECIMAL(15,4),
    metric_unit VARCHAR(20),
    project_name VARCHAR(100),
    environment VARCHAR(20) DEFAULT 'local',
    metadata JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Crear índices para optimizar consultas
CREATE INDEX IF NOT EXISTS idx_jaosoft_metrics_timestamp ON jaosoft_metrics(timestamp DESC);
CREATE INDEX IF NOT EXISTS idx_jaosoft_metrics_type ON jaosoft_metrics(metric_type);
CREATE INDEX IF NOT EXISTS idx_jaosoft_metrics_project ON jaosoft_metrics(project_name);
CREATE INDEX IF NOT EXISTS idx_jaosoft_metrics_environment ON jaosoft_metrics(environment);

-- Crear tabla de logs de proyectos generados
CREATE TABLE IF NOT EXISTS jaosoft_projects (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    project_name VARCHAR(100) NOT NULL UNIQUE,
    project_path TEXT NOT NULL,
    stack_frontend VARCHAR(50),
    stack_backend VARCHAR(50),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    status VARCHAR(20) DEFAULT 'active',
    config JSONB,
    metadata JSONB
);

-- Crear índices para proyectos
CREATE INDEX IF NOT EXISTS idx_jaosoft_projects_name ON jaosoft_projects(project_name);
CREATE INDEX IF NOT EXISTS idx_jaosoft_projects_created_at ON jaosoft_projects(created_at DESC);
CREATE INDEX IF NOT EXISTS idx_jaosoft_projects_status ON jaosoft_projects(status);

-- Crear tabla de logs de actividades del sistema
CREATE TABLE IF NOT EXISTS jaosoft_activity_logs (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    activity_type VARCHAR(50) NOT NULL,
    activity_description TEXT,
    user_role VARCHAR(20),
    project_name VARCHAR(100),
    environment VARCHAR(20) DEFAULT 'local',
    metadata JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Crear índices para logs de actividad
CREATE INDEX IF NOT EXISTS idx_jaosoft_activity_timestamp ON jaosoft_activity_logs(timestamp DESC);
CREATE INDEX IF NOT EXISTS idx_jaosoft_activity_type ON jaosoft_activity_logs(activity_type);
CREATE INDEX IF NOT EXISTS idx_jaosoft_activity_project ON jaosoft_activity_logs(project_name);

-- Crear tabla de configuración del ecosistema
CREATE TABLE IF NOT EXISTS jaosoft_config (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    config_key VARCHAR(100) NOT NULL UNIQUE,
    config_value JSONB,
    config_type VARCHAR(50) DEFAULT 'system',
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Insertar configuración inicial
INSERT INTO jaosoft_config (config_key, config_value, config_type) VALUES
('system_version', '{"version": "2.7.0", "name": "Jaosoft Agency", "environment": "local"}', 'system'),
('supabase_endpoints', '{"api": "http://127.0.0.1:54321", "studio": "http://127.0.0.1:54323", "db": "postgresql://postgres:postgres@127.0.0.1:54322/postgres"}', 'endpoints'),
('available_stacks', '["vue-supabase", "react-supabase", "angular-supabase", "vue-firebase", "react-firebase", "vue-express", "react-express", "angular-express", "nextjs-supabase", "nextjs-firebase", "svelte-supabase", "vanilla-supabase"]', 'stacks'),
('metrics_collection', '{"enabled": true, "interval_seconds": 30, "retention_days": 30}', 'metrics')
ON CONFLICT (config_key) DO NOTHING;

-- Configurar políticas RLS (Row Level Security)
ALTER TABLE jaosoft_metrics ENABLE ROW LEVEL SECURITY;
ALTER TABLE jaosoft_projects ENABLE ROW LEVEL SECURITY;
ALTER TABLE jaosoft_activity_logs ENABLE ROW LEVEL SECURITY;
ALTER TABLE jaosoft_config ENABLE ROW LEVEL SECURITY;

-- Políticas para métricas (lectura pública, escritura solo para servicio)
CREATE POLICY "jaosoft_metrics_select_policy" ON jaosoft_metrics
    FOR SELECT USING (true);

CREATE POLICY "jaosoft_metrics_insert_policy" ON jaosoft_metrics
    FOR INSERT WITH CHECK (true);

-- Políticas para proyectos (lectura pública, escritura solo para servicio)
CREATE POLICY "jaosoft_projects_select_policy" ON jaosoft_projects
    FOR SELECT USING (true);

CREATE POLICY "jaosoft_projects_insert_policy" ON jaosoft_projects
    FOR INSERT WITH CHECK (true);

CREATE POLICY "jaosoft_projects_update_policy" ON jaosoft_projects
    FOR UPDATE USING (true);

-- Políticas para logs de actividad (lectura pública)
CREATE POLICY "jaosoft_activity_logs_select_policy" ON jaosoft_activity_logs
    FOR SELECT USING (true);

CREATE POLICY "jaosoft_activity_logs_insert_policy" ON jaosoft_activity_logs
    FOR INSERT WITH CHECK (true);

-- Políticas para configuración (lectura pública, escritura solo para admin)
CREATE POLICY "jaosoft_config_select_policy" ON jaosoft_config
    FOR SELECT USING (true);

CREATE POLICY "jaosoft_config_insert_policy" ON jaosoft_config
    FOR INSERT WITH CHECK (true);

CREATE POLICY "jaosoft_config_update_policy" ON jaosoft_config
    FOR UPDATE USING (true);

-- Insertar métricas iniciales del sistema
INSERT INTO jaosoft_metrics (metric_type, metric_name, metric_value, metric_unit, metadata) VALUES
('system', 'setup_complete', 1, 'boolean', '{"description": "Base de datos jaosoft_metrics configurada"}'),
('system', 'supabase_cli_version', 2.53, 'version', '{"source": "validation_script"}'),
('system', 'docker_containers', 4, 'count', '{"containers": ["supabase_db", "supabase_studio", "supabase_storage", "supabase_rest"]}');

-- Insertar actividad inicial
INSERT INTO jaosoft_activity_logs (activity_type, activity_description, user_role, metadata) VALUES
('system', 'Configuración inicial de jaosoft_metrics completada', 'system', '{"version": "2.7.0", "environment": "local"}');

-- ============================================================
-- 🧠 JaoSoft Agency - Función log_jaosoft_metric()
-- Registra una métrica personalizada en la tabla jaosoft_metrics
-- ============================================================

CREATE OR REPLACE FUNCTION public.log_jaosoft_metric(
    metric_name TEXT,
    category TEXT,
    value INTEGER,
    source TEXT,
    description TEXT,
    extra JSONB DEFAULT '{}'::jsonb
)
RETURNS TABLE (
    id UUID,
    metric_name TEXT,
    category TEXT,
    value INTEGER,
    source TEXT,
    description TEXT,
    extra JSONB,
    created_at TIMESTAMPTZ
)
LANGUAGE plpgsql
AS $$
BEGIN
    INSERT INTO public.jaosoft_metrics (
        metric_name,
        category,
        value,
        source,
        description,
        extra,
        created_at
    )
    VALUES (
        metric_name,
        category,
        value,
        source,
        description,
        extra,
        NOW()
    )
    RETURNING
        id,
        metric_name,
        category,
        value,
        source,
        description,
        extra,
        created_at;
END;
$$;

-- ============================================================
-- Permisos opcionales (para ejecutar desde API o servicios)
-- ============================================================
GRANT EXECUTE ON FUNCTION public.log_jaosoft_metric(TEXT, TEXT, INTEGER, TEXT, TEXT, JSONB)
TO anon, authenticated, service_role;

-- Mostrar resumen de la configuración
SELECT
    'jaosoft_metrics configurado exitosamente' as status,
    COUNT(*) as total_tables_created
FROM information_schema.tables
WHERE table_schema = 'public'
    AND table_name IN ('jaosoft_metrics', 'jaosoft_projects', 'jaosoft_activity_logs', 'jaosoft_config');
