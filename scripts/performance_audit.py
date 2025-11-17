#!/usr/bin/env python3
"""
JaoSoft Agency - Performance Audit v1.0
=====================================

Sistema de monitoreo de rendimiento y observabilidad para el ecosistema JaoSoft Agency.
Mide, registra y visualiza la eficiencia del backend, API y frontend en tiempo real.

Características:
- Medición de tiempos de respuesta de endpoints
- Monitoreo de CPU y memoria
- Registro de métricas en Supabase
- Reportes de rendimiento
- Alertas automáticas de degradación
"""

import os
import time
import psutil
import requests
import json
from typing import Dict, List, Any, Optional
from datetime import datetime
from pathlib import Path
from supabase import create_client, Client

class PerformanceAuditor:
    """Auditor de rendimiento del sistema"""

    def __init__(self):
        self.supabase_url = os.getenv("SUPABASE_URL")
        self.supabase_key = os.getenv("SUPABASE_KEY")

        if self.supabase_url and self.supabase_key:
            self.supabase: Client = create_client(self.supabase_url, self.supabase_key)
            self.supabase_available = True
        else:
            self.supabase = None
            self.supabase_available = False
            print("⚠️  Supabase no configurado para métricas de rendimiento")

        # Endpoints a monitorear
        self.endpoints = [
            "http://localhost:8000/ping",
            "http://localhost:8000/api/generate/jaosoft/users",
            "http://localhost:8000/jaosoft/environment-status"
        ]

        # Métricas del sistema
        self.system_metrics = {}

    def collect_system_metrics(self) -> Dict[str, Any]:
        """Recolecta métricas del sistema (CPU, memoria, etc.)"""

        try:
            # CPU y memoria
            cpu_percent = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()

            # Disco
            disk = psutil.disk_usage('/')

            # Red (bytes enviados/recibidos)
            net = psutil.net_io_counters()

            return {
                "cpu_percent": cpu_percent,
                "memory_percent": memory.percent,
                "memory_available": memory.available,
                "disk_percent": disk.percent,
                "disk_free": disk.free,
                "network_bytes_sent": net.bytes_sent,
                "network_bytes_recv": net.bytes_recv,
                "timestamp": datetime.now().isoformat()
            }

        except Exception as e:
            print(f"Error recolectando métricas del sistema: {e}")
            return {}

    def test_endpoint_performance(self, endpoint: str, timeout: int = 10) -> Dict[str, Any]:
        """Mide el rendimiento de un endpoint específico"""

        try:
            start_time = time.time()

            # Hacer request con timeout
            response = requests.get(endpoint, timeout=timeout)
            response_time = (time.time() - start_time) * 1000  # Convertir a ms

            return {
                "endpoint": endpoint,
                "response_time_ms": response_time,
                "status_code": response.status_code,
                "response_size": len(response.content),
                "success": True,
                "timestamp": datetime.now().isoformat()
            }

        except requests.exceptions.Timeout:
            return {
                "endpoint": endpoint,
                "response_time_ms": timeout * 1000,
                "status_code": 408,
                "response_size": 0,
                "success": False,
                "error": "Timeout",
                "timestamp": datetime.now().isoformat()
            }

        except requests.exceptions.ConnectionError:
            return {
                "endpoint": endpoint,
                "response_time_ms": 0,
                "status_code": 0,
                "response_size": 0,
                "success": False,
                "error": "Connection Error",
                "timestamp": datetime.now().isoformat()
            }

        except Exception as e:
            return {
                "endpoint": endpoint,
                "response_time_ms": 0,
                "status_code": 0,
                "response_size": 0,
                "success": False,
                "error": str(e),
                "timestamp": datetime.now().isoformat()
            }

    def run_performance_audit(self, save_to_supabase: bool = True) -> Dict[str, Any]:
        """Ejecuta auditoría completa de rendimiento"""

        print("🚀 Iniciando auditoría de rendimiento...")

        start_time = time.time()
        results = {
            "timestamp": datetime.now().isoformat(),
            "system_metrics": {},
            "endpoint_metrics": [],
            "summary": {}
        }

        # 1. Recolectar métricas del sistema
        print("📊 Recolectando métricas del sistema...")
        results["system_metrics"] = self.collect_system_metrics()

        # 2. Probar todos los endpoints
        print("🔗 Probando endpoints...")
        for endpoint in self.endpoints:
            print(f"   Probando: {endpoint}")
            endpoint_result = self.test_endpoint_performance(endpoint)
            results["endpoint_metrics"].append(endpoint_result)

        # 3. Calcular resumen
        successful_endpoints = [e for e in results["endpoint_metrics"] if e["success"]]
        failed_endpoints = [e for e in results["endpoint_metrics"] if not e["success"]]

        response_times = [e["response_time_ms"] for e in successful_endpoints]

        results["summary"] = {
            "total_endpoints": len(self.endpoints),
            "successful_endpoints": len(successful_endpoints),
            "failed_endpoints": len(failed_endpoints),
            "average_response_time": sum(response_times) / len(response_times) if response_times else 0,
            "min_response_time": min(response_times) if response_times else 0,
            "max_response_time": max(response_times) if response_times else 0,
            "execution_time_seconds": time.time() - start_time
        }

        # 4. Guardar en Supabase si está disponible
        if save_to_supabase and self.supabase_available:
            self.save_performance_metrics(results)

        return results

    def save_performance_metrics(self, results: Dict[str, Any]) -> bool:
        """Guarda métricas de rendimiento en Supabase"""

        if not self.supabase_available:
            print("❌ Supabase no disponible para guardar métricas")
            return False

        try:
            # Preparar datos para Supabase
            for endpoint_metric in results["endpoint_metrics"]:
                metric_record = {
                    "endpoint": endpoint_metric["endpoint"],
                    "response_time_ms": endpoint_metric["response_time_ms"],
                    "status_code": endpoint_metric["status_code"],
                    "response_size": endpoint_metric["response_size"],
                    "success": endpoint_metric["success"],
                    "error": endpoint_metric.get("error"),
                    "report_context": json.dumps({
                        "system_metrics": results["system_metrics"],
                        "summary": results["summary"]
                    })
                }

                # Insertar en Supabase
                response = self.supabase.table("performance_metrics").insert(metric_record).execute()

                if response.data:
                    print(f"✅ Métricas guardadas para {endpoint_metric['endpoint']}")
                else:
                    print(f"❌ Error guardando métricas para {endpoint_metric['endpoint']}")

            return True

        except Exception as e:
            print(f"❌ Error guardando métricas en Supabase: {e}")
            return False

    def create_performance_tables(self) -> bool:
        """Crea las tablas necesarias en Supabase para métricas de rendimiento"""

        if not self.supabase_available:
            print("❌ Supabase no disponible")
            return False

        try:
            # Crear tabla performance_metrics
            create_table_sql = """
            CREATE TABLE IF NOT EXISTS performance_metrics (
                id uuid DEFAULT gen_random_uuid() PRIMARY KEY,
                timestamp timestamptz DEFAULT now(),
                endpoint text NOT NULL,
                response_time_ms real NOT NULL,
                status_code integer,
                response_size integer,
                success boolean NOT NULL,
                error text,
                report_context jsonb
            );

            -- Crear índices para mejor performance
            CREATE INDEX IF NOT EXISTS idx_performance_metrics_timestamp ON performance_metrics(timestamp DESC);
            CREATE INDEX IF NOT EXISTS idx_performance_metrics_endpoint ON performance_metrics(endpoint);
            CREATE INDEX IF NOT EXISTS idx_performance_metrics_response_time ON performance_metrics(response_time_ms DESC);
            """

            # Ejecutar SQL
            self.supabase.rpc("execute_sql", {"sql": create_table_sql}).execute()

            print("✅ Tablas de métricas de rendimiento creadas en Supabase")
            return True

        except Exception as e:
            print(f"❌ Error creando tablas en Supabase: {e}")
            return False

    def generate_performance_report(self, results: Dict[str, Any]) -> str:
        """Genera reporte de rendimiento en formato Markdown"""

        timestamp = results["timestamp"]
        summary = results["summary"]
        system_metrics = results["system_metrics"]

        report = f"""# 📊 Reporte de Rendimiento - {timestamp}

## 📈 Resumen Ejecutivo

- **Tiempo de Ejecución:** {summary['execution_time_seconds']:.2f} segundos
- **Endpoints Exitosos:** {summary['successful_endpoints']}/{summary['total_endpoints']}
- **Tiempo de Respuesta Promedio:** {summary['average_response_time']:.2f} ms
- **Tiempo de Respuesta Mín/Máx:** {summary['min_response_time']:.2f} / {summary['max_response_time']:.2f} ms

## 🖥️ Métricas del Sistema

- **CPU:** {system_metrics.get('cpu_percent', 0):.1f}%
- **Memoria:** {system_metrics.get('memory_percent', 0):.1f}%
- **Disco Libre:** {system_metrics.get('disk_free', 0) / (1024**3):.2f} GB
- **Red Enviada:** {system_metrics.get('network_bytes_sent', 0) / 1024:.2f} KB

## 🔗 Detalles por Endpoint

"""

        for endpoint_metric in results["endpoint_metrics"]:
            status_emoji = "✅" if endpoint_metric["success"] else "❌"
            report += f"### {status_emoji} {endpoint_metric['endpoint']}\n"
            report += f"- **Tiempo de Respuesta:** {endpoint_metric['response_time_ms']:.2f} ms\n"
            report += f"- **Código de Estado:** {endpoint_metric['status_code']}\n"
            report += f"- **Tamaño de Respuesta:** {endpoint_metric['response_size']} bytes\n"

            if not endpoint_metric["success"]:
                report += f"- **Error:** {endpoint_metric.get('error', 'Desconocido')}\n"

            report += "\n"

        return report

    def check_performance_alerts(self, results: Dict[str, Any]) -> List[str]:
        """Verifica si hay alertas de rendimiento"""

        alerts = []
        summary = results["summary"]
        system_metrics = results["system_metrics"]

        # Alertas de tiempo de respuesta
        avg_response_time = summary['average_response_time']
        if avg_response_time > 1000:  # Más de 1 segundo
            alerts.append(f"🚨 Tiempo de respuesta promedio alto: {avg_response_time:.2f}ms")
        elif avg_response_time > 500:  # Más de 500ms
            alerts.append(f"⚠️ Tiempo de respuesta promedio elevado: {avg_response_time:.2f}ms")

        # Alertas de CPU
        cpu_percent = system_metrics.get('cpu_percent', 0)
        if cpu_percent > 90:
            alerts.append(f"🚨 CPU muy alta: {cpu_percent:.1f}%")
        elif cpu_percent > 70:
            alerts.append(f"⚠️ CPU elevada: {cpu_percent:.1f}%")

        # Alertas de memoria
        memory_percent = system_metrics.get('memory_percent', 0)
        if memory_percent > 90:
            alerts.append(f"🚨 Memoria muy alta: {memory_percent:.1f}%")
        elif memory_percent > 80:
            alerts.append(f"⚠️ Memoria elevada: {memory_percent:.1f}%")

        # Alertas de endpoints fallidos
        failed_count = summary['failed_endpoints']
        if failed_count > 0:
            alerts.append(f"❌ Endpoints fallidos: {failed_count}")

        return alerts

