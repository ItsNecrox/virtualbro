# Guía de Instalación: Dependencias del Proyecto

**Objetivo**: Instalar todas las dependencias necesarias para el proyecto de comandos de voz en robot ROS2 Jazzy.

**Entorno**: WSL2 (Windows 11) + Ubuntu 22.04 + ROS2 Jazzy + GPU NVIDIA 1650 (para pruebas avanzadas)

---

## 1. DEPENDENCIAS DEL SISTEMA OPERATIVO

### 1.1 Actualizar sistema
```bash
sudo apt update && sudo apt upgrade -y
```

### 1.2 Instalar dependencias base
```bash
sudo apt install -y \
    build-essential \
    cmake \
    git \
    python3-pip \
    python3-venv \
    python3-dev \
    wget \
    curl \
    ffmpeg
```

**Explicación**:
- `build-essential`: Compilador C/C++ necesario para compilar whisper.cpp
- `cmake`: Sistema de construcción para proyectos C++
- `ffmpeg`: Necesario para procesar archivos de audio
- `python3-venv`: Entornos virtuales de Python

### 1.3 Instalar dependencias de audio (OPCIONAL, para cuando integres micrófono)
```bash
sudo apt install -y \
    alsa-utils \
    pulseaudio-utils \
    pipewire \
    pipewire-audio-client-libraries
```

---

## 2. DEPENDENCIAS DE ROS2 JAZZY

### 2.1 Verificar instalación de ROS2 Jazzy
```bash
source /opt/ros/jazzy/setup.bash
ros2 --version
```

**Salida esperada**: `ROS 2 Jazzy Jalisco`

### 2.2 Instalar paquetes ROS2 necesarios
```bash
sudo apt install -y \
    ros-jazzy-geometry-msgs \
    ros-jazzy-std-msgs \
    ros-jazzy-sensor-msgs \
    ros-jazzy-nav-msgs \
    ros-jazzy-tf2 \
    ros-jazzy-robot-state-publisher \
    ros-jazzy-gazebo-ros
```

### 2.3 Crear workspace de ROS2 (si no existe)
```bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws
colcon build
source install/setup.bash
```

---

## 3. DEPENDENCIAS PYTHON - ENTORNO VIRTUAL

### 3.1 Crear entorno virtual para el proyecto
```bash
cd ~/robot-voice-commands-tfg
python3 -m venv venv
source venv/bin/activate  # En WSL2/Linux
# O en Windows PowerShell:
# venv\Scripts\Activate.ps1
```

### 3.2 Actualizar pip
```bash
pip install --upgrade pip setuptools wheel
```

---

## 4. DEPENDENCIAS PYTHON - LIBRERÍA BASE

### 4.1 Crear requirements.txt base
```bash
cat > requirements.txt << 'EOF'
# ROS2 client library
rclpy==0.18.0

# ASR - Vosk (Fase 1)
vosk==0.3.45
pysounddevice==0.4.6

# Audio processing
numpy==1.24.3
scipy==1.11.0
soundfile==0.12.1

# Parsing and data
PyYAML==6.0.1
pydantic==2.3.0

# Testing and evaluation
jiwer==3.0.1
pytest==7.4.0

# Logging and utilities
python-dotenv==1.0.0

# Whisper.cpp (Fase 2 - opcional por ahora)
# whisper-python==1.0.0  # Cuando sea necesario

# Cloud ASR (Fase 3 - opcional)
# openai==1.3.0  # Para OpenAI API
# google-cloud-speech==2.21.0  # Para Google Cloud
EOF
```

### 4.2 Instalar dependencias Python
```bash
pip install -r requirements.txt
```

---

## 5. INSTALACIÓN ESPECÍFICA: VOSK

### 5.1 Verificar instalación
```bash
python3 -c "import vosk; print('Vosk version:', vosk.__version__)"
```

**Salida esperada**: `Vosk version: 0.3.45` (o similar)

