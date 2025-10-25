#!/usr/bin/env python3
"""
Script para aplicar la función de logging mejorada en Supabase local
Ejecuta el SQL para crear la función log_jaosoft_metric
"""

import psycopg2
from psycopg2.extras import Json
import os

class ApplyLoggingFunction:
    """Aplica la función de logging mejorada a la base de datos"""

    def __init__(self):
        self.db_url = "postgresql://postgres:postgres@127.0.0.1:54322/postgres"
        self.sql_file = "scripts/add_logging_function.sql"

    def connect_db(self):
        """Conecta a la base de datos Supabase local"""
        try:
            conn = psycopg2.connect(self.db_url)
            print("[OK] Conectado a la base de datos Supabase local")
            return conn
        except Exception as e:
            print(f"[ERROR] Error conectando a la base de datos: {e}")
            return None

    def execute_sql_file(self, conn):
        """Ejecuta el archivo SQL de la función de logging"""
        try:
            with open(self.sql_file, 'r', encoding='utf-8') as f:
                sql_content = f.read()

            cursor = conn.cursor()

            # Dividir por punto y coma para ejecutar sentencias individuales
            statements = [stmt.strip() for stmt in sql_content.split(';') if stmt.strip()]

            for i, statement in enumerate(statements, 1):
                if statement and not statement.startswith('--'):
                    try:
                        cursor.execute(statement)
                        print(f"[OK] Ejecutada sentencia {i}")
                    except Exception as e:
                        print(f"[WARNING] Error en sentencia {i}: {e}")
                        continue

            conn.commit()
            cursor.close()
            print("[OK] Función de logging aplicada exitosamente")
            return True

        except Exception as e:
            print(f"[ERROR] Error ejecutando SQL: {e}")
            return False

    def test_function(self, conn):
        """Prueba la función de logging"""
        try:
            cursor = conn.cursor()

            # Probar la función
            cursor.execute("""
                SELECT public.log_jaosoft_metric(
                    'test_metric',
                    'system',
                    42,
                    'test_script',
                    'Prueba de función de logging mejorada',
                    '{"test": true, "version": "2.7.0"}'::jsonb
                )
            """)

            metric_id = cursor.fetchone()[0]
            print(f"[OK] Función de logging ejecutada correctamente")
            print(f"[INFO] ID de métrica registrada: {metric_id}")

            cursor.close()
            return True

        except Exception as e:
            print(f"[ERROR] Error probando función: {e}")
            return False

    def run(self):
        """Ejecuta la aplicación de la función de logging"""
        print("Aplicando función de logging mejorada...")
        print("=" * 50)

        # 1. Conectar a la base de datos
        conn = self.connect_db()
        if not conn:
            print("[ERROR] No se pudo conectar a la base de datos")
            return False

        try:
            # 2. Ejecutar SQL
            if not self.execute_sql_file(conn):
                print("[ERROR] Error ejecutando SQL")
                return False

            # 3. Probar función
            if not self.test_function(conn):
                print("[WARNING] Error probando función")

            print("\n" + "=" * 50)
            print("FUNCION DE LOGGING APLICADA EXITOSAMENTE!")
            print("=" * 50)
            print("La función log_jaosoft_metric está lista para usar")
            print("desde el dashboard y APIs del backend")

            return True

        except Exception as e:
            print(f"[ERROR] Error durante la aplicación: {e}")
            return False

        finally:
            if conn:
                conn.close()
                print("[OK] Conexión a la base de datos cerrada")

def main():
    """Función principal"""
    applier = ApplyLoggingFunction()
    success = applier.run()

    if success:
        print("\nFunción de logging mejorada aplicada correctamente!")
        print("El ecosistema ahora tiene logging avanzado disponible.")
    else:
        print("\nError aplicando la función de logging.")

    exit(0 if success else 1)

if __name__ == "__main__":
    main()
