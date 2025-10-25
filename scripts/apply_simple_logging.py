#!/usr/bin/env python3
"""
Script simplificado para aplicar función de logging en Supabase local
"""

import psycopg2
import os

def apply_logging_function():
    """Aplica la función de logging simplificada"""

    db_url = "postgresql://postgres:postgres@127.0.0.1:54322/postgres"
    sql_file = "scripts/simple_logging_function.sql"

    try:
        # Conectar a la base de datos
        conn = psycopg2.connect(db_url)
        print("[OK] Conectado a la base de datos")

        # Leer y ejecutar SQL
        with open(sql_file, 'r', encoding='utf-8') as f:
            sql_content = f.read()

        cursor = conn.cursor()

        # Ejecutar el SQL directamente
        cursor.execute(sql_content)

        conn.commit()
        cursor.close()
        conn.close()

        print("[OK] Función de logging aplicada exitosamente")
        return True

    except Exception as e:
        print(f"[ERROR] Error aplicando función: {e}")
        return False

def test_function():
    """Prueba la función de logging"""

    db_url = "postgresql://postgres:postgres@127.0.0.1:54322/postgres"

    try:
        conn = psycopg2.connect(db_url)
        cursor = conn.cursor()

        # Probar la función
        cursor.execute("""
            SELECT public.insert_jaosoft_metric(
                'test_simple_function',
                'system',
                1,
                'python_test',
                'Función de logging simple funcionando correctamente'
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
    print("Aplicando función de logging simplificada...")
    print("=" * 50)

    if apply_logging_function():
        print("\nProbando función...")
        if test_function():
            print("\n" + "=" * 50)
            print("¡FUNCIÓN DE LOGGING LISTA!")
            print("=" * 50)
            print("✅ Función insert_jaosoft_metric creada y funcionando")
            print("✅ Permisos configurados correctamente")
            print("✅ Prueba de funcionamiento exitosa")
            print("\nEl ecosistema ahora tiene logging avanzado disponible")
        else:
            print("\n⚠️ Función creada pero error en prueba")
    else:
        print("\n❌ Error aplicando función de logging")

if __name__ == "__main__":
    main()