# Funciones de utilidad para integración
def run_performance_check(save: bool = True) -> Dict[str, Any]:
    """Función principal para ejecutar auditoría de rendimiento"""

    auditor = PerformanceAuditor()
    results = auditor.run_performance_audit(save_to_supabase=save)

    # Generar alertas
    alerts = auditor.check_performance_alerts(results)

    if alerts:
        print("\n🚨 Alertas de Rendimiento:")
        for alert in alerts:
            print(f"   {alert}")

    return results

def generate_performance_report(results: Dict[str, Any]) -> str:
    """Genera reporte de rendimiento"""
    auditor = PerformanceAuditor()
    return auditor.generate_performance_report(results)

if __name__ == "__main__":
    import sys

    # Verificar argumentos
    save_to_supabase = "--save" in sys.argv
    ci_mode = "--ci" in sys.argv

    print("📊 Iniciando Auditoría de Rendimiento")
    print("=" * 50)

    # Ejecutar auditoría
    results = run_performance_check(save=save_to_supabase)

    # Mostrar resumen
    summary = results["summary"]
    print("\n📈 Resumen de Rendimiento:")
    print(f"   Endpoints exitosos: {summary['successful_endpoints']}/{summary['total_endpoints']}")
    print(f"   Tiempo promedio: {summary['average_response_time']:.2f}ms")
    print(f"   Tiempo de ejecución: {summary['execution_time_seconds']:.2f}s")

    # Generar y mostrar reporte
    if not ci_mode:
        report = generate_performance_report(results)
        print("\n📄 Reporte de Rendimiento:")
        print(report)

    # Salir con código apropiado para CI
    if summary['failed_endpoints'] > 0:
        print("\n❌ Algunos endpoints fallaron")
        sys.exit(1)
    else:
        print("\n✅ Todos los endpoints respondieron correctamente")
        sys.exit(0)
