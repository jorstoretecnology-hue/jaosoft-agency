-- ============================================================
-- 🧠 JaoSoft Agency - Función de Logging Simple
-- ============================================================

-- Crear función simple para insertar métricas
CREATE OR REPLACE FUNCTION public.insert_jaosoft_metric(
    p_metric_name TEXT,
    p_category TEXT,
    p_value INTEGER DEFAULT 1,
    p_source TEXT DEFAULT 'system',
    p_description TEXT DEFAULT 'Métrica registrada automáticamente'
)
RETURNS UUID
LANGUAGE plpgsql
AS $$
DECLARE
    metric_id UUID;
BEGIN
    INSERT INTO public.jaosoft_metrics (
        metric_name,
        category,
        value,
        source,
        description,
        created_at
    )
    VALUES (
        p_metric_name,
        p_category,
        p_value,
        p_source,
        p_description,
        NOW()
    )
    RETURNING id INTO metric_id;

    RETURN metric_id;
END;
$$;

-- Dar permisos
GRANT EXECUTE ON FUNCTION public.insert_jaosoft_metric(TEXT, TEXT, INTEGER, TEXT, TEXT)
TO anon, authenticated, service_role;

-- Probar la función
SELECT public.insert_jaosoft_metric(
    'function_test',
    'system',
    1,
    'sql_test',
    'Función de logging simple creada exitosamente'
);
