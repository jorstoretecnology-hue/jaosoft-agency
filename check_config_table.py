#!/usr/bin/env python3
"""
Script temporal para verificar la estructura de la tabla jaosoft_config
"""

import psycopg2
from psycopg2.extras import RealDictCursor

db_url = "postgresql://postgres:postgres@127.0.0.1:54322/postgres"

try:
    conn = psycopg2.connect(db_url)
    cursor = conn.cursor(cursor_factory=RealDictCursor)

    cursor.execute("""
        SELECT column_name, data_type, is_nullable, column_default
        FROM information_schema.columns
        WHERE table_name = 'jaosoft_config'
        ORDER BY ordinal_position
    """)

    columns = cursor.fetchall()

    print("Estructura de la tabla jaosoft_config:")
    print("=" * 50)

    for col in columns:
        print(f"Campo: {col['column_name']}")
        print(f"  Tipo: {col['data_type']}")
        print(f"  Nullable: {col['is_nullable']}")
        print(f"  Default: {col['column_default']}")
        print()

    # Verificar si hay datos de usuarios
    cursor.execute("SELECT COUNT(*) FROM jaosoft_config WHERE tipo = 'user'")
    count = cursor.fetchone()[0]
    print(f"Total de usuarios: {count}")

    cursor.close()
    conn.close()

except Exception as e:
    print(f"Error: {e}")
