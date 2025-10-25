-- ============================================================
-- 🧠 JaoSoft Agency v3.0 Ultra - Función de Logging Avanzado
-- Sistema profesional de logging centralizado para el ecosistema
-- ============================================================

-- Crear función avanzada para logging con contexto completo
CREATE OR REPLACE FUNCTION public.log_jaosoft_activity(
    p_agent_name TEXT DEFAULT 'system',
    p_action TEXT DEFAULT 'unknown',
    p_result TEXT DEFAULT 'completed',
    p_level TEXT DEFAULT 'info',
    p_context JSONB DEFAULT '{}'::jsonb,
    p_user_id UUID DEFAULT NULL,
    p_project_name TEXT DEFAULT NULL,
    p_environment TEXT DEFAULT 'local'
)
RETURNS UUID
LANGUAGE plpgsql
SECURITY DEFINER
AS $$
DECLARE
    log_id UUID;
    user_role TEXT := 'system';
BEGIN
    -- Obtener rol del usuario si se proporciona user_id
    IF p_user_id IS NOT NULL THEN
        SELECT role INTO user_role
        FROM jaosoft_users
        WHERE id = p_user_id AND is_active = true;
    END IF;

    -- Insertar log en tabla de actividades
    INSERT INTO jaosoft_activity_logs (
        agent_name,
        action,
        result,
        level,
        context,
        user_role,
        project_name,
        environment,
        created_at
    )
    VALUES (
        p_agent_name,
        p_action,
        p_result,
        p_level,
        p_context,
        COALESCE(user_role, 'system'),
        p_project_name,
        p_environment,
        NOW()
    )
    RETURNING id INTO log_id;

    -- Si es un error crítico, también registrar en métricas
    IF p_level = 'error' THEN
        INSERT INTO jaosoft_metrics (
            metric_type,
            metric_name,
            metric_value,
            metric_unit,
            project_name,
            metadata
        )
        VALUES (
            'error',
            'system_error',
            1,
            'count',
            p_project_name,
            jsonb_build_object(
                'agent_name', p_agent_name,
                'action', p_action,
                'error_message', p_result,
                'context', p_context,
                'user_id', p_user_id
            )
        );
    END IF;

    RETURN log_id;
END;
$$;

-- ============================================================
-- Funciones auxiliares para logging específico
-- ============================================================

-- Función para logging de proyectos
CREATE OR REPLACE FUNCTION public.log_project_activity(
    p_project_name TEXT,
    p_action TEXT,
    p_result TEXT,
    p_stack TEXT DEFAULT NULL,
    p_user_id UUID DEFAULT NULL
)
RETURNS UUID
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN log_jaosoft_activity(
        'project_manager',
        p_action,
        p_result,
        'info',
        jsonb_build_object('stack', p_stack, 'project_action', true),
        p_user_id,
        p_project_name,
        'local'
    );
END;
$$;

-- Función para logging de usuarios
CREATE OR REPLACE FUNCTION public.log_user_activity(
    p_user_id UUID,
    p_action TEXT,
    p_result TEXT,
    p_target_user TEXT DEFAULT NULL
)
RETURNS UUID
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN log_jaosoft_activity(
        'user_manager',
        p_action,
        p_result,
        'info',
        jsonb_build_object('target_user', p_target_user, 'user_action', true),
        p_user_id,
        NULL,
        'local'
    );
END;
$$;

-- Función para logging de sistema
CREATE OR REPLACE FUNCTION public.log_system_activity(
    p_component TEXT,
    p_action TEXT,
    p_status TEXT,
    p_details JSONB DEFAULT '{}'::jsonb
)
RETURNS UUID
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN log_jaosoft_activity(
        p_component,
        p_action,
        p_status,
        CASE WHEN p_status = 'error' THEN 'error' ELSE 'info' END,
        jsonb_build_object('system_component', p_component, 'details', p_details),
        NULL,
        NULL,
        'local'
    );
END;
$$;

-- ============================================================
-- Permisos para ejecutar las funciones
-- ============================================================
GRANT EXECUTE ON FUNCTION public.log_jaosoft_activity(TEXT, TEXT, TEXT, TEXT, JSONB, UUID, TEXT, TEXT) TO anon, authenticated, service_role;
GRANT EXECUTE ON FUNCTION public.log_project_activity(TEXT, TEXT, TEXT, TEXT, UUID) TO anon, authenticated, service_role;
GRANT EXECUTE ON FUNCTION public.log_user_activity(UUID, TEXT, TEXT, TEXT) TO anon, authenticated, service_role;
GRANT EXECUTE ON FUNCTION public.log_system_activity(TEXT, TEXT, TEXT, JSONB) TO anon, authenticated, service_role;

-- ============================================================
-- Triggers para logging automático
-- ============================================================

-- Trigger para logging automático de cambios en usuarios
CREATE OR REPLACE FUNCTION public.trigger_log_user_changes()
RETURNS TRIGGER AS $$
BEGIN
    IF TG_OP = 'INSERT' THEN
        PERFORM log_user_activity(NEW.id, 'user_created', 'success', NEW.username);
        RETURN NEW;
    ELSIF TG_OP = 'UPDATE' THEN
        PERFORM log_user_activity(NEW.id, 'user_updated', 'success', NEW.username);
        RETURN NEW;
    ELSIF TG_OP = 'DELETE' THEN
        PERFORM log_user_activity(OLD.id, 'user_deleted', 'success', OLD.username);
        RETURN OLD;
    END IF;
    RETURN NULL;
END;
$$ LANGUAGE plpgsql;

-- Aplicar trigger a tabla de usuarios
DROP TRIGGER IF EXISTS log_user_changes_trigger ON jaosoft_users;
CREATE TRIGGER log_user_changes_trigger
    AFTER INSERT OR UPDATE OR DELETE ON jaosoft_users
    FOR EACH ROW EXECUTE FUNCTION trigger_log_user_changes();

-- ============================================================
-- Probar las funciones
-- ============================================================
SELECT 'Funciones de logging ultra avanzado creadas exitosamente' as status;

-- Probar logging básico
SELECT log_jaosoft_activity('system', 'ultra_setup', 'completed', 'info', '{"version": "3.0", "features": ["advanced_logging", "user_management", "remote_cli", "reports", "notifications", "backup"]}'::jsonb);

-- Probar logging de proyecto
SELECT log_project_activity('test_project', 'created', 'success', 'vue-supabase', NULL);

-- Probar logging de sistema
SELECT log_system_activity('database', 'connection_test', 'success', '{"test": true}'::jsonb);
