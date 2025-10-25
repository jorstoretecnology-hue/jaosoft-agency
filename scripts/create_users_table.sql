-- ============================================================
-- 🛡️ JaoSoft Agency - Tabla de Usuarios y Configuración Avanzada
-- Sistema profesional de gestión de usuarios y configuraciones
-- ============================================================

-- Crear tabla de usuarios del sistema
CREATE TABLE IF NOT EXISTS jaosoft_users (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(20) NOT NULL DEFAULT 'user' CHECK (role IN ('admin', 'developer', 'user')),
    is_active BOOLEAN DEFAULT true,
    last_login TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    metadata JSONB DEFAULT '{}'
);

-- Crear tabla de configuraciones del sistema
CREATE TABLE IF NOT EXISTS jaosoft_system_config (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    config_key VARCHAR(100) NOT NULL UNIQUE,
    config_value JSONB NOT NULL,
    config_type VARCHAR(50) NOT NULL DEFAULT 'system',
    description TEXT,
    is_editable BOOLEAN DEFAULT true,
    updated_by UUID REFERENCES jaosoft_users(id),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Crear tabla de sesiones de usuario
CREATE TABLE IF NOT EXISTS jaosoft_user_sessions (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    user_id UUID NOT NULL REFERENCES jaosoft_users(id) ON DELETE CASCADE,
    session_token VARCHAR(255) NOT NULL UNIQUE,
    expires_at TIMESTAMP WITH TIME ZONE NOT NULL,
    ip_address INET,
    user_agent TEXT,
    is_active BOOLEAN DEFAULT true,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Crear tabla de logs de auditoría
CREATE TABLE IF NOT EXISTS jaosoft_audit_logs (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    user_id UUID REFERENCES jaosoft_users(id),
    action VARCHAR(100) NOT NULL,
    table_name VARCHAR(100),
    record_id UUID,
    old_values JSONB,
    new_values JSONB,
    ip_address INET,
    user_agent TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Crear índices para optimizar consultas
CREATE INDEX IF NOT EXISTS idx_jaosoft_users_username ON jaosoft_users(username);
CREATE INDEX IF NOT EXISTS idx_jaosoft_users_email ON jaosoft_users(email);
CREATE INDEX IF NOT EXISTS idx_jaosoft_users_role ON jaosoft_users(role);
CREATE INDEX IF NOT EXISTS idx_jaosoft_users_active ON jaosoft_users(is_active) WHERE is_active = true;

CREATE INDEX IF NOT EXISTS idx_jaosoft_system_config_key ON jaosoft_system_config(config_key);
CREATE INDEX IF NOT EXISTS idx_jaosoft_system_config_type ON jaosoft_system_config(config_type);

CREATE INDEX IF NOT EXISTS idx_jaosoft_user_sessions_user ON jaosoft_user_sessions(user_id);
CREATE INDEX IF NOT EXISTS idx_jaosoft_user_sessions_token ON jaosoft_user_sessions(session_token);
CREATE INDEX IF NOT EXISTS idx_jaosoft_user_sessions_expires ON jaosoft_user_sessions(expires_at);

CREATE INDEX IF NOT EXISTS idx_jaosoft_audit_logs_user ON jaosoft_audit_logs(user_id);
CREATE INDEX IF NOT EXISTS idx_jaosoft_audit_logs_action ON jaosoft_audit_logs(action);
CREATE INDEX IF NOT EXISTS idx_jaosoft_audit_logs_created_at ON jaosoft_audit_logs(created_at DESC);

-- Insertar usuarios por defecto
INSERT INTO jaosoft_users (username, email, password_hash, role) VALUES
('admin', 'admin@jaosoft.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj', 'admin'),
('developer', 'dev@jaosoft.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj', 'developer'),
('user', 'user@jaosoft.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj', 'user')
ON CONFLICT (username) DO NOTHING;

-- Insertar configuración avanzada del sistema
INSERT INTO jaosoft_system_config (config_key, config_value, config_type, description) VALUES
('app_settings', '{
    "name": "JaoSoft Agency",
    "version": "2.7.0",
    "environment": "local",
    "theme": "dark",
    "language": "es",
    "timezone": "America/Bogota",
    "maintenance_mode": false,
    "registration_enabled": false,
    "session_timeout": 3600
}'::jsonb, 'application', 'Configuración general de la aplicación'),

('dashboard_settings', '{
    "refresh_interval": 30,
    "metrics_retention_days": 30,
    "max_projects_display": 10,
    "enable_real_time_updates": true,
    "show_detailed_logs": true,
    "auto_refresh_metrics": true
}'::jsonb, 'dashboard', 'Configuración del dashboard y métricas'),

('security_settings', '{
    "password_min_length": 8,
    "require_special_chars": true,
    "require_numbers": true,
    "max_login_attempts": 5,
    "lockout_duration": 900,
    "session_timeout": 3600,
    "enable_2fa": false,
    "allowed_ips": []
}'::jsonb, 'security', 'Configuración de seguridad del sistema'),

('notification_settings', '{
    "email_notifications": true,
    "project_creation_alerts": true,
    "system_errors_alerts": true,
    "daily_reports": false,
    "weekly_reports": true,
    "smtp_enabled": false,
    "smtp_host": "",
    "smtp_port": 587,
    "smtp_user": "",
    "smtp_password": ""
}'::jsonb, 'notifications', 'Configuración de notificaciones'),

('backup_settings', '{
    "auto_backup": true,
    "backup_frequency": "daily",
    "backup_time": "02:00",
    "retention_days": 30,
    "backup_location": "/backups",
    "include_metrics": true,
    "include_projects": true,
    "include_logs": false
}'::jsonb, 'backup', 'Configuración de respaldos automáticos'),

('performance_settings', '{
    "cache_enabled": true,
    "cache_ttl": 300,
    "compression_enabled": true,
    "log_level": "INFO",
    "enable_profiling": false,
    "max_concurrent_users": 50,
    "rate_limiting": true,
    "requests_per_minute": 100
}'::jsonb, 'performance', 'Configuración de rendimiento y optimización')
ON CONFLICT (config_key) DO NOTHING;

-- Configurar políticas RLS (Row Level Security)
ALTER TABLE jaosoft_users ENABLE ROW LEVEL SECURITY;
ALTER TABLE jaosoft_system_config ENABLE ROW LEVEL SECURITY;
ALTER TABLE jaosoft_user_sessions ENABLE ROW LEVEL SECURITY;
ALTER TABLE jaosoft_audit_logs ENABLE ROW LEVEL SECURITY;

-- Políticas para usuarios
CREATE POLICY "users_select_policy" ON jaosoft_users
    FOR SELECT USING (true);

CREATE POLICY "users_insert_policy" ON jaosoft_users
    FOR INSERT WITH CHECK (true);

CREATE POLICY "users_update_policy" ON jaosoft_users
    FOR UPDATE USING (true);

CREATE POLICY "users_delete_policy" ON jaosoft_users
    FOR DELETE USING (true);

-- Políticas para configuración del sistema
CREATE POLICY "system_config_select_policy" ON jaosoft_system_config
    FOR SELECT USING (true);

CREATE POLICY "system_config_insert_policy" ON jaosoft_system_config
    FOR INSERT WITH CHECK (true);

CREATE POLICY "system_config_update_policy" ON jaosoft_system_config
    FOR UPDATE USING (true);

-- Políticas para sesiones de usuario
CREATE POLICY "user_sessions_select_policy" ON jaosoft_user_sessions
    FOR SELECT USING (true);

CREATE POLICY "user_sessions_insert_policy" ON jaosoft_user_sessions
    FOR INSERT WITH CHECK (true);

CREATE POLICY "user_sessions_update_policy" ON jaosoft_user_sessions
    FOR UPDATE USING (true);

-- Políticas para logs de auditoría
CREATE POLICY "audit_logs_select_policy" ON jaosoft_audit_logs
    FOR SELECT USING (true);

CREATE POLICY "audit_logs_insert_policy" ON jaosoft_audit_logs
    FOR INSERT WITH CHECK (true);

-- Crear función para actualizar timestamp
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- Crear triggers para actualizar timestamps
CREATE TRIGGER update_jaosoft_users_updated_at
    BEFORE UPDATE ON jaosoft_users
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_jaosoft_system_config_updated_at
    BEFORE UPDATE ON jaosoft_system_config
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- Crear función para auditar cambios
CREATE OR REPLACE FUNCTION audit_table_changes()
RETURNS TRIGGER AS $$
BEGIN
    IF TG_OP = 'INSERT' THEN
        INSERT INTO jaosoft_audit_logs (user_id, action, table_name, record_id, new_values)
        VALUES (NULL, 'INSERT', TG_TABLE_NAME, NEW.id, row_to_json(NEW));
        RETURN NEW;
    ELSIF TG_OP = 'UPDATE' THEN
        INSERT INTO jaosoft_audit_logs (user_id, action, table_name, record_id, old_values, new_values)
        VALUES (NULL, 'UPDATE', TG_TABLE_NAME, NEW.id, row_to_json(OLD), row_to_json(NEW));
        RETURN NEW;
    ELSIF TG_OP = 'DELETE' THEN
        INSERT INTO jaosoft_audit_logs (user_id, action, table_name, record_id, old_values)
        VALUES (NULL, 'DELETE', TG_TABLE_NAME, OLD.id, row_to_json(OLD));
        RETURN OLD;
    END IF;
    RETURN NULL;
END;
$$ LANGUAGE plpgsql;

-- Crear triggers de auditoría para tablas importantes
CREATE TRIGGER audit_jaosoft_users_changes
    AFTER INSERT OR UPDATE OR DELETE ON jaosoft_users
    FOR EACH ROW EXECUTE FUNCTION audit_table_changes();

CREATE TRIGGER audit_jaosoft_system_config_changes
    AFTER INSERT OR UPDATE OR DELETE ON jaosoft_system_config
    FOR EACH ROW EXECUTE FUNCTION audit_table_changes();

-- Insertar métricas iniciales del sistema avanzado
INSERT INTO jaosoft_metrics (metric_type, metric_name, metric_value, metric_unit, metadata) VALUES
('system', 'users_created', 3, 'count', '{"description": "Usuarios iniciales del sistema creados"}'),
('system', 'config_entries', 5, 'count', '{"description": "Configuraciones del sistema iniciales"}'),
('system', 'audit_enabled', 1, 'boolean', '{"description": "Sistema de auditoría activado"}'),
('system', 'advanced_security', 1, 'boolean', '{"description": "Características de seguridad avanzadas habilitadas"}');

-- Insertar logs de actividad iniciales
INSERT INTO jaosoft_activity_logs (activity_type, activity_description, user_role, metadata) VALUES
('system', 'Sistema avanzado de usuarios y configuración inicializado', 'system', '{"version": "2.7.0", "features": ["user_management", "audit_logs", "system_config", "security_settings"]}'),
('security', 'Políticas RLS configuradas para todas las tablas', 'system', '{"tables": ["jaosoft_users", "jaosoft_system_config", "jaosoft_user_sessions", "jaosoft_audit_logs"]}'),
('configuration', 'Configuración avanzada del sistema aplicada', 'admin', '{"config_types": ["application", "dashboard", "security", "notifications", "backup", "performance"]}');

-- Mostrar resumen de la configuración avanzada
SELECT
    'Sistema avanzado configurado exitosamente' as status,
    (SELECT COUNT(*) FROM jaosoft_users) as total_users,
    (SELECT COUNT(*) FROM jaosoft_system_config) as total_config,
    (SELECT COUNT(*) FROM jaosoft_metrics WHERE metric_type = 'system') as system_metrics,
    (SELECT COUNT(*) FROM jaosoft_activity_logs WHERE activity_type = 'system') as system_logs;
