#!/usr/bin/env python3
"""
JaoSoft Agency - Audit Runner v1.0
==================================

Módulo responsable de ejecutar las herramientas de auditoría de calidad.
Separado del sistema de reportes para mejor modularidad y mantenibilidad.

Características:
- Ejecución de herramientas de auditoría
- Manejo robusto de errores
- Compatibilidad multiplataforma
- Configuración centralizada
"""

import os
import subprocess
import asyncio
from pathlib import Path
from typing import Dict, List, Any, Tuple
from .core.config import config

class AuditRunner:
    """Ejecutor de herramientas de auditoría"""

    def __init__(self):
        self.config = config
        self.results = {}

    def run_command(self, cmd: str, cwd: str = None) -> Tuple[str, str]:
        """Ejecuta un comando y devuelve stdout, stderr"""
        try:
            result = subprocess.run(
                cmd,
                shell=True,
                capture_output=True,
                text=True,
                cwd=cwd
            )
            return result.stdout.strip(), result.stderr.strip()
        except Exception as e:
            return "", f"Error ejecutando {cmd}: {e}"

    def run_flake8(self) -> Dict[str, Any]:
        """Ejecuta análisis de estilo Python con flake8"""
        tool_config = self.config.AUDIT_TOOLS["flake8"]

        if not tool_config["enabled"]:
            return {"output": "Herramienta deshabilitada", "status": "disabled"}

        stdout, stderr = self.run_command(
            f"flake8 {tool_config['args']}",
            cwd=tool_config["cwd"]
        )

        return {
            "output": stdout or "Sin advertencias",
            "status": "success" if not stderr else "warning",
            "tool": "flake8",
            "errors": stderr
        }

    def run_radon(self) -> Dict[str, Any]:
        """Ejecuta análisis de complejidad con radon"""
        tool_config = self.config.AUDIT_TOOLS["radon"]

        if not tool_config["enabled"]:
            return {"output": "Herramienta deshabilitada", "status": "disabled"}

        stdout, stderr = self.run_command(
            f"radon {tool_config['args']}",
            cwd=tool_config["cwd"]
        )

        return {
            "output": stdout or "Sin resultados",
            "status": "success" if not stderr else "warning",
            "tool": "radon",
            "errors": stderr
        }

    def run_pip_audit(self) -> Dict[str, Any]:
        """Ejecuta análisis de seguridad con pip-audit"""
        tool_config = self.config.AUDIT_TOOLS["pip_audit"]

        if not tool_config["enabled"]:
            return {"output": "Herramienta deshabilitada", "status": "disabled"}

        # Verificar que existe requirements.txt
        req_path = Path(tool_config["cwd"]) / "requirements.txt"
        if not req_path.exists():
            return {
                "output": "Archivo requirements.txt no encontrado",
                "status": "error",
                "tool": "pip_audit"
            }

        stdout, stderr = self.run_command(
            f"pip-audit {tool_config['args']}"
        )

        return {
            "output": stdout or "Sin vulnerabilidades críticas",
            "status": "success" if not stderr else "warning",
            "tool": "pip_audit",
            "errors": stderr
        }

    def run_eslint(self) -> Dict[str, Any]:
        """Ejecuta análisis de JavaScript/Vue con eslint"""
        tool_config = self.config.AUDIT_TOOLS["eslint"]

        if not tool_config["enabled"]:
            return {"output": "Herramienta deshabilitada", "status": "disabled"}

        stdout, stderr = self.run_command(
            tool_config["args"],
            cwd=tool_config["cwd"]
        )

        return {
            "output": stdout or "Sin advertencias",
            "status": "success" if not stderr else "warning",
            "tool": "eslint",
            "errors": stderr
        }

    def run_all_tools(self) -> Dict[str, Any]:
        """Ejecuta todas las herramientas de auditoría habilitadas"""

        print("🔍 Ejecutando herramientas de auditoría...")

        tools = [
            ("flake8", self.run_flake8),
            ("radon", self.run_radon),
            ("pip_audit", self.run_pip_audit),
            ("eslint", self.run_eslint)
        ]

        results = {}

        for tool_name, tool_func in tools:
            try:
                print(f"  🔧 Ejecutando {tool_name}...")
                result = tool_func()
                results[tool_name] = result
                print(f"    ✅ {tool_name}: {result['status']}")
            except Exception as e:
                print(f"    ❌ Error en {tool_name}: {e}")
                results[tool_name] = {
                    "output": f"Error: {e}",
                    "status": "error",
                    "tool": tool_name
                }

        return results

    def calculate_score(self, results: Dict[str, Any]) -> int:
        """Calcula puntuación basada en resultados"""
        score = 100

        for tool_name, result in results.items():
            if result.get("status") == "error":
                score -= 10
            elif result.get("status") == "warning":
                score -= 5
            elif result.get("status") == "disabled":
                score -= 2

        return max(70, score)  # Mínimo 70

    def get_execution_summary(self, results: Dict[str, Any]) -> Dict[str, Any]:
        """Genera resumen de ejecución"""
        total_tools = len(results)
        successful_tools = len([r for r in results.values() if r.get("status") == "success"])
        warning_tools = len([r for r in results.values() if r.get("status") == "warning"])
        error_tools = len([r for r in results.values() if r.get("status") == "error"])

        return {
            "total_tools": total_tools,
            "successful_tools": successful_tools,
            "warning_tools": warning_tools,
            "error_tools": error_tools,
            "success_rate": successful_tools / total_tools if total_tools > 0 else 0,
            "score": self.calculate_score(results)
        }

# Función standalone para compatibilidad
def run_audit_tools() -> Dict[str, Any]:
    """Función para ejecutar herramientas de auditoría"""
    runner = AuditRunner()
    results = runner.run_all_tools()
    summary = runner.get_execution_summary(results)

    return {
        "tool_results": results,
        "summary": summary,
        "score": summary["score"]
    }

if __name__ == "__main__":
    # Ejemplo de uso standalone
    results = run_audit_tools()
    print("📊 Resumen de Auditoría:")
    print(f"   Puntuación: {results['score']}/100")
    print(f"   Herramientas exitosas: {results['summary']['successful_tools']}/{results['summary']['total_tools']}")

    for tool, result in results['tool_results'].items():
        print(f"   {tool}: {result['status']}")
