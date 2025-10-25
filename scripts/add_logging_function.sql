-- ============================================================
-- 🧠 JaoSoft Agency - Función log_jaosoft_metric()
-- Registra una métrica personalizada en la tabla jaosoft_metrics
-- ============================================================

CREATE OR REPLACE FUNCTION public.log_jaosoft_metric(
    p_metric_name TEXT,
    p_category TEXT,
    p_value INTEGER,
    p_source TEXT,
    p_description TEXT,
    p_extra JSONB DEFAULT '{}'::jsonb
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
        extra,
        created_at
    )
    VALUES (
        p_metric_name,
        p_category,
        p_value,
        p_source,
        p_description,
        p_extra,
        NOW()
    )
    RETURNING id INTO metric_id;

    RETURN metric_id;
END;
$$;

-- ============================================================
-- Permisos para ejecutar desde API o servicios
-- ============================================================
GRANT EXECUTE ON FUNCTION public.log_jaosoft_metric(TEXT, TEXT, INTEGER, TEXT, TEXT, JSONB)
TO anon, authenticated, service_role;

-- ============================================================
-- Probar la función
-- ============================================================
SELECT 'Función log_jaosoft_metric creada exitosamente' as status;
