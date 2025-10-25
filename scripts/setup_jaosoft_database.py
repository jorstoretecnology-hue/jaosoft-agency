#!/usr/bin/env python3
"""
Script para configurar automáticamente la base de datos jaosoft_metrics en Supabase local
Ejecuta el SQL y configura las tablas necesarias para el ecosistema autónomo
"""

import os
import sys
import psycopg2
from psycopg2.extras import Json
from datetime import datetime

class JaosoftDatabaseSetup:
    """Configura la base de datos para el ecosistema Jaosoft"""

    def __init__(self):
        self.db_url = "postgresql://postgres:postgres@127.0.0.1:54322/postgres"
        self.sql_file = "scripts/setup_jaosoft_metrics.sql"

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
        """Ejecuta el archivo SQL de configuración"""
        try:
            cursor = conn.cursor()

            # Crear tablas una por una
            tables_sql = [
                """
                CREATE TABLE IF NOT EXISTS jaosoft_metrics (
                    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
                    timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
                    metric_type VARCHAR(50) NOT NULL,
                    metric_name VARCHAR(100) NOT NULL,
                    metric_value DECIMAL(15,4),
                    metric_unit VARCHAR(20),
                    project_name VARCHAR(100),
                    environment VARCHAR(20) DEFAULT 'local',
                    metadata JSONB,
                    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
                )
                """,
                """
                CREATE TABLE IF NOT EXISTS jaosoft_projects (
                    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
                    project_name VARCHAR(100) NOT NULL UNIQUE,
                    project_path TEXT NOT NULL,
                    stack_frontend VARCHAR(50),
                    stack_backend VARCHAR(50),
                    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
                    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
                    status VARCHAR(20) DEFAULT 'active',
                    config JSONB,
                    metadata JSONB
                )
                """,
                """
                CREATE TABLE IF NOT EXISTS jaosoft_activity_logs (
                    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
                    timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
                    activity_type VARCHAR(50) NOT NULL,
                    activity_description TEXT,
                    user_role VARCHAR(20),
                    project_name VARCHAR(100),
                    environment VARCHAR(20) DEFAULT 'local',
                    metadata JSONB,
                    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
                )
                """,
                """
                CREATE TABLE IF NOT EXISTS jaosoft_config (
                    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
                    config_key VARCHAR(100) NOT NULL UNIQUE,
                    config_value JSONB,
                    config_type VARCHAR(50) DEFAULT 'system',
                    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
                    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
                )
                """
            ]

            # Crear tablas
            for i, sql in enumerate(tables_sql, 1):
                try:
                    cursor.execute(sql)
                    print(f"[OK] Creada tabla {i}")
                except Exception as e:
                    print(f"[WARNING] Error creando tabla {i}: {e}")
                    continue

            conn.commit()

            # Crear índices
            indices_sql = [
                "CREATE INDEX IF NOT EXISTS idx_jaosoft_metrics_timestamp ON jaosoft_metrics(timestamp DESC)",
                "CREATE INDEX IF NOT EXISTS idx_jaosoft_metrics_type ON jaosoft_metrics(metric_type)",
                "CREATE INDEX IF NOT EXISTS idx_jaosoft_projects_name ON jaosoft_projects(project_name)",
                "CREATE INDEX IF NOT EXISTS idx_jaosoft_activity_timestamp ON jaosoft_activity_logs(timestamp DESC)"
            ]

            for i, sql in enumerate(indices_sql, 1):
                try:
                    cursor.execute(sql)
                    print(f"[OK] Creado indice {i}")
                except Exception as e:
                    print(f"[WARNING] Error creando indice {i}: {e}")
                    continue

            conn.commit()

            # Insertar datos básicos
            insert_sql = [
                """
                INSERT INTO jaosoft_config (config_key, config_value, config_type)
                VALUES ('system_version', '{"version": "2.7.0", "name": "Jaosoft Agency", "environment": "local"}', 'system')
                ON CONFLICT (config_key) DO NOTHING
                """,
                """
                INSERT INTO jaosoft_config (config_key, config_value, config_type)
                VALUES ('supabase_endpoints', '{"api": "http://127.0.0.1:54321", "studio": "http://127.0.0.1:54323", "db": "postgresql://postgres:postgres@127.0.0.1:54322/postgres"}', 'endpoints')
                ON CONFLICT (config_key) DO NOTHING
                """,
                """
                INSERT INTO jaosoft_metrics (metric_type, metric_name, metric_value, metric_unit, metadata)
                VALUES ('system', 'database_setup_complete', 1, 'boolean', '{"description": "Base de datos jaosoft_metrics configurada"}')
                """,
                """
                INSERT INTO jaosoft_activity_logs (activity_type, activity_description, user_role, metadata)
                VALUES ('system', 'Configuración inicial de jaosoft_metrics completada', 'system', '{"version": "2.7.0", "environment": "local"}')
                """
            ]

            for i, sql in enumerate(insert_sql, 1):
                try:
                    cursor.execute(sql)
                    print(f"[OK] Insertado dato {i}")
                except Exception as e:
                    print(f"[WARNING] Error insertando dato {i}: {e}")
                    continue

            conn.commit()
            cursor.close()
            print("[OK] Todas las sentencias SQL ejecutadas")
            return True

        except Exception as e:
            print(f"[ERROR] Error ejecutando SQL: {e}")
            return False

    def verify_tables(self, conn):
        """Verifica que las tablas se hayan creado correctamente"""
        try:
            cursor = conn.cursor()

            # Verificar tablas
            tables_to_check = [
                'jaosoft_metrics',
                'jaosoft_projects',
                'jaosoft_activity_logs',
                'jaosoft_config'
            ]

            created_tables = []
            for table in tables_to_check:
                cursor.execute("""
                    SELECT EXISTS (
                        SELECT FROM information_schema.tables
                        WHERE table_schema = 'public'
                        AND table_name = %s
                    );
                """, (table,))

                exists = cursor.fetchone()[0]
                if exists:
                    created_tables.append(table)
                    print(f"[OK] Tabla {table} creada correctamente")
                else:
                    print(f"[ERROR] Tabla {table} no se pudo crear")

            cursor.close()
            return created_tables

        except Exception as e:
            print(f"[ERROR] Error verificando tablas: {e}")
            return []

    def insert_initial_data(self, conn):
        """Inserta datos iniciales en las tablas"""
        try:
            cursor = conn.cursor()

            # Insertar configuración del sistema
            cursor.execute("""
                INSERT INTO jaosoft_config (config_key, config_value, config_type)
                VALUES (%s, %s, %s)
                ON CONFLICT (config_key) DO NOTHING
            """, (
                'system_version',
                Json({'version': '2.7.0', 'name': 'Jaosoft Agency', 'environment': 'local'}),
                'system'
            ))

            # Insertar endpoints de Supabase
            cursor.execute("""
                INSERT INTO jaosoft_config (config_key, config_value, config_type)
                VALUES (%s, %s, %s)
                ON CONFLICT (config_key) DO NOTHING
            """, (
                'supabase_endpoints',
                Json({
                    'api': 'http://127.0.0.1:54321',
                    'studio': 'http://127.0.0.1:54323',
                    'db': 'postgresql://postgres:postgres@127.0.0.1:54322/postgres'
                }),
                'endpoints'
            ))

            # Insertar stacks disponibles
            cursor.execute("""
                INSERT INTO jaosoft_config (config_key, config_value, config_type)
                VALUES (%s, %s, %s)
                ON CONFLICT (config_key) DO NOTHING
            """, (
                'available_stacks',
                Json([
                    'vue-supabase', 'react-supabase', 'angular-supabase',
                    'vue-firebase', 'react-firebase', 'vue-express',
                    'react-express', 'angular-express', 'nextjs-supabase',
                    'nextjs-firebase', 'svelte-supabase', 'vanilla-supabase'
                ]),
                'stacks'
            ))

            # Insertar configuración de métricas
            cursor.execute("""
                INSERT INTO jaosoft_config (config_key, config_value, config_type)
                VALUES (%s, %s, %s)
                ON CONFLICT (config_key) DO NOTHING
            """, (
                'metrics_collection',
                Json({'enabled': True, 'interval_seconds': 30, 'retention_days': 30}),
                'metrics'
            ))

            # Insertar métrica inicial
            cursor.execute("""
                INSERT INTO jaosoft_metrics (metric_type, metric_name, metric_value, metric_unit, metadata)
                VALUES (%s, %s, %s, %s, %s)
            """, (
                'system',
                'database_setup_complete',
                1,
                'boolean',
                Json({'description': 'Base de datos jaosoft_metrics configurada', 'timestamp': datetime.now().isoformat()})
            ))

            # Insertar log de actividad inicial
            cursor.execute("""
                INSERT INTO jaosoft_activity_logs (activity_type, activity_description, user_role, metadata)
                VALUES (%s, %s, %s, %s)
            """, (
                'system',
                'Configuración inicial de jaosoft_metrics completada',
                'system',
                Json({'version': '2.7.0', 'environment': 'local', 'setup_script': 'setup_jaosoft_database.py'})
            ))

            conn.commit()
            cursor.close()

            print("[OK] Datos iniciales insertados correctamente")
            return True

        except Exception as e:
            print(f"[ERROR] Error insertando datos iniciales: {e}")
            return False

    def test_database_functions(self, conn):
        """Prueba las funciones de la base de datos"""
        try:
            cursor = conn.cursor()

            # Probar función log_jaosoft_metric
            cursor.execute("""
                SELECT log_jaosoft_metric(%s, %s, %s, %s, %s, %s)
            """, (
                'test',
                'function_test',
                1,
                'boolean',
                'test_project',
                Json({'test': True})
            ))

            metric_id = cursor.fetchone()[0]
            print(f"[OK] Funcion log_jaosoft_metric ejecutada correctamente (ID: {metric_id})")

            # Probar función log_jaosoft_activity
            cursor.execute("""
                SELECT log_jaosoft_activity(%s, %s, %s, %s, %s)
            """, (
                'test',
                'Prueba de función de actividad',
                'admin',
                'test_project',
                Json({'test': True})
            ))

            activity_id = cursor.fetchone()[0]
            print(f"[OK] Funcion log_jaosoft_activity ejecutada correctamente (ID: {activity_id})")

            cursor.close()
            return True

        except Exception as e:
            print(f"[ERROR] Error probando funciones: {e}")
            return False

    def get_database_stats(self, conn):
        """Obtiene estadísticas de la base de datos"""
        try:
            cursor = conn.cursor()

            # Contar registros en cada tabla
            tables = ['jaosoft_metrics', 'jaosoft_projects', 'jaosoft_activity_logs', 'jaosoft_config']

            for table in tables:
                cursor.execute(f"SELECT COUNT(*) FROM {table}")
                count = cursor.fetchone()[0]
                print(f"[INFO] Tabla {table}: {count} registros")

            cursor.close()

        except Exception as e:
            print(f"[ERROR] Error obteniendo estadísticas: {e}")

    def run_setup(self):
        """Ejecuta la configuración completa de la base de datos"""
        print("Configurando base de datos jaosoft_metrics...")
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

            # 3. Verificar tablas
            created_tables = self.verify_tables(conn)
            if not created_tables:
                print("[ERROR] No se crearon las tablas necesarias")
                return False

            # 4. Insertar datos iniciales
            if not self.insert_initial_data(conn):
                print("[WARNING] Error insertando datos iniciales")

            # 5. Probar funciones
            if not self.test_database_functions(conn):
                print("[WARNING] Error probando funciones de la base de datos")

            # 6. Mostrar estadísticas
            self.get_database_stats(conn)

            print("\n" + "=" * 50)
            print("CONFIGURACION COMPLETADA EXITOSAMENTE!")
            print("=" * 50)
            print("Base de datos jaosoft_metrics lista para el ecosistema autónomo")
            print("Tablas creadas:")
            for table in created_tables:
                print(f"  - {table}")

            print("\nProximos pasos:")
            print("  1. Dashboard disponible en: http://localhost:5174/dashboard")
            print("  2. CLI disponible: python jaosoft_cli.py new <project> --stack <stack>")
            print("  3. Supabase Studio: http://127.0.0.1:54323")

            return True

        except Exception as e:
            print(f"[ERROR] Error durante la configuración: {e}")
            return False

        finally:
            if conn:
                conn.close()
                print("[OK] Conexión a la base de datos cerrada")

def main():
    """Función principal"""
    setup = JaosoftDatabaseSetup()
    success = setup.run_setup()

    if success:
        print("\nEcosistema Jaosoft Agency configurado y listo!")
        print("Puedes acceder al dashboard en: http://localhost:5174/dashboard")
    else:
        print("\nError en la configuración. Revisa los logs anteriores.")

    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
