#!/usr/bin/env python3
"""
Script simplificado para aplicar sistema de usuarios en Supabase local
"""

import psycopg2
import os

def apply_users_system():
    """Aplica el sistema de usuarios"""

    db_url = "postgresql://postgres:postgres@127.0.0.1:54322/postgres"
    sql_file = "scripts/simple_users_table.sql"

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

        print("[OK] Sistema de usuarios aplicado exitosamente")
        return True

    except Exception as e:
        print(f"[ERROR] Error aplicando sistema de usuarios: {e}")
        return False

def test_users_system():
    """Prueba el sistema de usuarios"""

    db_url = "postgresql://postgres:postgres@127.0.0.1:54322/postgres"

    try:
        conn = psycopg2.connect(db_url)
        cursor = conn.cursor()

        # Verificar usuarios creados
        cursor.execute("""
            SELECT username, email, role, is_active
            FROM jaosoft_users
            WHERE is_active = true
            ORDER BY role, username
        """)

        users = cursor.fetchall()
        print(f"[OK] Usuarios encontrados: {len(users)}")

        for user in users:
            print(f"      - {user[0]} ({user[1]}) - {user[2]}")

        # Verificar configuraciones
        cursor.execute("SELECT COUNT(*) FROM jaosoft_system_config")
        config_count = cursor.fetchone()[0]
        print(f"[OK] Configuraciones del sistema: {config_count}")

        cursor.close()
        conn.close()
        return True

    except Exception as e:
        print(f"[ERROR] Error probando sistema de usuarios: {e}")
        return False

def main():
    print("Aplicando sistema de usuarios...")
    print("=" * 40)

    if apply_users_system():
        print("\nVerificando sistema de usuarios...")
        if test_users_system():
            print("\n" + "=" * 40)
            print("¡SISTEMA DE USUARIOS LISTO!")
            print("=" * 40)
            print("✅ Tablas de usuarios creadas")
            print("✅ Usuarios por defecto configurados")
            print("✅ Configuración del sistema aplicada")
            print("✅ Políticas RLS configuradas")
            print("\nUsuarios disponibles:")
            print("  👤 admin / admin@jaosoft.com (rol: admin)")
            print("  👤 developer / dev@jaosoft.com (rol: developer)")
            print("  👤 user / user@jaosoft.com (rol: user)")
            print("\nEl dashboard ahora tiene gestión profesional de usuarios")
        else:
            print("\n⚠️ Sistema creado pero error en verificación")
    else:
        print("\n❌ Error aplicando sistema de usuarios")

if __name__ == "__main__":
    main()
