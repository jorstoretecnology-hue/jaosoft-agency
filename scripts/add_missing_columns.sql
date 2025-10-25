-- ============================================================
-- 🛠️ JaoSoft Agency - Agregar columnas faltantes a tablas existentes
-- Script para extender tablas sin recrearlas
-- ============================================================

-- Agregar columnas faltantes a jaosoft_activity_logs si no existen
DO $$
BEGIN
    -- Agregar columnas si no existen
    IF NOT EXISTS (SELECT 1 FROM information_schema.columns WHERE table_name = 'jaosoft_activity_logs' AND column_name = 'agent_name') THEN
        ALTER TABLE jaosoft_activity_logs ADD COLUMN agent_name VARCHAR(100) DEFAULT 'system';
    END IF;

    IF NOT EXISTS (SELECT 1 FROM information_schema.columns WHERE table_name = 'jaosoft_activity_logs' AND column_name = 'action') THEN
        ALTER TABLE jaosoft_activity_logs ADD COLUMN action VARCHAR(100) DEFAULT 'unknown';
    END IF;

    IF NOT EXISTS (SELECT 1 FROM information_schema.columns WHERE table_name = 'jaosoft_activity_logs' AND column_name = 'result') THEN
        ALTER TABLE jaosoft_activity_logs ADD COLUMN result TEXT DEFAULT 'completed';
    END IF;

    IF NOT EXISTS (SELECT 1 FROM information_schema.columns WHERE table_name = 'jaosoft_activity_logs' AND column_name = 'level') THEN
        ALTER TABLE jaosoft_activity_logs ADD COLUMN level VARCHAR(20) DEFAULT 'info';
    END IF;

    IF NOT EXISTS (SELECT 1 FROM information_schema.columns WHERE table_name = 'jaosoft_activity_logs' AND column_name = 'user_role') THEN
        ALTER TABLE jaosoft_activity_logs ADD COLUMN user_role VARCHAR(20) DEFAULT 'system';
    END IF;

    IF NOT EXISTS (SELECT 1 FROM information_schema.columns WHERE table_name = 'jaosoft_activity_logs' AND column_name = 'environment') THEN
        ALTER TABLE jaosoft_activity_logs ADD COLUMN environment VARCHAR(20) DEFAULT 'local';
    END IF;

    RAISE NOTICE 'Columnas agregadas exitosamente a jaosoft_activity_logs';
END $$;

-- Crear función simple de logging que funcione con la estructura actual
CREATE OR REPLACE FUNCTION public.log_jaosoft_activity_simple(
    p_agent_name TEXT DEFAULT 'system',
    p_action TEXT DEFAULT 'unknown',
    p_result TEXT DEFAULT 'completed',
    p_level TEXT DEFAULT 'info',
    p_context JSONB DEFAULT '{}'::jsonb
)
RETURNS UUID
LANGUAGE plpgsql
AS $$
DECLARE
    log_id UUID;
BEGIN
    INSERT INTO jaosoft_activity_logs (
        agent_name,
        action,
        result,
        level,
        context,
        user_role,
        environment,
        created_at
    )
    VALUES (
        p_agent_name,
        p_action,
        p_result,
        p_level,
        p_context,
        'system',
        'local',
        NOW()
    )
    RETURNING id INTO log_id;

    RETURN log_id;
END;
$$;

-- Dar permisos a la función
GRANT EXECUTE ON FUNCTION public.log_jaosoft_activity_simple(TEXT, TEXT, TEXT, TEXT, JSONB) TO anon, authenticated, service_role;

-- Probar la función
SELECT public.log_jaosoft_activity_simple(
    'system',
    'column_migration',
    'completed',
    'info',
    '{"message": "Columnas agregadas exitosamente", "version": "3.0"}'::jsonb
);

SELECT 'Columnas y función de logging agregadas exitosamente' as status;
