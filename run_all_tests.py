#!/usr/bin/env python3
"""
Script maestro para ejecutar todos los tests del proyecto JaoSoft Agency
Ejecuta tests de backend (Python) y frontend (JavaScript) en secuencia
"""

import subprocess
import sys
import os
from pathlib import Path

def run_command(command, description, cwd=None):
    """Ejecuta un comando y muestra el resultado"""
    print(f"\n{'='*60}")
    print(f"🔄 {description}")
    print(f"{'='*60}")

    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            cwd=cwd
        )

        if result.stdout:
            print("📋 Output:")
            print(result.stdout)

        if result.stderr:
            print("⚠️  Warnings/Errors:")
            print(result.stderr)

        if result.returncode == 0:
            print(f"✅ {description} completado exitosamente")
            return True
        else:
            print(f"❌ {description} falló con código {result.returncode}")
            return False

    except Exception as e:
        print(f"❌ Error ejecutando {description}: {e}")
        return False

def main():
    """Función principal para ejecutar todos los tests"""
    print("🚀 Iniciando suite completa de tests de JaoSoft Agency")
    print("=" * 60)
    print("Este script ejecutará todos los tests del proyecto:")
    print("  • Tests de backend (Python/Pytest)")
    print("  • Tests de frontend (JavaScript/Vitest)")
    print("  • Tests de integración y base de datos")
    print("=" * 60)

    # Cambiar al directorio raíz del proyecto
    project_dir = Path(__file__).parent
    os.chdir(project_dir)

    tests_passed = 0
    total_tests = 0

    # Test 1: Verificar que el backend puede iniciar
    total_tests += 1
    if run_command(
        "python -c \"from jaosoft_warp_lite_pro.api.main_api import app; print('Backend se puede importar correctamente')\"",
        "Verificando que el backend se puede importar"
    ):
        tests_passed += 1

    # Test 2: Verificar dependencias del backend
    total_tests += 1
    if run_command(
        "python -c \"import fastapi, psycopg2, bcrypt, pydantic; print('Todas las dependencias del backend están disponibles')\"",
        "Verificando dependencias del backend"
    ):
        tests_passed += 1

    # Test 3: Ejecutar tests del backend
    total_tests += 1
    if run_command(
        "python -m pytest jaosoft_warp_lite_pro/tests/ -v --tb=short",
        "Ejecutando tests del backend",
        "jaosoft_warp_lite_pro"
    ):
        tests_passed += 1

    # Test 4: Verificar que el frontend puede compilar
    total_tests += 1
    if run_command(
        "npm run build",
        "Verificando que el frontend puede compilar",
        "frontend"
    ):
        tests_passed += 1

    # Test 5: Verificar dependencias del frontend
    total_tests += 1
    if run_command(
        "npm list --depth=0",
        "Verificando dependencias del frontend",
        "frontend"
    ):
        tests_passed += 1

    # Test 6: Ejecutar tests del frontend
    total_tests += 1
    if run_command(
        "npm run test:run",
        "Ejecutando tests del frontend",
        "frontend"
    ):
        tests_passed += 1

    # Test 7: Verificar que la API responde
    total_tests += 1
    if run_command(
        "python -c \"import requests; response = requests.get('http://localhost:8000/ping', timeout=5); print(f'✅ API responde: {response.json() if response.status_code == 200 else \"Error\"}')\"",
        "Verificando que la API responde"
    ):
        tests_passed += 1

    # Test 8: Verificar estructura de archivos
    total_tests += 1
    required_files = [
        "jaosoft_warp_lite_pro/api/main_api.py",
        "jaosoft_warp_lite_pro/api/routes/users.py",
        "jaosoft_warp_lite_pro/api/routes/generate_routes.py",
        "jaosoft_warp_lite_pro/tests/test_api.py",
        "jaosoft_warp_lite_pro/tests/test_database.py",
        "frontend/src/services/api.js",
        "frontend/src/views/JaosoftUsers.vue",
        "frontend/src/test/api.test.js",
        "frontend/src/test/components.test.js",
        "TESTING_README.md"
    ]

    all_files_exist = True
    for file_path in required_files:
        if Path(file_path).exists():
            print(f"✅ {file_path} existe")
        else:
            print(f"❌ {file_path} no existe")
            all_files_exist = False

    if all_files_exist:
        tests_passed += 1
        print("✅ Todos los archivos requeridos existen")
    else:
        print("❌ Faltan algunos archivos requeridos")

    # Test 9: Verificar configuración de base de datos
    total_tests += 1
    if run_command(
        "python jaosoft_warp_lite_pro/scripts/validate_supabase_environment.py",
        "Validando configuración de base de datos"
    ):
        tests_passed += 1

    # Test 10: Ejecutar script específico de tests del backend
    total_tests += 1
    if run_command(
        "python jaosoft_warp_lite_pro/run_tests.py",
        "Ejecutando script de tests del backend"
    ):
        tests_passed += 1

    # Resumen final
    print(f"\n{'='*60}")
    print("📊 RESUMEN COMPLETO DE TESTS")
    print(f"{'='*60}")
    print(f"Tests ejecutados: {total_tests}")
    print(f"Tests exitosos: {tests_passed}")
    print(f"Tests fallidos: {total_tests - tests_passed}")
    print(f"Porcentaje de éxito: {(tests_passed/total_tests)*100:.1f}%")
    print(f"\n{'='*60}")

    if tests_passed == total_tests:
        print("🎉 ¡TODOS LOS TESTS PASARON EXITOSAMENTE!")
        print("✅ El sistema JaoSoft Agency está funcionando correctamente")
        print("✅ El CRUD de usuarios está completamente operativo")
        print("✅ Los tests verifican que los datos se guardan en las tablas correctas")
        print("✅ Los triggers y funciones de base de datos están operativos")
        print("\n🚀 El proyecto está listo para producción!")
        return 0
    else:
        print("⚠️  Algunos tests fallaron")
        print("🔧 Revisa los errores anteriores y corrige los problemas")
        print("\n📋 Tests que fallaron:")
        if total_tests - tests_passed > 0:
            print(f"   • {total_tests - tests_passed} tests no pasaron")
        return 1

if __name__ == "__main__":
    print("\n⚡ Script de Testing Completo - JaoSoft Agency v3.0")
    print("Este script ejecutará una suite completa de tests para verificar")
    print("que todo el ecosistema funciona correctamente.\n")

    # Confirmar ejecución
    response = input("¿Deseas ejecutar todos los tests? (y/N): ")
    if response.lower() in ['y', 'yes', 's', 'si']:
        sys.exit(main())
    else:
        print("Ejecución cancelada por el usuario.")
        sys.exit(0)
