#!/usr/bin/env python3
"""
JaoSoft Agency - Analizador de Código con IA v3.0
===============================================

Integra OpenAI/Claude para análisis avanzado de código y sugerencias de refactorización.
Compatible con el sistema de auditoría de calidad existente y Supabase.

Características:
- Análisis de código con GPT-4/Claude
- Sugerencias específicas de refactorización
- Detección de patrones anti-patterns
- Optimización de performance
- Mejores prácticas de seguridad
- Integración con Supabase para persistencia
"""

import os
import json
import asyncio
from typing import List, Dict, Any, Optional
from pathlib import Path
import re
from datetime import datetime

class AICodeAnalyzer:
    """Analizador de código con integración de IA"""

    def __init__(self):
        self.openai_api_key = os.getenv('OPENAI_API_KEY')
        self.claude_api_key = os.getenv('CLAUDE_API_KEY')
        self.ai_provider = os.getenv('AI_PROVIDER', 'openai')  # 'openai' o 'claude'

        # Configuración de modelos
        self.models = {
            'openai': 'gpt-4',
            'claude': 'claude-3-sonnet-20240229'
        }

        # Patrones de análisis
        self.analysis_patterns = {
            'security': [
                'SQL injection vulnerabilities',
                'XSS vulnerabilities',
                'Authentication bypasses',
                'Authorization issues',
                'Data exposure',
                'Insecure configurations'
            ],
            'performance': [
                'Database N+1 queries',
                'Inefficient algorithms',
                'Memory leaks',
                'Large bundle sizes',
                'Unnecessary re-renders'
            ],
            'architecture': [
                'Code duplication',
                'Large functions/classes',
                'Tight coupling',
                'Missing abstractions',
                'Inconsistent patterns'
            ],
            'maintainability': [
                'Complex conditionals',
                'Long parameter lists',
                'Deep nesting',
                'Poor naming',
                'Missing documentation'
            ]
        }

    async def analyze_codebase(self, codebase_path: str, analysis_type: str = "comprehensive") -> Dict[str, Any]:
        """Analiza el codebase completo con IA"""

        if not self._has_api_access():
            return self._get_fallback_analysis()

        try:
            # Leer archivos del codebase
            code_files = self._get_code_files(codebase_path)

            # Analizar cada archivo
            analysis_results = []

            for file_path in code_files[:10]:  # Limitar a 10 archivos para evitar rate limits
                file_analysis = await self._analyze_file(file_path, analysis_type)
                if file_analysis:
                    analysis_results.append(file_analysis)

            # Generar recomendaciones generales
            recommendations = await self._generate_recommendations(analysis_results, analysis_type)

            return {
                'status': 'success',
                'files_analyzed': len(analysis_results),
                'analysis_type': analysis_type,
                'recommendations': recommendations,
                'detailed_analysis': analysis_results,
                'ai_provider': self.ai_provider,
                'model_used': self.models.get(self.ai_provider, 'unknown')
            }

        except Exception as e:
            print(f"Error en análisis con IA: {e}")
            return self._get_fallback_analysis()

    def _has_api_access(self) -> bool:
        """Verifica si hay acceso a APIs de IA"""
        if self.ai_provider == 'openai':
            return bool(self.openai_api_key)
        elif self.ai_provider == 'claude':
            return bool(self.claude_api_key)
        return False

    def _get_code_files(self, codebase_path: str) -> List[Path]:
        """Obtiene lista de archivos de código para analizar"""
        code_extensions = {'.py', '.js', '.vue', '.ts', '.jsx', '.tsx'}
        code_files = []

        for ext in code_extensions:
            for file_path in Path(codebase_path).rglob(f'*{ext}'):
                # Excluir archivos de test, node_modules, etc.
                if not any(skip in str(file_path) for skip in ['test', 'node_modules', '__pycache__', '.git']):
                    code_files.append(file_path)

        return code_files[:20]  # Limitar para evitar sobrecarga

    async def _analyze_file(self, file_path: Path, analysis_type: str) -> Optional[Dict[str, Any]]:
        """Analiza un archivo individual con IA"""

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                code_content = f.read()

            # Limitar tamaño del archivo
            if len(code_content) > 8000:
                code_content = code_content[:8000] + '...'

            prompt = self._create_analysis_prompt(code_content, analysis_type, file_path)

            if self.ai_provider == 'openai':
                analysis = await self._call_openai(prompt)
            elif self.ai_provider == 'claude':
                analysis = await self._call_claude(prompt)
            else:
                return None

            return {
                'file': str(file_path),
                'file_type': file_path.suffix,
                'analysis': analysis,
                'line_count': len(code_content.split('\n')),
                'character_count': len(code_content)
            }

        except Exception as e:
            print(f"Error analizando {file_path}: {e}")
            return None

    def _create_analysis_prompt(self, code: str, analysis_type: str, file_path: Path) -> str:
        """Crea el prompt para el análisis de IA"""

        base_prompt = f"""
Analiza el siguiente código desde la perspectiva de {analysis_type}.
Archivo: {file_path}

Requisitos del análisis:
1. Identifica problemas de seguridad, performance, arquitectura y mantenibilidad
2. Sugiere refactorizaciones específicas con ejemplos de código
3. Prioriza los problemas más críticos
4. Proporciona soluciones prácticas y accionables

Código a analizar:
```python
{code}
```

Proporciona el análisis en formato JSON con la siguiente estructura:
{{
    "security_issues": [],
    "performance_issues": [],
    "architecture_issues": [],
    "maintainability_issues": [],
    "refactoring_suggestions": [],
    "priority_score": 0-10,
    "estimated_effort": "low|medium|high"
}}
"""

        return base_prompt

    async def _call_openai(self, prompt: str) -> Dict[str, Any]:
        """Llama a la API de OpenAI"""
        try:
            import openai

            openai.api_key = self.openai_api_key
            client = openai.OpenAI()

            response = client.chat.completions.create(
                model=self.models['openai'],
                messages=[
                    {"role": "system", "content": "Eres un experto en análisis de código y refactorización. Proporciona análisis técnicos detallados y sugerencias accionables."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=2000,
                temperature=0.3
            )

            # Parsear respuesta JSON
            analysis_text = response.choices[0].message.content
            return self._parse_ai_response(analysis_text)

        except Exception as e:
            print(f"Error con OpenAI: {e}")
            return self._get_fallback_analysis()

    async def _call_claude(self, prompt: str) -> Dict[str, Any]:
        """Llama a la API de Claude"""
        try:
            import anthropic

            client = anthropic.Anthropic(api_key=self.claude_api_key)

            response = client.messages.create(
                model=self.models['claude'],
                max_tokens=2000,
                temperature=0.3,
                system="Eres un experto en análisis de código y refactorización. Proporciona análisis técnicos detallados y sugerencias accionables.",
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )

            # Parsear respuesta JSON
            analysis_text = response.content[0].text
            return self._parse_ai_response(analysis_text)

        except Exception as e:
            print(f"Error con Claude: {e}")
            return self._get_fallback_analysis()

    def _parse_ai_response(self, response_text: str) -> Dict[str, Any]:
        """Parsea la respuesta de la IA"""
        try:
            # Intentar extraer JSON de la respuesta
            json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())

            # Si no hay JSON, crear estructura básica
            return {
                'security_issues': [],
                'performance_issues': [],
                'architecture_issues': [],
                'maintainability_issues': [],
                'refactoring_suggestions': [response_text],
                'priority_score': 5,
                'estimated_effort': 'medium'
            }

        except Exception as e:
            print(f"Error parseando respuesta IA: {e}")
            return self._get_fallback_analysis()

    async def _generate_recommendations(self, file_analyses: List[Dict], analysis_type: str) -> List[str]:
        """Genera recomendaciones generales basadas en los análisis individuales"""

        if not file_analyses:
            return self._get_fallback_recommendations()

        # Agregar recomendaciones de IA
        recommendations = []

        for analysis in file_analyses:
            if 'refactoring_suggestions' in analysis.get('analysis', {}):
                suggestions = analysis['analysis']['refactoring_suggestions']
                if isinstance(suggestions, list):
                    recommendations.extend(suggestions)
                else:
                    recommendations.append(suggestions)

        # Agregar recomendaciones generales
        recommendations.extend([
            "🔒 Implementar validación de entrada en todos los endpoints de API",
            "📝 Agregar docstrings completos a todas las funciones públicas",
            "🧪 Crear tests unitarios para funciones críticas",
            "🔧 Configurar logging apropiado para producción",
            "📦 Optimizar imports para reducir tiempo de carga",
            "🎯 Implementar manejo de errores consistente"
        ])

        return list(set(recommendations))[:10]  # Máximo 10 recomendaciones únicas

    def _get_fallback_analysis(self) -> Dict[str, Any]:
        """Análisis fallback cuando no hay acceso a IA"""
        return {
            'status': 'fallback',
            'files_analyzed': 0,
            'analysis_type': 'basic',
            'recommendations': self._get_fallback_recommendations(),
            'detailed_analysis': [],
            'ai_provider': 'none',
            'model_used': 'fallback'
        }

    def _get_fallback_recommendations(self) -> List[str]:
        """Recomendaciones fallback"""
        return [
            "Extraer funciones largas en módulos separados",
            "Reducir complejidad en componentes Vue",
            "Evitar duplicación de lógica entre frontend y backend",
            "Agregar docstrings consistentes en servicios Python",
            "Implementar validación de entrada en todos los endpoints",
            "Crear tests unitarios para funciones críticas",
            "Configurar logging apropiado para producción",
            "Optimizar imports para reducir tiempo de carga"
        ]

# Función standalone para usar con el sistema de auditoría existente
async def analyze_with_ai(codebase_path: str = ".", analysis_type: str = "comprehensive") -> List[str]:
    """Función para integrar con el sistema de auditoría existente"""

    analyzer = AICodeAnalyzer()

    if not analyzer._has_api_access():
        print("⚠️  No hay acceso a APIs de IA, usando análisis básico")
        return analyzer._get_fallback_recommendations()

    try:
        result = await analyzer.analyze_codebase(codebase_path, analysis_type)

        if result['status'] == 'success':
            return result['recommendations']
        else:
            return analyzer._get_fallback_recommendations()

    except Exception as e:
        print(f"Error en análisis con IA: {e}")
        return analyzer._get_fallback_recommendations()

if __name__ == "__main__":
    # Ejemplo de uso standalone
    async def main():
        recommendations = await analyze_with_ai(".", "comprehensive")
        print("🤖 Recomendaciones de IA:")
        for i, rec in enumerate(recommendations, 1):
            print(f"{i}. {rec}")

    asyncio.run(main())
