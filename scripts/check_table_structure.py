#!/usr/bin/env python3
"""
Script para verificar la estructura de la tabla jaosoft_metrics
"""

import psycopg2
from psycopg2.extras import RealDictCursor

def check_table_structure():
    """Verifica la estructura de la tabla jaosoft_metrics"""

    db_url = "postgresql://postgres:postgres@127.0.0.1:54322/postgres"

    try:
        conn = psycopg2.connect(db_url)
        cursor = conn.cursor(cursor_factory=RealDictCursor)

        # Verificar columnas de la tabla
        cursor.execute("""
            SELECT column_name, data_type, is_nullable, column_default
            FROM information_schema.columns
            WHERE table_name = 'jaosoft_metrics'
            ORDER BY ordinal_position
        """)

        columns = cursor.fetchall()

        print("Estructura de la tabla jaosoft_metrics:")
        print("=" * 50)

        for col in columns:
            print(f"Campo: {col['column_name']}")
            print(f"  Tipo: {col['data_type']}")
            print(f"  Nullable: {col['is_nullable']}")
            print(f"  Default: {col['column_default']}")
            print()

        # Verificar si hay datos
        cursor.execute("SELECT COUNT(*) FROM jaosoft_metrics")
        count = cursor.fetchone()[0]
        print(f"Total de registros: {count}")

        cursor.close()
        conn.close()

        return columns

    except Exception as e:
        print(f"Error verificando estructura: {e}")
        return []

def main():
    print("Verificando estructura de la tabla jaosoft_metrics...")
    columns = check_table_structure()

    if columns:
        print("✅ Verificación completada exitosamente")
    else:
        print("❌ Error en verificación")

if __name__ == "__main__":
    main()
