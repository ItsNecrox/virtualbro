# RESUMEN EJECUTIVO - Estudio de Librerías ASR para TFG

## 📊 Decisión Final Recomendada

### Estrategia: Hybrid Phased Approach

**Fase 1 (Prototipado rápido)**: Vosk
- ✅ Fácil instalación: `pip install vosk`
- ✅ Bajo consumo de recursos (CPU moderno, <200MB RAM)
- ✅ Latencia aceptable: ~80-150ms
- ✅ Prototipado rápido del pipeline ROS2
- ⚠️ Precisión moderada (15-20% WER) pero suficiente para vocabulario cerrado

**Fase 2 (Optimización con GPU)**: Whisper.cpp
- ✅ Mejor precisión: 8-12% WER (2x mejor que Vosk)
- ✅ Aprovecha GPU NVIDIA 1650: 100-300ms latencia
- ✅ Mismos modelos que OpenAI pero en local
- ✅ Offline completamente
- ⚠️ Mayor overhead inicial (compilación, modelos >500MB)

**Fase 3 (Análisis comparativo para memoria)**: Cloud ASR
- ✅ Máxima precisión: 5-8% WER
- ✅ Facilidad de integración
- ⚠️ Requiere internet
- ⚠️ Coste por uso
- ⚠️ Privacidad/GDPR

---

## 🎯 Razones de esta elección

| Criterio | Vosk | Whisper.cpp | Cloud |
|----------|------|-------------|-------|
| **Velocidad prototipado** | ⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐ |
| **Precisión** | ⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ |
| **Latencia (GPU)** | N/A | ⭐⭐⭐ | ⭐⭐ |
| **Recursos locales** | ⭐⭐⭐ | ⭐⭐ | ✗ |
| **Offline** | ⭐⭐⭐ | ⭐⭐⭐ | ✗ |
| **Costo** | ✓ Gratis | ✓ Gratis | $ |
| **Facilidad instalación** | ⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐ |

---

## 📋 Checklist de Instalación - Orden de ejecución

### Nivel 0: Sistema Base
- [ ] Ubuntu 22.04 en WSL2 actualizado
- [ ] ROS2 Jazzy instalado y funcional
- [ ] Python 3.10+ disponible

### Nivel 1: Dependencias de Sistema
```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y build-essential cmake git python3-pip python3-venv ffmpeg
```

### Nivel 2: Entorno Virtual
```bash
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip setuptools wheel
```

### Nivel 3: Dependencias Python (Core)
```bash
pip install -r requirements.txt
```

### Nivel 4: Modelos ASR
```bash
# Vosk (Fase 1 - AHORA)
mkdir -p models
cd models
wget https://alphacephalo.github.io/vosk-api/models/vosk-model-small-es-0.42.zip
unzip vosk-model-small-es-0.42.zip
rm vosk-model-small-es-0.42.zip
cd ..
```

### Nivel 5: Whisper.cpp (Fase 2 - después)
```bash
# Diferido para Fase 2
git clone https://github.com/ggerganov/whisper.cpp.git
cd whisper.cpp
make  # O 'make cuda' cuando tengas GPU disponible
./models/download-ggml-model.sh small
```

### Nivel 6: Configuración
```bash
cp .env.example .env
# Editar .env con tus valores
```

### Nivel 7: Verificación
```bash
python3 tools/verify_installation.py
```

---

## 📦 Desglose de Paquetes Python

### Core (ROS2)
- `rclpy==0.18.0` - Cliente ROS2 Python
- `geometry_msgs==0.0.12` - Mensajes geométricos
- `std_msgs==0.0.10` - Mensajes estándar

### Audio & ASR (Vosk)
- `vosk==0.3.45` - Motor ASR offline
- `pysounddevice==0.4.6` - Captura de audio
- `soundfile==0.12.1` - Procesamiento de archivos WAV
- `numpy==1.24.3` - Operaciones numéricas
- `scipy==1.11.4` - Procesamiento de señales
- `librosa==0.10.0` - Análisis de audio (fase avanzada)

### Config & Parsing
- `PyYAML==6.0.1` - Lectura de YAML
- `pydantic==2.5.0` - Validación de datos

### Evaluación & Testing
- `jiwer==3.0.1` - Calculador WER (Word Error Rate)
- `pytest==7.4.3` - Framework de testing

### Utilities
- `python-dotenv==1.0.0` - Variables de entorno

---

## 📊 Estimaciones de Rendimiento

### Equipos de referencia

**WSL2 (tu entorno actual - desarrollo)**
- CPU: Sin información específica
- RAM: Sin información
- GPU: No disponible
- **ASR recomendado**: Vosk (CPU-friendly)
- **Latencia esperada**: 100-200ms

**Portátil con GPU NVIDIA 1650 (producción)**
- CPU: Moderno (presumiblemente i5-i7)
- RAM: 8+ GB
- GPU: NVIDIA GTX 1650
- **ASR recomendado**: Whisper.cpp + CUDA
- **Latencia esperada**: 150-300ms
- **Mejora**: 3-5x más rápido que CPU puro

---

## 🔍 Comparativa Final Simplificada

### Para responder "¿Qué elegimos?"

```
Vosk:
  Pros: Rápido de instalar (pip install), bajo overhead
  Cons: Precisión moderada
  Caso de uso: Prototipado semanas 1-4

Whisper.cpp:
  Pros: Mejor precisión, aprovecha GPU
  Cons: Compilación, modelos grandes (500MB+)
  Caso de uso: Producción, semanas 5-12 en tu portátil

Cloud:
  Pros: Máxima precisión, fácil integración
  Cons: Costo, requiere internet, privacidad
  Caso de uso: Comparativa para memoria, pruebas selectivas
```

---

## ⏱️ Timeline de Instalación

| Fase | Timeline | ASR Engine | Deliverable |
|------|----------|-----------|-------------|
| 1 | Semanas 1-2 | Vosk | Nodo ASR funcional |
| 2 | Semanas 3-6 | Vosk optimizado | Sistema completo Gazebo |
| 3 | Semanas 7-10 | Whisper.cpp + GPU | Benchmarks comparativos |
| 4 | Semanas 11-16 | Final (local/cloud) | TFG completo |

---

## 🚀 Próximos Pasos Inmediatos

1. **Clonar/descargar esta estructura de proyecto**
2. **Ejecutar en tu WSL2**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
3. **Descargar modelo Vosk**:
   ```bash
   mkdir models && cd models
   wget https://alphacephalo.github.io/vosk-api/models/vosk-model-small-es-0.42.zip
   unzip vosk-model-small-es-0.42.zip
   ```
4. **Verificar instalación**:
   ```bash
   python3 tools/verify_installation.py
   ```
5. **Siguiente paso**: Crear `src/asr_node.py` (Nodo ROS2 con Vosk)

---

## 📚 Documentación Adicional

- **ASR Comparison**: `docs/ASR_COMPARISON.md` - Análisis técnico detallado
- **Installation**: `docs/INSTALLATION.md` - Guía paso a paso
- **Architecture**: `docs/ARCHITECTURE.md` - (Próximo) Diseño del sistema
- **Evaluation**: `docs/EVALUATION.md` - (Próximo) Plan de evaluación

---

**Recomendación final**: Empezamos con **Vosk ahora** para avanzar rápido, y escalamos a **Whisper.cpp** cuando tengas acceso a tu portátil personal con GPU NVIDIA 1650.

¿Preguntas o ajustes a esta estrategia?
