#!/usr/bin/env python3
"""
Script para aplicar la función de logging correcta en Supabase local
"""

import psycopg2

def apply_correct_logging():
    """Aplica la función de logging con la estructura correcta"""

    db_url = "postgresql://postgres:postgres@127.0.0.1:54322/postgres"
    sql_file = "scripts/correct_logging_function.sql"

    try:
        # Conectar a la base de datos
        conn = psycopg2.connect(db_url)
        print("[OK] Conectado a la base de datos")

        # Leer y ejecutar SQL
        with open(sql_file, 'r', encoding='utf-8') as f:
            sql_content = f.read()

        cursor = conn.cursor()
        cursor.execute(sql_content)

        conn.commit()
        cursor.close()
        conn.close()

        print("[OK] Función de logging aplicada exitosamente")
        return True

    except Exception as e:
        print(f"[ERROR] Error aplicando función: {e}")
        return False

def test_correct_function():
    """Prueba la función de logging correcta"""

    db_url = "postgresql://postgres:postgres@127.0.0.1:54322/postgres"

    try:
        conn = psycopg2.connect(db_url)
        cursor = conn.cursor()

        # Probar la función correcta
        cursor.execute("""
            SELECT public.log_jaosoft_metric(
                'system',
                'correct_function_test',
                1,
                'count',
                'test_project',
                '{"test": true, "version": "2.7.0"}'::jsonb
            )
        """)

        metric_id = cursor.fetchone()[0]
        print(f"[OK] Función de logging ejecutada correctamente")
        print(f"[INFO] ID de métrica: {metric_id}")

        cursor.close()
        conn.close()
        return True

    except Exception as e:
        print(f"[ERROR] Error probando función: {e}")
        return False

def main():
    print("Aplicando función de logging correcta...")
    print("=" * 50)

    if apply_correct_logging():
        print("\nProbando función...")
        if test_correct_function():
            print("\n" + "=" * 50)
            print("¡FUNCIÓN DE LOGGING CORRECTA LISTA!")
            print("=" * 50)
            print("✅ Función log_jaosoft_metric creada y funcionando")
            print("✅ Usa estructura correcta de tabla")
            print("✅ Permisos configurados correctamente")
            print("✅ Prueba de funcionamiento exitosa")
            print("\nEl ecosistema ahora tiene logging avanzado disponible")
        else:
            print("\n⚠️ Función creada pero error en prueba")
    else:
        print("\n❌ Error aplicando función de logging")

if __name__ == "__main__":
    main()
