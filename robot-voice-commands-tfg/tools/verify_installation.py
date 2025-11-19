#!/usr/bin/env python3
"""
Script de verificación de instalación - Robot Voice Commands TFG
Verifica que todas las dependencias y configuraciones estén correctas
"""

import subprocess
import sys
from pathlib import Path

class bcolors:
    """ANSI color codes para terminal"""
    OK = '\033[92m'
    FAIL = '\033[91m'
    WARNING = '\033[93m'
    RESET = '\033[0m'
    BOLD = '\033[1m'

def check_command(cmd, name):
    """Verifica si un comando está disponible"""
    try:
        subprocess.run(cmd, capture_output=True, check=True)
        print(f"  {bcolors.OK}✓{bcolors.RESET} {name}")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print(f"  {bcolors.FAIL}✗{bcolors.RESET} {name}")
        return False

def check_python_package(package_name, import_name=None):
    """Verifica si un paquete Python está instalado"""
    if import_name is None:
        import_name = package_name
    try:
        __import__(import_name)
        print(f"  {bcolors.OK}✓{bcolors.RESET} {package_name}")
        return True
    except ImportError:
        print(f"  {bcolors.FAIL}✗{bcolors.RESET} {package_name}")
        return False

def check_path(path, description):
    """Verifica si una ruta existe"""
    if Path(path).exists():
        print(f"  {bcolors.OK}✓{bcolors.RESET} {description}: {path}")
        return True
    else:
        print(f"  {bcolors.FAIL}✗{bcolors.RESET} {description}: {path} (NO ENCONTRADO)")
        return False

def main():
    """Función principal de verificación"""
    print(f"\n{bcolors.BOLD}=== VERIFICACIÓN DE INSTALACIÓN ==={bcolors.RESET}")
    print(f"{bcolors.BOLD}Robot Voice Commands TFG{bcolors.RESET}\n")
    
    all_ok = True
    
    # 1. Sistema Operativo
    print(f"{bcolors.BOLD}1. Sistema Operativo{bcolors.RESET}")
    all_ok &= check_command(['python3', '--version'], "Python 3")
    print()
    
    # 2. ROS2 Jazzy
    print(f"{bcolors.BOLD}2. ROS2 Jazzy{bcolors.RESET}")
    try:
        result = subprocess.run(
            ['bash', '-c', 'source /opt/ros/jazzy/setup.bash && ros2 --version'],
            capture_output=True,
            text=True
        )
        if result.returncode == 0:
            print(f"  {bcolors.OK}✓{bcolors.RESET} ROS2 Jazzy")
        else:
            print(f"  {bcolors.FAIL}✗{bcolors.RESET} ROS2 Jazzy")
            all_ok = False
    except Exception as e:
        print(f"  {bcolors.FAIL}✗{bcolors.RESET} ROS2 Jazzy: {e}")
        all_ok = False
    print()
    
    # 3. Herramientas de compilación
    print(f"{bcolors.BOLD}3. Herramientas de Compilación{bcolors.RESET}")
    all_ok &= check_command(['cmake', '--version'], "CMake")
    all_ok &= check_command(['gcc', '--version'], "GCC")
    all_ok &= check_command(['git', '--version'], "Git")
    print()
    
    # 4. Herramientas de Audio
    print(f"{bcolors.BOLD}4. Herramientas de Audio{bcolors.RESET}")
    all_ok &= check_command(['ffmpeg', '-version'], "FFmpeg")
    check_command(['arecord', '--version'], "ALSA (arecord)")  # Opcional
    print()
    
    # 5. Paquetes Python - Core
    print(f"{bcolors.BOLD}5. Paquetes Python - Core{bcolors.RESET}")
    all_ok &= check_python_package("numpy", "numpy")
    all_ok &= check_python_package("scipy", "scipy")
    all_ok &= check_python_package("PyYAML", "yaml")
    print()
    
    # 6. Paquetes Python - ROS2
    print(f"{bcolors.BOLD}6. Paquetes Python - ROS2{bcolors.RESET}")
    all_ok &= check_python_package("rclpy", "rclpy")
    all_ok &= check_python_package("geometry_msgs", "geometry_msgs")
    all_ok &= check_python_package("std_msgs", "std_msgs")
    print()
    
    # 7. Paquetes Python - ASR (Phase 1)
    print(f"{bcolors.BOLD}7. Paquetes Python - ASR (Phase 1: Vosk){bcolors.RESET}")
    all_ok &= check_python_package("vosk", "vosk")
    all_ok &= check_python_package("sounddevice", "pysounddevice")
    all_ok &= check_python_package("soundfile", "soundfile")
    print()
    
    # 8. Paquetes Python - Evaluación
    print(f"{bcolors.BOLD}8. Paquetes Python - Testing & Evaluation{bcolors.RESET}")
    all_ok &= check_python_package("jiwer", "jiwer")
    check_python_package("pytest", "pytest")  # Opcional
    print()
    
    # 9. Modelos descargados
    print(f"{bcolors.BOLD}9. Modelos ASR Descargados{bcolors.RESET}")
    all_ok &= check_path("models/vosk-model-small-es-0.42", "Modelo Vosk español")
    print()
    
    # 10. Configuración
    print(f"{bcolors.BOLD}10. Archivos de Configuración{bcolors.RESET}")
    all_ok &= check_path("config/intents.yaml", "Configuración de intents")
    check_path(".env", ".env (Archivo de entorno)")  # Opcional
    print()
    
    # 11. Directorios principales
    print(f"{bcolors.BOLD}11. Estructura de Directorios{bcolors.RESET}")
    check_path("src", "Directorio src")
    check_path("config", "Directorio config")
    check_path("models", "Directorio models")
    check_path("data", "Directorio data")
    check_path("tools", "Directorio tools")
    check_path("launch", "Directorio launch")
    print()
    
    # Resultado final
    print(f"{bcolors.BOLD}=== RESULTADO FINAL ==={bcolors.RESET}")
    if all_ok:
        print(f"{bcolors.OK}{bcolors.BOLD}✓ Todas las dependencias esenciales están instaladas{bcolors.RESET}\n")
        print("Próximos pasos:")
        print("  1. Activar entorno: source venv/bin/activate")
        print("  2. Ejecutar source /opt/ros/jazzy/setup.bash")
        print("  3. Probar Vosk: python3 test_vosk.py")
        print("  4. Ver documentación: docs/ASR_COMPARISON.md")
        return 0
    else:
        print(f"{bcolors.FAIL}{bcolors.BOLD}✗ Algunas dependencias no están instaladas{bcolors.RESET}\n")
        print("Para instalar dependencias faltantes, ver: docs/INSTALLATION.md\n")
        return 1

if __name__ == "__main__":
    sys.exit(main())
