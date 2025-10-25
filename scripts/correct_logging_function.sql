-- ============================================================
-- 🧠 JaoSoft Agency - Función de Logging Correcta
-- Usa los campos correctos de la tabla jaosoft_metrics
-- ============================================================

CREATE OR REPLACE FUNCTION public.log_jaosoft_metric(
    p_metric_type TEXT,
    p_metric_name TEXT,
    p_metric_value DECIMAL DEFAULT 1,
    p_metric_unit TEXT DEFAULT 'count',
    p_project_name TEXT DEFAULT NULL,
    p_metadata JSONB DEFAULT '{}'::jsonb
)
RETURNS UUID
LANGUAGE plpgsql
AS $$
DECLARE
    metric_id UUID;
BEGIN
    INSERT INTO public.jaosoft_metrics (
        metric_type,
        metric_name,
        metric_value,
        metric_unit,
        project_name,
        metadata,
        created_at
    )
    VALUES (
        p_metric_type,
        p_metric_name,
        p_metric_value,
        p_metric_unit,
        p_project_name,
        p_metadata,
        NOW()
    )
    RETURNING id INTO metric_id;

    RETURN metric_id;
END;
$$;

-- ============================================================
-- Permisos para ejecutar desde API o servicios
-- ============================================================
GRANT EXECUTE ON FUNCTION public.log_jaosoft_metric(TEXT, TEXT, DECIMAL, TEXT, TEXT, JSONB)
TO anon, authenticated, service_role;

-- ============================================================
-- Probar la función
-- ============================================================
SELECT public.log_jaosoft_metric(
    'system',
    'function_test',
    1,
    'count',
    'test_project',
    '{"test": true, "version": "2.7.0"}'::jsonb
);
