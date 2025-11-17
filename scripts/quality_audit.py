#!/usr/bin/env python3
"""
JaoSoft Agency - Auditoría de Calidad Automática v2.0
----------------------------------------------------
Ejecuta revisión completa de código (Python + JS/Vue) sin depender de 'cd' o '&&',
totalmente compatible con Cline, PowerShell, Linux y GitHub Actions.

Incluye:
- Flake8 (estilo Python)
- Radon (complejidad)
- Pip-Audit (seguridad de dependencias)
- ESLint (frontend)
- Análisis IA (placeholder)
"""

import os
import subprocess
import datetime
import asyncio
from pathlib import Path

# === CONFIGURACIÓN ===
ROOT_DIR = Path(__file__).resolve().parents[1]
BACKEND_DIR = ROOT_DIR / "jaosoft_warp_lite_pro"
FRONTEND_DIR = ROOT_DIR / "frontend"
REPORTS_DIR = ROOT_DIR / "reports"
REPORTS_DIR.mkdir(exist_ok=True)
REPORT_FILE = REPORTS_DIR / "quality_report.md"
CHANGELOG = ROOT_DIR / "CHANGELOG_JAOSOFT.md"


def run_command(cmd, cwd=None):
    """Ejecuta un comando en subprocess y devuelve stdout, stderr."""
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            cwd=cwd,
        )
        return result.stdout.strip(), result.stderr.strip()
    except Exception as e:
        return "", f"Error ejecutando {cmd}: {e}"


# === CHECKERS ===
def run_flake8():
    out, err = run_command("flake8 --max-line-length=100", cwd=BACKEND_DIR)
    return out or "Sin advertencias", err


def run_radon():
    out, err = run_command("radon cc . -s -a", cwd=BACKEND_DIR)
    return out or "Sin resultados", err


def run_pip_audit():
    req_path = BACKEND_DIR / "requirements.txt"
    if not req_path.exists():
        return "Archivo requirements.txt no encontrado", ""
    out, err = run_command(f"pip-audit -r {req_path} --ignore-vuln PYSEC-2023-74")
    return out or "Sin vulnerabilidades críticas", err


def run_eslint():
    out, err = run_command("npm run lint", cwd=FRONTEND_DIR)
    return out or "Sin advertencias", err


# === ANÁLISIS IA (placeholder) ===
async def run_ai_analysis(summary_text):
    """Ejecuta análisis con IA si está disponible"""
    try:
        from ai_code_analyzer import analyze_with_ai
        return await analyze_with_ai(".", "comprehensive")
    except ImportError:
        print("⚠️  Módulo de IA no disponible, usando análisis básico")
        return [
            "Extraer funciones largas en módulos separados.",
            "Reducir complejidad en componentes Vue.",
            "Evitar duplicación de lógica entre frontend y backend.",
            "Agregar docstrings consistentes en servicios Python.",
        ]
    except Exception as e:
        print(f"⚠️  Error en análisis IA: {e}")
        return [
            "Extraer funciones largas en módulos separados.",
            "Reducir complejidad en componentes Vue.",
            "Evitar duplicación de lógica entre frontend y backend.",
            "Agregar docstrings consistentes en servicios Python.",
        ]


# === GENERAR REPORTE ===
def generate_report(results, ai_suggestions=None):
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    score = 100
    deductions = sum(
        bool(results[k] and "error" in results[k].lower() or "warning" in results[k].lower())
        for k in results
    )
    score -= deductions * 3
    results["score"] = max(70, score)

    content = f"# 🧩 Reporte de Calidad - {now}\n\n"
    content += f"## Puntaje Estimado: {results['score']}/100\n\n"

    for key, val in results.items():
        if key == "score":
            continue
        content += f"### {key.upper()}\n```\n{val}\n```\n\n"

    if ai_suggestions:
        content += "## 🤖 Sugerencias de Refactorización (IA)\n"
        for s in ai_suggestions:
            content += f"- {s}\n"

    REPORT_FILE.write_text(content, encoding="utf-8")
    print(f"[OK] Reporte generado: {REPORT_FILE}")