### 5.2 Descargar modelo español de Vosk
```bash
# Crear directorio para modelos
mkdir -p models

# Descargar modelo pequeño en español
cd models
wget https://alphacephalo.github.io/vosk-api/models/vosk-model-small-es-0.42.zip
unzip vosk-model-small-es-0.42.zip
rm vosk-model-small-es-0.42.zip

# Verificar descarga
ls -la vosk-model-small-es-0.42/
cd ..
```

**Nota**: El modelo descargado es de ~50 MB. Contiene el modelo de lenguaje español.

### 5.3 Crear script de prueba Vosk
```bash
cat > test_vosk.py << 'EOF'
#!/usr/bin/env python3

import vosk
import sounddevice as sd
import json
import sys

# Configurar modelo
MODEL_PATH = "./models/vosk-model-small-es-0.42"

try:
    model = vosk.Model(MODEL_PATH)
except Exception as e:
    print(f"Error cargando modelo: {e}")
    print("Asegúrate de descargar el modelo primero")
    sys.exit(1)

# Crear reconocedor
recognizer = vosk.KaldiRecognizer(model, 16000)

print("Vosk ASR - Prueba de reconocimiento en español")
print("=" * 50)
print("Escuchando... (presiona Ctrl+C para salir)")
print()

try:
    with sd.RawInputStream(samplerate=16000, blocksize=8000, channels=1, dtype='int16'):
        while True:
            data = sd.rec(4000, samplerate=16000, channels=1, dtype='int16')
            sd.wait()
            
            if recognizer.AcceptWaveform(data.tobytes()):
                result = json.loads(recognizer.Result())
                if 'result' in result:
                    print(f"✓ Transcripción final: {' '.join([x['conf'] for x in result['result']])}")
            else:
                partial = json.loads(recognizer.PartialResult())
                if 'result' in partial:
                    print(f"  Parcial: {' '.join([x['conf'] for x in partial['result']])}", end='\r')
                    
except KeyboardInterrupt:
    print("\n\nPrueba finalizada")
except Exception as e:
    print(f"Error: {e}")
EOF

chmod +x test_vosk.py
```

### 5.4 Ejecutar prueba Vosk (cuando tengas micrófono funcional)
```bash
python3 test_vosk.py
```

---

## 6. INSTALACIÓN ESPECÍFICA: WHISPER.CPP (Fase 2)

### 6.1 Clonar repositorio
```bash
git clone https://github.com/ggerganov/whisper.cpp.git
cd whisper.cpp
```

### 6.2 Compilar (sin GPU por ahora)
```bash
make
```

**Nota para GPU NVIDIA 1650**: Cuando pasemos a la Fase 2 compilaremos con soporte CUDA:
```bash
# Primero instalar CUDA Toolkit y cuDNN
# Luego compilar con:
make clean
CUDA_DOCKER_ARCH=sm_75 CUDA_DEVICE_TARGET=all make cuda
```

### 6.3 Descargar modelo Whisper español
```bash
./models/download-ggml-model.sh small
```

**Tamaño**: ~500 MB. Esto nos servirá después.

### 6.4 Crear wrapper Python para whisper.cpp
```bash
# Esto lo haremos en la Fase 2 cuando sea necesario
```

---

## 7. CONFIGURACIÓN DE VARIABLES DE ENTORNO

### 7.1 Crear archivo .env
```bash
cat > .env << 'EOF'
# Paths
ROS2_DISTRO=jazzy
VOSK_MODEL_PATH=./models/vosk-model-small-es-0.42
WHISPER_MODEL_PATH=./models/ggml-small.bin

# ASR settings
ASR_SAMPLE_RATE=16000
ASR_CHUNK_SIZE_MS=400
ASR_LANGUAGE=es

# ROS2 settings
ROS2_DOMAIN_ID=0
ROS2_LOCALHOST_ONLY=0
EOF
```

### 7.2 Cargar variables en cada sesión
```bash
set -a
source .env
set +a
```

---

## 8. ESTRUCTURA DE DIRECTORIOS FINAL

