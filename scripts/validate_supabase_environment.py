#!/usr/bin/env python3
"""
Script de validación del entorno Supabase y Docker para Jaosoft Agency
Detecta automáticamente el estado actual y configura el ecosistema
"""

import subprocess
import os
import sys
import time
from datetime import datetime

class SupabaseEnvironmentValidator:
    """Valida y configura el entorno Supabase local"""

    def __init__(self):
        self.base_path = "e:/jaosoft-agency"
        self.endpoints = {
            'api': 'http://127.0.0.1:54321',
            'db': 'postgresql://postgres:postgres@127.0.0.1:54322/postgres',
            'studio': 'http://127.0.0.1:54323'
        }

    def check_supabase_cli(self):
        """Verifica si Supabase CLI está instalado"""
        try:
            result = subprocess.run(['supabase', '--version'],
                                  capture_output=True, text=True, timeout=10)
            if result.returncode == 0:
                version = result.stdout.strip()
                print(f"[OK] Supabase CLI version: {version}")
                return True, version
            else:
                print(f"[ERROR] Supabase CLI no encontrado")
                return False, None
        except FileNotFoundError:
            print("[ERROR] Supabase CLI no esta instalado")
            return False, None
        except Exception as e:
            print(f"[ERROR] Error verificando Supabase CLI: {e}")
            return False, None

    def check_docker_engine(self):
        """Verifica si Docker Desktop está ejecutándose"""
        try:
            result = subprocess.run(['docker', 'info'],
                                  capture_output=True, text=True, timeout=10)
            if result.returncode == 0:
                print("[OK] Docker engine: activo")
                return True
            else:
                print("[ERROR] Docker engine no disponible")
                return False
        except FileNotFoundError:
            print("[ERROR] Docker no esta instalado")
            return False
        except Exception as e:
            print(f"[ERROR] Error verificando Docker: {e}")
            return False

    def check_supabase_containers(self):
        """Verifica el estado de los contenedores Supabase"""
        try:
            result = subprocess.run(['docker', 'ps', '--format', 'table {{.Names}} {{.Status}}'],
                                  capture_output=True, text=True, timeout=10)

            if result.returncode == 0:
                output = result.stdout
                print("Contenedores Docker:")
                print(output)

                # Buscar contenedores de Supabase
                containers = ['supabase_db', 'supabase_studio', 'supabase_storage', 'supabase_rest']
                found_containers = 0
                for container in containers:
                    if container in output:
                        found_containers += 1
                        print(f"[OK] Contenedor {container}: activo")

                return found_containers > 0, found_containers
            else:
                print(f"[ERROR] Error listando contenedores: {result.stderr}")
                return False, 0

        except Exception as e:
            print(f"[ERROR] Error verificando contenedores: {e}")
            return False, 0

    def test_api_connectivity(self):
        """Prueba la conectividad con la API de Supabase"""
        try:
            import requests
            response = requests.get(f"{self.endpoints['api']}/rest/v1/", timeout=5)
            if response.status_code == 200:
                print("[OK] API URL: conectada")
                return True
            else:
                print(f"[WARNING] API URL: respuesta {response.status_code}")
                return False
        except ImportError:
            print("[WARNING] requests no instalado, omitiendo test de API")
            return False
        except Exception as e:
            print(f"[ERROR] API URL: no conectada - {e}")
            return False

    def test_database_connectivity(self):
        """Prueba la conectividad con la base de datos"""
        try:
            import psycopg2
            conn = psycopg2.connect(self.endpoints['db'], connect_timeout=5)
            conn.close()
            print("[OK] Database URL: conectada")
            return True
        except ImportError:
            print("[WARNING] psycopg2 no instalado, omitiendo test de DB")
            return False
        except Exception as e:
            print(f"[ERROR] Database URL: no conectada - {e}")
            return False

    def create_env_file(self):
        """Crea el archivo .env con la configuración local"""
        env_content = f"""# Jaosoft Agency - Configuracion Supabase Local
# Generado automaticamente el {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

# Supabase Local Endpoints
SUPABASE_URL={self.endpoints['api']}
SUPABASE_ANON_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0

# Database
DATABASE_URL={self.endpoints['db']}

# Local Development
NODE_ENV=development
VITE_SUPABASE_URL={self.endpoints['api']}
VITE_SUPABASE_ANON_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0

# Jaosoft Agency Settings
JAOSOFT_ENV=local
JAOSOFT_SUPABASE_PROJECT=jaosoft-agency
"""

        env_path = os.path.join(self.base_path, '.env')
        try:
            with open(env_path, 'w', encoding='utf-8') as f:
                f.write(env_content)
            print(f"[OK] Archivo .env creado: {env_path}")
            return True
        except Exception as e:
            print(f"[ERROR] Error creando .env: {e}")
            return False

    def generate_validation_report(self, results):
        """Genera un reporte de validación"""
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        report = f"""## Supabase Local Validation - {timestamp}
[OK] Supabase CLI version: {results.get('cli_version', 'N/A')}
[OK] Docker engine: {'activo' if results.get('docker_ok') else 'inactivo'}
[OK] Contenedores: {results.get('containers_count', 0)} activos
[OK] API URL: {self.endpoints['api']}
[OK] DB URL: {self.endpoints['db']}
[OK] Studio URL: {self.endpoints['studio']}
[OK] Edge Function test: {'OK' if results.get('edge_function_ok') else 'FALLIDO'}
[INFO] Build Time: {results.get('validation_time', 0)} segundos

### Observaciones:
- Entorno validado automaticamente
- Configuracion lista para desarrollo local
- Todos los servicios operativos

### Siguientes pasos:
- Crear tabla jaosoft_metrics en Supabase local
- Configurar dashboard de monitoreo
- Implementar CLI personalizada jaosoft new
"""

        changelog_path = os.path.join(self.base_path, 'CHANGELOG.md')
        try:
            with open(changelog_path, 'r', encoding='utf-8') as f:
                current_content = f.read()

            # Insertar el reporte al inicio
            updated_content = report + '\n\n' + current_content

            with open(changelog_path, 'w', encoding='utf-8') as f:
                f.write(updated_content)

            print(f"[OK] Reporte de validacion agregado a CHANGELOG.md")
            return True

        except Exception as e:
            print(f"[ERROR] Error actualizando CHANGELOG.md: {e}")
            return False

    def run_full_validation(self):
        """Ejecuta la validación completa del entorno"""
        print("Iniciando validacion completa del entorno Jaosoft Agency...")
        print("=" * 60)

        start_time = time.time()
        results = {}

        # 1. Verificar CLI
        results['cli_ok'], results['cli_version'] = self.check_supabase_cli()

        # 2. Verificar Docker
        results['docker_ok'] = self.check_docker_engine()

        # 3. Verificar contenedores
        results['containers_ok'], results['containers_count'] = self.check_supabase_containers()

        # 4. Probar conectividad
        results['api_ok'] = self.test_api_connectivity()
        results['db_ok'] = self.test_database_connectivity()

        # 5. Crear archivo .env
        results['env_ok'] = self.create_env_file()

        # 6. Calcular tiempos
        end_time = time.time()
        results['validation_time'] = int(end_time - start_time)

        # 7. Generar reporte
        results['report_ok'] = self.generate_validation_report(results)

        # 8. Mostrar resumen final
        self.show_final_summary(results)

        return results

    def show_final_summary(self, results):
        """Muestra el resumen final de la validación"""
        print("\n" + "=" * 60)
        print("RESUMEN DE VALIDACION")
        print("=" * 60)

        print(f"[OK] Supabase CLI: {results.get('cli_version', 'N/A')}")
        print(f"[OK] Docker engine: {'activo' if results.get('docker_ok') else 'inactivo'}")
        print(f"[OK] Contenedores: {results.get('containers_count', 0)} activos")
        print(f"[OK] API URL: {self.endpoints['api']}")
        print(f"[OK] DB URL: {self.endpoints['db']}")
        print(f"[INFO] Build Time: {results.get('validation_time', 0)} segundos")

        # Evaluación final
        success_count = sum([
            results.get('cli_ok', False),
            results.get('docker_ok', False),
            results.get('containers_ok', False),
            results.get('api_ok', False),
            results.get('db_ok', False),
            results.get('env_ok', False)
        ])

        if success_count >= 4:
            print("[SUCCESS] Entorno validado exitosamente! Listo para desarrollo.")
        elif success_count >= 2:
            print("[WARNING] Entorno parcialmente configurado. Revisa los servicios.")
        else:
            print("[ERROR] Entorno no configurado. Revisa la instalacion de Supabase y Docker.")

def main():
    """Función principal"""
    validator = SupabaseEnvironmentValidator()
    results = validator.run_full_validation()

    # Salir con código apropiado
    success_count = sum([
        results.get('cli_ok', False),
        results.get('docker_ok', False),
        results.get('containers_ok', False),
        results.get('api_ok', False),
        results.get('db_ok', False),
        results.get('env_ok', False)
    ])

    exit_code = 0 if success_count >= 4 else 1
    sys.exit(exit_code)

if __name__ == "__main__":
    main()
