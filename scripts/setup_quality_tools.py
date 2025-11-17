#!/usr/bin/env python3
"""
JaoSoft Agency - Configuración de Herramientas de Calidad v1.0
==========================================================

Script para instalar y configurar automáticamente todas las herramientas
de auditoría de calidad necesarias para el proyecto.

Características:
- Instalación automática de herramientas Python
- Configuración de ESLint para Vue.js
- Verificación de dependencias
- Configuración multiplataforma
"""

import os
import sys
import subprocess
from pathlib import Path

def run_command(cmd, cwd=None):
    """Ejecuta un comando y devuelve el resultado"""
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            cwd=cwd
        )
        return result.returncode == 0, result.stdout, result.stderr
    except Exception as e:
        return False, "", str(e)

def install_python_tools():
    """Instala herramientas de calidad para Python"""
    print("🐍 Instalando herramientas de calidad para Python...")

    tools = [
        "pip install flake8 radon pip-audit",
        "pip install --upgrade pip"
    ]

    for tool in tools:
        success, stdout, stderr = run_command(tool)
        if success:
            print(f"✅ {tool}")
        else:
            print(f"❌ Error instalando {tool}: {stderr}")

def install_node_tools():
    """Instala herramientas de calidad para Node.js"""
    print("🟢 Instalando herramientas de calidad para Node.js...")

    # Cambiar al directorio frontend
    frontend_dir = Path(__file__).parent.parent / "frontend"

    tools = [
        "npm install --save-dev eslint eslint-plugin-vue @vue/eslint-config-prettier",
        "npm install --save-dev @typescript-eslint/eslint-plugin @typescript-eslint/parser"
    ]

    for tool in tools:
        success, stdout, stderr = run_command(tool, cwd=frontend_dir)
        if success:
            print(f"✅ {tool}")
        else:
            print(f"❌ Error instalando {tool}: {stderr}")

def create_eslint_config():
    """Crea configuración de ESLint para Vue.js"""
    print("📝 Creando configuración de ESLint...")

    frontend_dir = Path(__file__).parent.parent / "frontend"
    eslintrc_path = frontend_dir / ".eslintrc.js"

    eslintrc_content = """module.exports = {
  root: true,
  env: {
    node: true,
    es2022: true,
  },
  extends: [
    'plugin:vue/vue3-essential',
    'eslint:recommended',
    '@vue/eslint-config-prettier',
  ],
  parserOptions: {
    ecmaVersion: 'latest',
    sourceType: 'module',
  },
  rules: {
    'no-console': process.env.NODE_ENV === 'production' ? 'warn' : 'off',
    'no-debugger': process.env.NODE_ENV === 'production' ? 'warn' : 'off',
    'vue/multi-word-component-names': 'off',
    'vue/no-v-html': 'warn',
    'no-unused-vars': 'warn',
    'prefer-const': 'error',
    'no-var': 'error',
  },
  globals: {
    defineProps: 'readonly',
    defineEmits: 'readonly',
    defineExpose: 'readonly',
    withDefaults: 'readonly',
  },
};
"""

    try:
        eslintrc_path.write_text(eslintrc_content)
        print(f"✅ Configuración ESLint creada: {eslintrc_path}")
    except Exception as e:
        print(f"❌ Error creando configuración ESLint: {e}")

def verify_installations():
    """Verifica que todas las herramientas estén instaladas"""
    print("🔍 Verificando instalaciones...")

    checks = [
        ("python --version", "Python"),
        ("pip --version", "Pip"),
        ("node --version", "Node.js"),
        ("npm --version", "NPM"),
        ("flake8 --version", "Flake8"),
        ("radon --version", "Radon"),
        ("pip-audit --version", "Pip-audit"),
    ]

    for check_cmd, tool_name in checks:
        success, stdout, stderr = run_command(check_cmd)
        if success:
            print(f"✅ {tool_name}: Instalado")
        else:
            print(f"❌ {tool_name}: No instalado")

def main():
    """Función principal de configuración"""
    print("🚀 Configurando herramientas de calidad para JaoSoft Agency")
    print("=" * 60)

    # Instalar herramientas Python
    install_python_tools()

    # Instalar herramientas Node.js
    install_node_tools()

    # Crear configuración ESLint
    create_eslint_config()

    # Verificar instalaciones
    verify_installations()

    print("\n🎉 Configuración completada!")
    print("\n📋 Próximos pasos:")
    print("1. Ejecutar: python scripts/quality_audit.py --quick")
    print("2. Ejecutar: python scripts/quality_audit.py --deep")
    print("3. Revisar: reports/quality_report.md")

if __name__ == "__main__":
    main()
