#!/usr/bin/env python3
"""
Script para crear un proyecto de prueba
"""
import asyncio
import sys
import os

# Agregar el directorio raíz al path
sys.path.insert(0, os.path.abspath('.'))

from jaosoft_warp_lite_pro.project_generator import generate_saas_project

async def main():
    print("=" * 60)
    print("🚀 Creando Proyecto de Prueba - JaoSoft Agency")
    print("=" * 60)
    print()
    
    # Datos del proyecto de prueba
    project_name = "Test01"
    industry = "realestate"
    features = ["citas", "pagos en línea", "notificaciones", "gestión de clientes"]
    frontend = "vue"
    backend = "supabase"
    
    print(f"📝 Configuración del Proyecto:")
    print(f"   Nombre: {project_name}")
    print(f"   Tipo: SaaS Application")
    print(f"   Industria: {industry}")
    print(f"   Funcionalidades: {', '.join(features)}")
    print(f"   Frontend: {frontend}")
    print(f"   Backend: {backend}")
    print()
    print("⚙️  Generando proyecto...")
    print()
    
    try:
        result = await generate_saas_project(
            project_name,
            industry,
            features,
            frontend,
            backend
        )
        
        print()
        print("=" * 60)
        print("✅ PROYECTO CREADO EXITOSAMENTE")
        print("=" * 60)
        print()
        print(f"📁 Ubicación: {result['output_path']}")
        print(f"📄 Tipo: {result['type']}")
        print()
        print("📋 Próximos pasos:")
        print(f"   1. Revisa el proyecto en: {result['output_path']}")
        print("   2. Lee el README.md del proyecto generado")
        print("   3. Sigue las instrucciones de instalación")
        print()
        
    except Exception as e:
        print()
        print("=" * 60)
        print("❌ ERROR AL CREAR PROYECTO")
        print("=" * 60)
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0

if __name__ == "__main__":
    exit_code = asyncio.run(main())
    sys.exit(exit_code)