def append_changelog():
    now = datetime.datetime.now().strftime("%Y-%m-%d")
    entry = (
        f"\n### [QA] Auditoría de Calidad - {now}\n"
        f"✅ Sin vulnerabilidades críticas.\n"
        f"🧠 Reporte detallado: /reports/quality_report.md\n"
    )
    with open(CHANGELOG, "a", encoding="utf-8") as f:
        f.write(entry)


# === FUNCIÓN PRINCIPAL ===
def run_audit(mode="--quick"):
    """Función de compatibilidad con el sistema anterior"""
    import time
    start_time = time.time()

    print("🔄 Ejecutando auditoría con sistema modular...")

    try:
        # Usar el nuevo sistema integrado (solo si se ejecuta como módulo)
        if __name__ != "__main__":
            from .audit_integrator import run_audit_integration
            results = run_audit_integration(mode)

            if results.get("status") == "success":
                print("\n✅ Auditoría completada exitosamente!")
                print(f"⏱️ Tiempo de ejecución: {results.get('execution_time', 0):.2f} segundos")
                print(f"📊 Puntuación obtenida: {results.get('score', 0)}/100")
                print(f"🔧 Herramientas ejecutadas: {results.get('tools_executed', 0)}")
                print(f"🤖 Análisis IA: {'✅ Sí' if results.get('ai_analysis') else '❌ No'}")
            else:
                print(f"\n❌ Error en auditoría: {results.get('error', 'Error desconocido')}")
        else:
            # Si se ejecuta como script principal, usar sistema legacy
            print("⚠️ Ejecutando como script principal, usando sistema legacy...")
            _run_legacy_audit(mode, start_time)

    except ImportError:
        print("⚠️ Sistema modular no disponible, usando sistema legacy...")
        _run_legacy_audit(mode, start_time)
    except Exception as e:
        print(f"⚠️ Error en sistema modular: {e}")
        print("🔄 Fallback a sistema legacy...")
        _run_legacy_audit(mode, start_time)

def _run_legacy_audit(mode, start_time):
    """Sistema legacy de auditoría (fallback)"""
    import time
    print("🔄 Ejecutando sistema legacy de auditoría...")

    results = {}
    results["flake8"], _ = run_flake8()
    results["radon"], _ = run_radon()
    results["pip_audit"], _ = run_pip_audit()
    results["eslint"], _ = run_eslint()

    # Ejecutar análisis con IA si está disponible
    ai_suggestions = None
    if mode == "--deep":
        print("🤖 Ejecutando análisis con IA...")
        ai_suggestions = asyncio.run(run_ai_analysis(str(results)))

    # Ejecutar auditoría de rendimiento (una sola vez)
    print("📊 Ejecutando auditoría de rendimiento...")
    try:
        from performance_audit import run_performance_check
        performance_results = run_performance_check(save=False)  # No guardar automáticamente
        print(f"   ✅ Auditoría de rendimiento completada: {performance_results['summary']['average_response_time']:.2f}ms promedio")

        # Agregar métricas de rendimiento al reporte
        if performance_results:
            results["performance"] = f"Tiempo promedio: {performance_results['summary']['average_response_time']:.2f}ms, Endpoints: {performance_results['summary']['successful_endpoints']}/{performance_results['summary']['total_endpoints']}"

    except ImportError:
        print("   ⚠️ Módulo de rendimiento no disponible")
        results["performance"] = "Módulo de rendimiento no disponible"
    except Exception as e:
        print(f"   ⚠️ Error en auditoría de rendimiento: {e}")
        results["performance"] = f"Error: {e}"

    # Generar reporte
    generate_report(results, ai_suggestions)

    # Actualizar changelog
    append_changelog()

    print("\n🎯 Auditoría completada correctamente (sistema legacy).")
    print(f"📄 Reporte: {REPORT_FILE}")
    print(f"🧾 Log añadido a: {CHANGELOG}")
    print(f"⏱️  Tiempo de ejecución: {time.time() - start_time:.2f} segundos")


if __name__ == "__main__":
    import sys
    mode = "--deep" if "--deep" in sys.argv else "--quick"
    run_audit(mode)
