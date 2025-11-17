#!/usr/bin/env python3
"""
JaoSoft Agency - Audit Reporter v1.0
===================================

Módulo responsable de generar reportes de auditoría de calidad.
Separado del sistema de ejecución para mejor modularidad y mantenibilidad.

Características:
- Generación de reportes Markdown profesionales
- Integración con sistema de histórico
- Formateo avanzado de resultados
- Exportación múltiple de formatos
"""

import json
import datetime
from pathlib import Path
from typing import Dict, List, Any
from .core.config import config

class AuditReporter:
    """Generador de reportes de auditoría"""

    def __init__(self):
        self.config = config
        self.report_file = self.config.REPORTS_DIR / "quality_report.md"

    def generate_markdown_report(self, audit_data: Dict[str, Any], ai_suggestions: List[str] = None) -> str:
        """Genera reporte en formato Markdown"""

        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        score = audit_data.get('score', 0)

        # Header del reporte
        content = f"""# 🧩 Reporte de Calidad de Código - {timestamp}

## 📊 Resumen Ejecutivo

- **Puntuación General:** {score}/100
- **Modo de Análisis:** {audit_data.get('mode', 'quick')}
- **Herramientas Ejecutadas:** {len(audit_data.get('tool_results', {}))}
- **Análisis IA:** {'✅ Incluido' if ai_suggestions else '❌ No disponible'}
- **Tiempo de Ejecución:** {audit_data.get('execution_time', 0):.2f} segundos

## 🔍 Resultados por Herramienta

"""

        # Resultados de herramientas
        tool_results = audit_data.get('tool_results', {})
        for tool_name, result in tool_results.items():
            status_emoji = self._get_status_emoji(result.get('status', 'unknown'))
            content += f"### {status_emoji} {tool_name.upper()}\n"
            content += "```\n"
            content += result.get('output', 'Sin resultados')
            content += "\n```\n\n"

        # Sugerencias de IA
        if ai_suggestions:
            content += "## 🤖 Sugerencias de Refactorización (IA)\n\n"
            for i, suggestion in enumerate(ai_suggestions, 1):
                content += f"{i}. {suggestion}\n"
            content += "\n"

        # Métricas adicionales
        content += "## 📈 Métricas de Calidad\n\n"
        content += f"- **Archivos Analizados:** {audit_data.get('files_analyzed', 0)}\n"
        content += f"- **Proveedor IA:** {audit_data.get('ai_provider', 'N/A')}\n"
        content += f"- **Modelo Utilizado:** {audit_data.get('model_used', 'N/A')}\n"
        content += f"- **Versión Python:** {audit_data.get('python_version', 'N/A')}\n\n"

        # Recomendaciones de mejora
        content += "## 💡 Recomendaciones de Mejora\n\n"
        content += self._generate_improvement_recommendations(audit_data)
        content += "\n"

        # Footer
        content += "---\n\n"
        content += f"*Reporte generado automáticamente por JaoSoft Agency v{config.__version__}*\n"
        content += f"*Fecha de generación: {timestamp}*\n"

        return content

    def _get_status_emoji(self, status: str) -> str:
        """Obtiene emoji según el estado"""
        emoji_map = {
            'success': '✅',
            'warning': '⚠️',
            'error': '❌',
            'disabled': '🔌',
            'unknown': '❓'
        }
        return emoji_map.get(status, '❓')

    def _generate_improvement_recommendations(self, audit_data: Dict[str, Any]) -> str:
        """Genera recomendaciones de mejora basadas en resultados"""

        recommendations = []

        # Análisis de resultados
        tool_results = audit_data.get('tool_results', {})

        for tool_name, result in tool_results.items():
            if result.get('status') == 'error':
                recommendations.append(f"🔧 Corregir errores en {tool_name} para mejorar la puntuación")
            elif result.get('status') == 'warning':
                recommendations.append(f"⚠️ Revisar advertencias de {tool_name}")

        # Recomendaciones generales
        recommendations.extend([
            "📝 Mantener la documentación actualizada",
            "🧪 Implementar tests automatizados",
            "🔒 Revisar configuraciones de seguridad",
            "📦 Optimizar dependencias del proyecto",
            "🚀 Considerar migración a versiones más recientes"
        ])

        return '\n'.join(f"- {rec}" for rec in recommendations)

    def save_report(self, content: str, file_path: str = None) -> Path:
        """Guarda el reporte en archivo"""
        if file_path is None:
            file_path = self.report_file

        report_path = Path(file_path)
        report_path.parent.mkdir(parents=True, exist_ok=True)

        report_path.write_text(content, encoding='utf-8')
        print(f"✅ Reporte guardado: {report_path}")

        return report_path

    def generate_html_report(self, audit_data: Dict[str, Any], ai_suggestions: List[str] = None) -> str:
        """Genera reporte en formato HTML"""

        score = audit_data.get('score', 0)
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Determinar color de puntuación
        if score >= 90:
            score_color = "#4caf50"
        elif score >= 70:
            score_color = "#ff9800"
        else:
            score_color = "#f44336"

        html = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Reporte de Calidad - JaoSoft Agency</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }}
        .header {{
            text-align: center;
            margin-bottom: 40px;
            background: rgba(255,255,255,0.1);
            padding: 30px;
            border-radius: 15px;
            backdrop-filter: blur(10px);
        }}
        .score {{
            font-size: 3rem;
            font-weight: bold;
            color: {score_color};
            text-shadow: 0 2px 4px rgba(0,0,0,0.3);
        }}
        .section {{
            background: rgba(255,255,255,0.1);
            margin: 20px 0;
            padding: 20px;
            border-radius: 10px;
            backdrop-filter: blur(5px);
        }}
        .tool-result {{
            margin: 15px 0;
            padding: 15px;
            background: rgba(0,0,0,0.1);
            border-radius: 8px;
            border-left: 4px solid {score_color};
        }}
        .suggestion {{
            background: rgba(102, 126, 234, 0.1);
            padding: 10px;
            margin: 5px 0;
            border-radius: 5px;
            border-left: 3px solid #667eea;
        }}
        .metric {{
            display: inline-block;
            margin: 10px;
            padding: 10px;
            background: rgba(255,255,255,0.1);
            border-radius: 5px;
            min-width: 150px;
            text-align: center;
        }}
        .footer {{
            text-align: center;
            margin-top: 40px;
            opacity: 0.8;
            font-size: 0.9rem;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>🧩 Reporte de Calidad de Código</h1>
        <p>Generado por JaoSoft Agency</p>
        <div class="score">{score}/100</div>
        <p>Fecha: {timestamp}</p>
    </div>

    <div class="section">
        <h2>📊 Métricas Generales</h2>
        <div>
            <div class="metric">
                <strong>Modo</strong><br>
                {audit_data.get('mode', 'N/A')}
            </div>
            <div class="metric">
                <strong>Herramientas</strong><br>
                {len(audit_data.get('tool_results', {}))}
            </div>
            <div class="metric">
                <strong>IA</strong><br>
                {'✅ Sí' if ai_suggestions else '❌ No'}
            </div>
        </div>
    </div>

    <div class="section">
        <h2>🔍 Resultados por Herramienta</h2>
"""

        # Resultados de herramientas
        tool_results = audit_data.get('tool_results', {})
        for tool_name, result in tool_results.items():
            status_emoji = self._get_status_emoji(result.get('status', 'unknown'))
            html += f"""
        <div class="tool-result">
            <h3>{status_emoji} {tool_name.upper()}</h3>
            <pre>{result.get('output', 'Sin resultados')}</pre>
        </div>
"""

        # Sugerencias de IA
        if ai_suggestions:
            html += """
    <div class="section">
        <h2>🤖 Sugerencias de Refactorización</h2>
"""
            for suggestion in ai_suggestions:
                html += f'        <div class="suggestion">{suggestion}</div>\n'

        html += """
    </div>

    <div class="footer">
        <p>Reporte generado automáticamente por JaoSoft Agency</p>
        <p>Sistema de Auditoría de Calidad v2.0</p>
    </div>
</body>
</html>
"""

        return html

    def save_html_report(self, content: str, file_path: str = None) -> Path:
        """Guarda reporte en formato HTML"""
        if file_path is None:
            file_path = self.config.REPORTS_DIR / "quality_report.html"

        report_path = Path(file_path)
        report_path.parent.mkdir(parents=True, exist_ok=True)

        report_path.write_text(content, encoding='utf-8')
        print(f"✅ Reporte HTML guardado: {report_path}")

        return report_path

    def export_reports(self, audit_data: Dict[str, Any], ai_suggestions: List[str] = None) -> Dict[str, Path]:
        """Exporta reportes en múltiples formatos"""

        # Generar contenido Markdown
        markdown_content = self.generate_markdown_report(audit_data, ai_suggestions)

        # Generar contenido HTML
        html_content = self.generate_html_report(audit_data, ai_suggestions)

        # Guardar reportes
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        reports = {}

        # Reporte Markdown
        md_path = self.config.REPORTS_DIR / f"quality_report_{timestamp}.md"
        reports['markdown'] = self.save_report(markdown_content, str(md_path))

        # Reporte HTML
        html_path = self.config.REPORTS_DIR / f"quality_report_{timestamp}.html"
        reports['html'] = self.save_html_report(html_content, str(html_path))

        return reports

# Función standalone para compatibilidad
def generate_audit_report(audit_data: Dict[str, Any], ai_suggestions: List[str] = None) -> str:
    """Función para generar reportes de auditoría"""
    reporter = AuditReporter()
    return reporter.generate_markdown_report(audit_data, ai_suggestions)

def export_audit_reports(audit_data: Dict[str, Any], ai_suggestions: List[str] = None) -> Dict[str, Path]:
    """Función para exportar reportes en múltiples formatos"""
    reporter = AuditReporter()
    return reporter.export_reports(audit_data, ai_suggestions)

if __name__ == "__main__":
    # Ejemplo de uso
    sample_audit = {
        'mode': 'deep',
        'score': 95,
        'files_analyzed': 25,
        'execution_time': 45.2,
        'tool_results': {
            'flake8': {'output': 'Sin advertencias', 'status': 'success'},
            'radon': {'output': 'Complexity: A', 'status': 'success'},
            'eslint': {'output': 'Sin advertencias', 'status': 'success'}
        }
    }

    sample_suggestions = [
        'Extraer funciones largas en módulos separados',
        'Agregar docstrings consistentes',
        'Implementar tests unitarios'
    ]

    reporter = AuditReporter()
    report = reporter.generate_markdown_report(sample_audit, sample_suggestions)
    print("Reporte generado:")
    print(report[:500] + "...")
