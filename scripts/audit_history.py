#!/usr/bin/env python3
"""
JaoSoft Agency - Histórico de Auditorías con Supabase v3.0
========================================================

Sistema de base de datos para trackear el histórico de auditorías de calidad,
seguimiento de métricas y evolución del código a lo largo del tiempo usando Supabase.

Características:
- Base de datos Supabase para auditorías históricas
- Métricas de evolución de calidad
- Reportes de tendencias
- Integración con el sistema de auditoría existente
- Sincronización con servicios de IA
"""

import os
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
from supabase import create_client, Client

class AuditHistoryManager:
    """Gestor del histórico de auditorías con Supabase"""

    def __init__(self):
        self.supabase_url = os.getenv("SUPABASE_URL")
        self.supabase_key = os.getenv("SUPABASE_KEY")

        if not self.supabase_url or not self.supabase_key:
            print("⚠️  Variables de entorno de Supabase no configuradas")
            self.client = None
        else:
            self.client: Client = create_client(self.supabase_url, self.supabase_key)

    def is_connected(self) -> bool:
        """Verifica si hay conexión con Supabase"""
        return self.client is not None

    def save_audit_run(self, audit_data: Dict[str, Any]) -> Optional[str]:
        """Guarda una ejecución de auditoría en Supabase"""

        if not self.is_connected():
            print("❌ No hay conexión con Supabase")
            return None

        try:
            # Preparar datos para Supabase
            audit_record = {
                "created_at": datetime.now().isoformat(),
                "score": audit_data.get("score", 0),
                "mode": audit_data.get("mode", "quick"),
                "summary": f"Auditoría {audit_data.get('mode', 'quick')} - Puntuación: {audit_data.get('score', 0)}/100",
                "ai_recommendations": audit_data.get("recommendations", []),
                "flake8": audit_data.get("tool_results", {}).get("flake8", {}).get("output", ""),
                "radon": audit_data.get("tool_results", {}).get("radon", {}).get("output", ""),
                "eslint": audit_data.get("tool_results", {}).get("eslint", {}).get("output", ""),
                "pip_audit": audit_data.get("tool_results", {}).get("pip_audit", {}).get("output", ""),
                "metadata": audit_data.get("metadata", {})
            }

            # Insertar en Supabase
            response = self.client.table("quality_audits").insert(audit_record).execute()

            if response.data:
                audit_id = response.data[0]["id"]
                print(f"✅ Auditoría guardada en Supabase con ID: {audit_id}")
                return audit_id
            else:
                print("❌ Error guardando auditoría en Supabase")
                return None

        except Exception as e:
            print(f"❌ Error guardando auditoría en Supabase: {e}")
            return None

    def get_audit_history(self, limit: int = 50) -> List[Dict[str, Any]]:
        """Obtiene el histórico de auditorías de Supabase"""

        if not self.is_connected():
            return []

        try:
            response = self.client.table("quality_audits").select("*").order("created_at", desc=True).limit(limit).execute()

            if response.data:
                return response.data
            else:
                return []

        except Exception as e:
            print(f"❌ Error obteniendo auditorías de Supabase: {e}")
            return []

    def get_quality_trends(self, days: int = 30) -> Dict[str, Any]:
        """Obtiene tendencias de calidad de los últimos días"""

        if not self.is_connected():
            return {"error": "No hay conexión con Supabase"}

        try:
            # Calcular fecha de inicio
            start_date = datetime.now() - timedelta(days=days)
            start_date_iso = start_date.isoformat()

            # Consulta con filtro de fecha
            response = self.client.table("quality_audits").select("*").gte("created_at", start_date_iso).order("created_at", desc=True).execute()

            if not response.data:
                return {"error": "No hay datos de auditorías en el período especificado"}

            audits = response.data

            # Calcular métricas
            scores = [audit["score"] for audit in audits]
            modes = [audit["mode"] for audit in audits]

            trends = {
                "total_audits": len(audits),
                "average_score": sum(scores) / len(scores) if scores else 0,
                "min_score": min(scores) if scores else 0,
                "max_score": max(scores) if scores else 0,
                "quick_audits": modes.count("quick"),
                "deep_audits": modes.count("deep"),
                "period_days": days,
                "start_date": start_date_iso,
                "end_date": datetime.now().isoformat()
            }

            # Calcular tendencia
            if len(scores) >= 2:
                trends["improvement_trend"] = scores[0] - scores[-1]  # Comparar primera vs última

            return trends

        except Exception as e:
            return {"error": f"Error obteniendo tendencias: {e}"}

    def get_recommendations_status(self) -> Dict[str, Any]:
        """Obtiene el estado de las recomendaciones"""

        if not self.is_connected():
            return {"error": "No hay conexión con Supabase"}

        try:
            # Obtener todas las recomendaciones
            response = self.client.table("quality_audits").select("ai_recommendations").not_.is_("ai_recommendations", "null").execute()

            all_recommendations = []
            seen_recommendations = set()

            for audit in response.data:
                recommendations = audit.get("ai_recommendations", [])
                for rec in recommendations:
                    if rec not in seen_recommendations:
                        all_recommendations.append({
                            "recommendation": rec,
                            "source": "ai_analysis",
                            "priority": "medium"
                        })
                        seen_recommendations.add(rec)

            return {
                "total_recommendations": len(all_recommendations),
                "unique_recommendations": len(set(rec["recommendation"] for rec in all_recommendations)),
                "pending_recommendations": all_recommendations[:10]  # Máximo 10
            }

        except Exception as e:
            return {"error": f"Error obteniendo recomendaciones: {e}"}

    def create_audit_tables(self) -> bool:
        """Crea las tablas necesarias en Supabase (si no existen)"""

        if not self.is_connected():
            print("❌ No hay conexión con Supabase")
            return False

        try:
            # Crear tabla quality_audits
            create_table_sql = """
            CREATE TABLE IF NOT EXISTS quality_audits (
                id uuid DEFAULT gen_random_uuid() PRIMARY KEY,
                created_at timestamptz DEFAULT now(),
                score integer NOT NULL,
                mode text NOT NULL,
                summary text,
                ai_recommendations jsonb,
                flake8 text,
                radon text,
                eslint text,
                pip_audit text,
                metadata jsonb
            );

            -- Crear índices para mejor performance
            CREATE INDEX IF NOT EXISTS idx_quality_audits_created_at ON quality_audits(created_at DESC);
            CREATE INDEX IF NOT EXISTS idx_quality_audits_score ON quality_audits(score DESC);
            CREATE INDEX IF NOT EXISTS idx_quality_audits_mode ON quality_audits(mode);
            """

            # Ejecutar SQL
            self.client.rpc("execute_sql", {"sql": create_table_sql}).execute()

            print("✅ Tablas de auditoría creadas en Supabase")
            return True

        except Exception as e:
            print(f"❌ Error creando tablas en Supabase: {e}")
            return False

    def get_audit_stats(self) -> Dict[str, Any]:
        """Obtiene estadísticas generales de auditorías"""

        if not self.is_connected():
            return {"error": "No hay conexión con Supabase"}

        try:
            # Obtener estadísticas básicas
            response = self.client.table("quality_audits").select("score", count="exact").execute()

            if not response.data:
                return {"total_audits": 0, "average_score": 0}

            audits = response.data
            scores = [audit["score"] for audit in audits]

            stats = {
                "total_audits": len(audits),
                "average_score": sum(scores) / len(scores) if scores else 0,
                "min_score": min(scores) if scores else 0,
                "max_score": max(scores) if scores else 0,
                "last_audit": audits[0]["created_at"] if audits else None
            }

            return stats

        except Exception as e:
            return {"error": f"Error obteniendo estadísticas: {e}"}

    def generate_history_report(self) -> str:
        """Genera un reporte del histórico de auditorías"""

        history = self.get_audit_history(20)
        trends = self.get_quality_trends(30)
        rec_status = self.get_recommendations_status()

        report = f"""# 📈 Histórico de Auditorías de Calidad

## 📊 Resumen General
- **Total de auditorías:** {len(history)}
- **Puntuación promedio:** {trends.get('average_score', 0)".1f"}/100
- **Tendencia de mejora:** {trends.get('improvement_trend', 0)".1f"} puntos
- **Recomendaciones totales:** {rec_status.get('total_recommendations', 0)}

## 📈 Tendencias Recientes (Últimos 30 días)
- **Auditorías ejecutadas:** {trends.get('total_audits', 0)}
- **Fechas analizadas:** {len(history)}

## 🎯 Estado de Recomendaciones
- **Recomendaciones únicas:** {rec_status.get('unique_recommendations', 0)}
- **Recomendaciones pendientes:** {len(rec_status.get('pending_recommendations', []))}

"""

        if rec_status.get('pending_recommendations'):
            report += "\n## 📋 Principales Recomendaciones\n"
            for rec in rec_status['pending_recommendations'][:5]:
                report += f"- {rec['recommendation'][:100]}...\n"

        return report

