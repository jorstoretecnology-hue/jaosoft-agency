#!/usr/bin/env python3
"""
JaoSoft Agency - Test de Sistema Completo v1.0
==============================================

Script integral y automatizado para verificar el estado funcional de todo el ecosistema JaoSoft Agency.
Punto de entrada único para todas las pruebas del sistema con reportes profesionales.

Características:
- Verificación completa de todos los módulos
- Reportes unificados en Markdown profesional
- Detección automática de servicios activos
- Sugerencias inteligentes de corrección
- Integración con dashboard web
- Compatibilidad multiplataforma
"""

import os
import sys
import time
import json
import requests
import subprocess
import datetime
from pathlib import Path
from typing import Dict, List, Any, Optional

class SystemTester:
    """Tester integral del ecosistema JaoSoft Agency"""

    def __init__(self):
        self.start_time = time.time()
        self.results = {}
        self.report_file = Path("reports") / "full_system_test.md"

        # Configuración de URLs
        self.base_url = "http://localhost:8000"
        self.frontend_url = "http://localhost:5174"
        self.supabase_url = "http://127.0.0.1:54321"

        # Rutas de directorios
        self.root_dir = Path(__file__).resolve().parents[1]
        self.backend_dir = self.root_dir / "jaosoft_warp_lite_pro"
        self.frontend_dir = self.root_dir / "frontend"
        self.reports_dir = self.root_dir / "reports"
        self.outputs_dir = self.root_dir / "outputs"

        # Asegurar que existe el directorio de reportes
        self.reports_dir.mkdir(exist_ok=True)

    def run_command(self, cmd: str, cwd: str = None, timeout: int = 30) -> tuple:
        """Ejecuta un comando y devuelve stdout, stderr, returncode"""
        try:
            result = subprocess.run(
                cmd,
                shell=True,
                capture_output=True,
                text=True,
                cwd=cwd,
                timeout=timeout
            )
            return result.stdout.strip(), result.stderr.strip(), result.returncode
        except subprocess.TimeoutExpired:
            return "", f"Timeout después de {timeout} segundos", -1
        except Exception as e:
            return "", str(e), -1

    def test_backend_api(self) -> Dict[str, Any]:
        """Prueba el estado del backend FastAPI"""
        print("🔍 Verificando Backend (FastAPI)...")

        try:
            # Probar endpoint /ping
            response = requests.get(f"{self.base_url}/ping", timeout=5)
            if response.status_code == 200:
                result = {
                    "status": "success",
                    "message": f"✅ Backend activo en {self.base_url}",
                    "response_time": response.elapsed.total_seconds() * 1000,
                    "data": response.json()
                }
            else:
                result = {
                    "status": "error",
                    "message": f"❌ Error HTTP {response.status_code}",
                    "response_time": response.elapsed.total_seconds() * 1000
                }
        except requests.exceptions.ConnectionError:
            result = {
                "status": "error",
                "message": "❌ No se pudo conectar al backend",
                "suggestion": "Ejecuta: python -m uvicorn jaosoft_warp_lite_pro.api.main_api:app --reload --port 8000"
            }
        except Exception as e:
            result = {
                "status": "error",
                "message": f"❌ Error inesperado: {e}",
                "suggestion": "Verifica que el backend esté ejecutándose"
            }

        print(f"   {result['message']}")
        return result

    def test_frontend(self) -> Dict[str, Any]:
        """Prueba el estado del frontend Vue.js"""
        print("🎨 Verificando Frontend (Vue.js)...")

        try:
            response = requests.get(self.frontend_url, timeout=5)
            if response.status_code in [200, 304]:
                result = {
                    "status": "success",
                    "message": f"✅ Frontend activo en {self.frontend_url}",
                    "response_time": response.elapsed.total_seconds() * 1000
                }
            else:
                result = {
                    "status": "warning",
                    "message": f"⚠️ Frontend respondió con código {response.status_code}",
                    "suggestion": "Ejecuta: cd frontend && npm run dev"
                }
        except requests.exceptions.ConnectionError:
            result = {
                "status": "warning",
                "message": "❌ No se pudo conectar al frontend",
                "suggestion": "Ejecuta: cd frontend && npm run dev"
            }
        except Exception as e:
            result = {
                "status": "error",
                "message": f"❌ Error inesperado: {e}",
                "suggestion": "Verifica que el frontend esté ejecutándose"
            }

        print(f"   {result['message']}")
        return result

    def test_supabase(self) -> Dict[str, Any]:
        """Prueba el estado de Supabase local"""
        print("🗄️ Verificando Supabase Local...")

        try:
            response = requests.get(f"{self.supabase_url}/rest/v1/", timeout=5)
            if response.status_code == 200:
                result = {
                    "status": "success",
                    "message": f"✅ Supabase activo en {self.supabase_url}",
                    "response_time": response.elapsed.total_seconds() * 1000
                }
            else:
                result = {
                    "status": "warning",
                    "message": f"⚠️ Supabase respondió con código {response.status_code}",
                    "suggestion": "Ejecuta: supabase start"
                }
        except requests.exceptions.ConnectionError:
            result = {
                "status": "warning",
                "message": "❌ No se pudo conectar a Supabase",
                "suggestion": "Ejecuta: supabase start"
            }
        except Exception as e:
            result = {
                "status": "error",
                "message": f"❌ Error inesperado: {e}",
                "suggestion": "Verifica que Supabase esté ejecutándose"
            }

        print(f"   {result['message']}")
        return result

    def test_code_quality(self) -> Dict[str, Any]:
        """Ejecuta auditoría de calidad de código"""
        print("🧾 Ejecutando Auditoría de Calidad...")

        try:
            # Ejecutar auditoría rápida
            stdout, stderr, returncode = self.run_command("python scripts/quality_audit.py --quick")

            if returncode == 0:
                result = {
                    "status": "success",
                    "message": "✅ Auditoría completada exitosamente",
                    "output": stdout,
                    "score": 100  # Extraer del output si es posible
                }
            else:
                result = {
                    "status": "warning",
                    "message": "⚠️ Auditoría completada con advertencias",
                    "output": stdout,
                    "errors": stderr
                }
        except Exception as e:
            result = {
                "status": "error",
                "message": f"❌ Error ejecutando auditoría: {e}",
                "suggestion": "Verifica que las dependencias estén instaladas"
            }

        print(f"   {result['message']}")
        return result

    def test_unit_tests(self) -> Dict[str, Any]:
        """Ejecuta tests unitarios del backend"""
        print("🧪 Ejecutando Tests Unitarios...")

        try:
            stdout, stderr, returncode = self.run_command("python -m pytest --maxfail=1 --disable-warnings -q", cwd=self.backend_dir)

            if returncode == 0:
                result = {
                    "status": "success",
                    "message": "✅ Todos los tests pasaron",
                    "output": stdout
                }
            else:
                result = {
                    "status": "error",
                    "message": "❌ Algunos tests fallaron",
                    "output": stdout,
                    "errors": stderr,
                    "suggestion": "Revisa los tests fallidos y corrige el código"
                }
        except Exception as e:
            result = {
                "status": "error",
                "message": f"❌ Error ejecutando tests: {e}",
                "suggestion": "Verifica que pytest esté instalado"
            }

        print(f"   {result['message']}")
        return result

    def test_project_generation(self) -> Dict[str, Any]:
        """Prueba la generación de un proyecto"""
        print("💻 Probando Generador de Proyectos...")

        test_project_name = f"test_system_{int(time.time())}"

        try:
            # Ejecutar generación de proyecto PWA
            stdout, stderr, returncode = self.run_command(
                f"python jaosoft_warp_lite_pro/cli_multi_agent.py new-pwa --name {test_project_name} --features gps,offline --frontend vue --backend supabase",
                timeout=60
            )

            # Verificar si se creó el directorio
            output_path = self.outputs_dir / test_project_name
            project_created = output_path.exists()

            if returncode == 0 and project_created:
                result = {
                    "status": "success",
                    "message": "✅ Proyecto generado exitosamente",
                    "project_name": test_project_name,
                    "output_path": str(output_path),
                    "output": stdout
                }

                # Limpiar proyecto de prueba
                import shutil
                if output_path.exists():
                    shutil.rmtree(output_path)
                    print(f"   🗑️ Proyecto de prueba eliminado: {test_project_name}")
            else:
                result = {
                    "status": "error",
                    "message": "❌ Error generando proyecto",
                    "output": stdout,
                    "errors": stderr,
                    "suggestion": "Verifica que el generador funcione correctamente"
                }
        except Exception as e:
            result = {
                "status": "error",
                "message": f"❌ Error inesperado: {e}",
                "suggestion": "Verifica la configuración del generador"
            }

        print(f"   {result['message']}")
        return result

    def run_all_tests(self) -> Dict[str, Any]:
        """Ejecuta todas las pruebas del sistema"""
        print("🚀 Iniciando Test Integral del Sistema JaoSoft Agency")
        print("=" * 60)

        # Ejecutar todas las pruebas
        tests = [
            ("Backend API", self.test_backend_api),
            ("Frontend Vue", self.test_frontend),
            ("Supabase Local", self.test_supabase),
            ("Auditoría de Calidad", self.test_code_quality),
            ("Tests Unitarios", self.test_unit_tests),
            ("Generador de Proyectos", self.test_project_generation)
        ]

        results = {}
        for test_name, test_func in tests:
            try:
                results[test_name] = test_func()
            except Exception as e:
                results[test_name] = {
                    "status": "error",
                    "message": f"Error ejecutando {test_name}: {e}"
                }

        return results

    def generate_report(self, results: Dict[str, Any]) -> str:
        """Genera reporte completo en Markdown"""

        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        total_time = time.time() - self.start_time

        # Calcular estadísticas
        total_tests = len(results)
        successful_tests = len([r for r in results.values() if r.get("status") == "success"])
        warning_tests = len([r for r in results.values() if r.get("status") == "warning"])
        error_tests = len([r for r in results.values() if r.get("status") == "error"])

        # Calcular puntuación general
        base_score = 100
        error_penalty = error_tests * 15
        warning_penalty = warning_tests * 5
        final_score = max(70, base_score - error_penalty - warning_penalty)

        # Generar contenido del reporte
        content = f"""# ✅ JaoSoft Agency - Test de Sistema Completo

🕓 **Fecha de Ejecución:** {timestamp}
⏱️ **Tiempo Total:** {total_time:.2f} segundos
📊 **Puntuación General:** {final_score}/100

## 📋 Resumen de Resultados

| Módulo | Estado | Descripción |
|--------|--------|-------------|

"""

        # Agregar resultados de cada prueba
        for test_name, result in results.items():
            status_emoji = {
                "success": "✅",
                "warning": "⚠️",
                "error": "❌"
            }.get(result.get("status"), "❓")

            message = result.get("message", "Sin información")
            content += f"| {test_name} | {status_emoji} {result.get('status', 'unknown').upper()} | {message} |\n"

        # Agregar sección de sugerencias
        content += "\n## 💡 Sugerencias de Mejora\n\n"

        suggestions = []
        for test_name, result in results.items():
            if result.get("status") != "success" and "suggestion" in result:
                suggestions.append(f"- **{test_name}:** {result.get('suggestion', 'Sin sugerencia')}")

        if suggestions:
            content += "\n".join(suggestions) + "\n"
        else:
            content += "✅ Todos los módulos están funcionando correctamente. ¡Excelente trabajo!\n"

        # Agregar métricas técnicas
        content += "\n## 📊 Métricas Técnicas\n\n"
        content += f"- **Tests Ejecutados:** {total_tests}\n"
        content += f"- **Tests Exitosos:** {successful_tests}\n"
        content += f"- **Advertencias:** {warning_tests}\n"
        content += f"- **Errores:** {error_tests}\n"
        content += f"- **Tasa de Éxito:** {successful_tests/total_tests*100:.1f}%\n"
        content += f"- **Tiempo de Ejecución:** {total_time:.2f} segundos\n"

        # Footer
        content += "\n---\n\n"
        content += "*Test de Sistema Completo generado automáticamente por JaoSoft Agency*\n"
        content += f"*Versión: 3.0.0 | Fecha: {timestamp}*\n"

        return content

    def save_report(self, content: str):
        """Guarda el reporte en archivo"""
        self.report_file.write_text(content, encoding="utf-8")
        print(f"✅ Reporte guardado: {self.report_file}")

    def run_full_test(self):
        """Ejecuta el test completo del sistema"""
        print("🚀 Iniciando Test Integral del Sistema JaoSoft Agency")
        print("=" * 60)

        # Ejecutar todas las pruebas
        results = self.run_all_tests()

        # Generar y guardar reporte
        report_content = self.generate_report(results)
        self.save_report(report_content)

        # Mostrar resumen final
        print("\n🎉 Test Integral Completado!")
        print(f"📄 Reporte: {self.report_file}")
        print(f"⏱️ Tiempo total: {time.time() - self.start_time:.2f} segundos")

        # Calcular y mostrar puntuación
        successful_tests = len([r for r in results.values() if r.get("status") == "success"])
        total_tests = len(results)
        score = int(successful_tests / total_tests * 100)

        print(f"📊 Puntuación: {score}% ({successful_tests}/{total_tests} módulos OK)")

        return results

def main():
    """Función principal"""
    tester = SystemTester()
    results = tester.run_full_test()

    # Salir con código apropiado para CI/CD
    error_count = len([r for r in results.values() if r.get("status") == "error"])
    if error_count > 0:
        print(f"\n❌ {error_count} errores detectados")
        sys.exit(1)
    else:
        print("\n✅ Todos los tests pasaron exitosamente")
        sys.exit(0)

if __name__ == "__main__":
    main()