```
robot-voice-commands-tfg/
├── docs/
│   ├── ASR_COMPARISON.md          # Este análisis
│   └── INSTALLATION.md            # Esta guía
├── src/
│   ├── asr_node.py               # (A crear) Nodo ASR Vosk
│   ├── intent_parser_node.py     # (A crear)
│   ├── command_translator_node.py # (A crear)
│   └── safety_node.py            # (A crear)
├── config/
│   ├── intents.yaml              # Mapeo comandos → intents
│   └── parameters.yaml           # Parámetros del sistema
├── models/
│   ├── vosk-model-small-es-0.42/  # Modelo descargado
│   └── ggml-small.bin             # (Fase 2) Modelo Whisper
├── data/
│   ├── commands/                 # (Fase 3) Dataset de pruebas
│   └── tests/                    # Archivos WAV de prueba
├── tools/
│   ├── evaluate_wer.py           # (A crear) Evaluador ASR
│   └── record_test_data.py       # (A crear)
├── launch/
│   └── voice_system.launch.py    # (A crear) Lanzador ROS2
├── venv/                         # Entorno virtual Python
├── requirements.txt              # Dependencias Python
├── .env                          # Variables de entorno
├── .gitignore
└── README.md
```

---

## 9. VERIFICACIÓN DE INSTALACIÓN

### 9.1 Checklist de instalación
```bash
#!/bin/bash

echo "=== VERIFICACIÓN DE INSTALACIÓN ==="
echo

echo "1. ROS2 Jazzy:"
source /opt/ros/jazzy/setup.bash
ros2 --version && echo "✓ ROS2 OK" || echo "✗ ROS2 FALLO"
echo

echo "2. Python 3:"
python3 --version && echo "✓ Python OK" || echo "✗ Python FALLO"
echo

echo "3. CMake:"
cmake --version | head -n1 && echo "✓ CMake OK" || echo "✗ CMake FALLO"
echo

echo "4. FFmpeg:"
ffmpeg -version | head -n1 && echo "✓ FFmpeg OK" || echo "✗ FFmpeg FALLO"
echo

echo "5. Vosk:"
python3 -c "import vosk; print('✓ Vosk OK')" 2>/dev/null || echo "✗ Vosk FALLO"
echo

echo "6. Sounddevice:"
python3 -c "import sounddevice; print('✓ Sounddevice OK')" 2>/dev/null || echo "✗ Sounddevice FALLO"
echo

echo "7. ROS2 paquetes core:"
python3 -c "import rclpy; print('✓ rclpy OK')" 2>/dev/null || echo "✗ rclpy FALLO"
echo

echo "8. Modelo Vosk español:"
if [ -d "models/vosk-model-small-es-0.42" ]; then
    echo "✓ Modelo Vosk OK"
else
    echo "✗ Modelo Vosk FALLO"
fi
echo

echo "=== VERIFICACIÓN COMPLETADA ==="
```

### 9.2 Ejecutar verificación
```bash
chmod +x verify_installation.sh
./verify_installation.sh
```

---

## 10. TROUBLESHOOTING

### Problema: "ModuleNotFoundError: No module named 'vosk'"
**Solución**:
```bash
# Asegúrate de que el venv está activado
source venv/bin/activate
pip install vosk
```

### Problema: "No module named 'rclpy'"
**Solución**:
```bash
# Asegúrate de sourcing ROS2
source /opt/ros/jazzy/setup.bash
# O agregarlo al ~/.bashrc:
echo "source /opt/ros/jazzy/setup.bash" >> ~/.bashrc
source ~/.bashrc
```

### Problema: No encontrar micrófono en WSL2
**Solución** (cuando instales el micrófono):
```bash
# Verificar dispositivos de audio
arecord -l
pactl list sources
pw-cli info
```

---

## 11. PRÓXIMOS PASOS

1. **Ejecutar este script de verificación** y resolver cualquier error
2. **Crear primer nodo ROS2 básico** (`asr_node.py` con Vosk)
3. **Preparar dataset de prueba** en español
4. **Fase 2**: Escalar a Whisper.cpp cuando sea necesario

---

## Referencias

- ROS2 Jazzy Docs: https://docs.ros.org/en/jazzy/
- Vosk: https://alphacephalo.github.io/vosk-api/
- Whisper.cpp: https://github.com/ggerganov/whisper.cpp
- Python sound processing: https://realpython.com/python-speech-recognition/