# Funciones de utilidad para integración
def save_audit_to_history(audit_data: Dict[str, Any]) -> Optional[str]:
    """Guarda una auditoría en el histórico"""
    manager = AuditHistoryManager()
    return manager.save_audit_run(audit_data)

def get_audit_history(limit: int = 20) -> List[Dict[str, Any]]:
    """Obtiene el histórico de auditorías"""
    manager = AuditHistoryManager()
    return manager.get_audit_history(limit)

def generate_history_report() -> str:
    """Genera un reporte del histórico"""
    manager = AuditHistoryManager()
    return manager.generate_history_report()

if __name__ == "__main__":
    # Ejemplo de uso
    manager = AuditHistoryManager()

    if manager.is_connected():
        print("✅ Conectado a Supabase")

        # Crear tablas si no existen
        manager.create_audit_tables()

        # Obtener estadísticas
        stats = manager.get_audit_stats()
        print(f"📊 Estadísticas: {stats}")

        # Obtener últimas auditorías
        latest = manager.get_audit_history(5)
        print(f"📋 Últimas auditorías: {len(latest)}")

        # Generar reporte
        report = manager.generate_history_report()
        print("\n📊 Reporte de Histórico:")
        print(report)

    else:
        print("❌ No hay conexión con Supabase")
        print("💡 Configure las variables de entorno:")
        print("   SUPABASE_URL=your_supabase_url")
        print("   SUPABASE_KEY=your_supabase_key")
