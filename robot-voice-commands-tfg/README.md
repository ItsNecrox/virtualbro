# Robot Voice Commands - Trabajo Fin de Grado (TFG)

**Integración de comandos de voz para el movimiento de un robot móvil mediante reconocimiento automático de voz (ASR) en ROS2**

---

## 📋 Descripción del Proyecto

Este TFG consiste en desarrollar un sistema de **comandos de voz en español** que permita controlar un robot móvil mediante órdenes habladas. El sistema utiliza:

- **Python** como lenguaje de programación
- **ROS2 Jazzy** como middleware robótico
- **Reconocimiento automático de voz (ASR)** local (Vosk/Whisper.cpp) y cloud (OpenAI/Google/Azure)
- **GPU NVIDIA 1650** para aceleración de modelos

### Objetivos del TFG
1. ✅ Implementar un sistema ASR robusto en español
2. ✅ Integrar ASR con ROS2 mediante nodos publicadores/suscriptores
3. ✅ Convertir transcripciones a intenciones de control (comandos)
4. ✅ Traducir intenciones a movimientos del robot (`geometry_msgs/Twist`)
5. ✅ Implementar capas de seguridad y validación
6. ✅ Evaluar el sistema en simulador (Gazebo) y robot físico
7. ✅ Comparar opciones ASR (local vs cloud) para documentar en memoria

---

## 🔧 Requisitos Previos

### Hardware
- **PC/Portátil**: Windows 11 con WSL2 + Ubuntu 22.04
- **GPU** (Opcional, recomendado): NVIDIA 1650 o superior
- **Micrófono**: Integrado en el portátil (o robot)
- **Robot físico**: TurtleBot3 o equivalente (proporcionado por el profesor)

### Software
- **ROS2 Jazzy**: Instalado en WSL2
- **Gazebo**: Para simulación
- **Python 3.10+**: Con venv
- **Git**: Para control de versiones

---

## 📦 Instalación

### Paso 1: Clonar el repositorio
```bash
git clone https://github.com/tu-usuario/robot-voice-commands-tfg.git
cd robot-voice-commands-tfg
```

### Paso 2: Crear entorno virtual
```bash
python3 -m venv venv
source venv/bin/activate  # En Linux/WSL2
# O en Windows PowerShell:
# venv\Scripts\Activate.ps1
```

### Paso 3: Instalar dependencias
```bash
pip install -r requirements.txt
```

### Paso 4: Descargar modelos ASR
```bash
# Vosk (Fase 1)
mkdir -p models
cd models
wget https://alphacephalo.github.io/vosk-api/models/vosk-model-small-es-0.42.zip
unzip vosk-model-small-es-0.42.zip
rm vosk-model-small-es-0.42.zip
cd ..
```

### Paso 5: Configurar variables de entorno
```bash
cp .env.example .env
# Editar .env con tus valores (editor de texto)
```

Para **detalles completos de instalación**, ver: [`docs/INSTALLATION.md`](docs/INSTALLATION.md)

---

## 📚 Documentación

| Archivo | Descripción |
|---------|-------------|
| [`LIBRARIES_TABLE.md`](LIBRARIES_TABLE.md) | **📋 TABLA DE TODAS LAS LIBRERÍAS PYTHON** |
| [`docs/ASR_COMPARISON.md`](docs/ASR_COMPARISON.md) | Análisis comparativo: Vosk vs Whisper.cpp vs Cloud |
| [`docs/INSTALLATION.md`](docs/INSTALLATION.md) | Guía detallada de instalación de dependencias |
| `docs/ARCHITECTURE.md` | (Próximamente) Arquitectura del sistema y diseño |
| `docs/EVALUATION.md` | (Próximamente) Plan de evaluación y benchmarks |

---

## 🎯 Fases del Proyecto

### Fase 1: Prototipo con Vosk (Semanas 1-4)
- ✅ Instalación de dependencias
- ✅ Crear nodo ASR básico (`asr_node.py`)
- ✅ Pruebas con archivos WAV
- ✅ Integración ROS2

**Entregable**: Nodo ASR funcional publicando `/asr/final`

### Fase 2: Integración Completa (Semanas 5-8)
- 📝 Parser de intents (`intent_parser_node.py`)
- 📝 Traducción a movimiento (`command_translator_node.py`)
- 📝 Nodo de seguridad (`safety_node.py`)
- 📝 Integración con Gazebo

**Entregable**: Sistema completo funcionando en simulador

### Fase 3: Optimización y GPU (Semanas 9-12)
- 📝 Escalar a Whisper.cpp + GPU NVIDIA 1650
- 📝 Evaluación de WER, latencia, accuracy
- 📝 Comparativa local vs cloud

**Entregable**: Benchmarks y análisis de opciones

### Fase 4: Integración Robot Físico (Semanas 13-16)
- 📝 Pruebas en robot real
- 📝 Ajustes y optimizaciones finales
- 📝 Redacción de memoria TFG

**Entregable**: TFG completo + demo en vivo

---

## 📂 Estructura del Proyecto

```
robot-voice-commands-tfg/
│
├── docs/
│   ├── ASR_COMPARISON.md      # Análisis Vosk vs Whisper vs Cloud
│   ├── INSTALLATION.md         # Guía de instalación
│   ├── ARCHITECTURE.md         # (próximamente)
│   └── EVALUATION.md           # (próximamente)
│
├── src/
│   ├── asr_node.py            # (Fase 1) Nodo ASR con Vosk
│   ├── intent_parser_node.py   # (Fase 2) Parser de intents
│   ├── command_translator_node.py  # (Fase 2) Traductor Twist
│   └── safety_node.py          # (Fase 2) Supervisor seguridad
│
├── config/
│   ├── intents.yaml           # Mapeo frases → intents
│   └── parameters.yaml        # Parámetros del sistema
│
├── models/
│   ├── vosk-model-small-es-0.42/  # Modelo descargado
│   └── ggml-small.bin             # (Fase 3) Whisper model
│
├── data/
│   ├── commands/              # Dataset de pruebas (100+ WAVs)
│   └── tests/                 # Archivos WAV pequeños
│
├── tools/
│   ├── evaluate_wer.py        # Calculador de WER
│   ├── record_test_data.py    # Grabador de dataset
│   └── benchmark_asr.py       # Benchmarking
│
├── launch/
│   └── voice_system.launch.py # Lanzador ROS2
│
├── tests/
│   ├── test_asr_node.py       # Tests unitarios
│   └── test_intent_parser.py
│
├── venv/                      # Entorno virtual Python
├── requirements.txt           # Dependencias Python
├── .env.example              # Variables de entorno (plantilla)
├── .gitignore                # Git ignore
└── README.md                 # Este archivo
```

---

## 🚀 Primeros Pasos

### 1. Verificar instalación
```bash
source venv/bin/activate
source /opt/ros/jazzy/setup.bash
python3 tools/verify_installation.py
```

### 2. Probar ASR offline (cuando tengas micrófono)
```bash
python3 src/asr_node.py
```

### 3. Ejecutar tests
```bash
pytest tests/ -v
```

---

## 📊 Evaluación y Resultados

El sistema será evaluado mediante:

| Métrica | Target |
|---------|--------|
| **WER** (Word Error Rate) | < 15% |
| **Command Accuracy** | > 90% |
| **Latencia** | < 500ms (con GPU) |
| **Precisión Comandos** | > 85% |
| **Robustez a ruido** | 60dB SNR |

Ver: [`docs/EVALUATION.md`](docs/EVALUATION.md) (próximamente)

---

## 🎓 Memoria del TFG

La memoria incluirá:
1. **Introducción** y objetivos
2. **Estado del arte**: ASR local vs cloud
3. **Arquitectura del sistema**: Nodos ROS2, topics, mensajes
4. **Implementación**: Decisiones técnicas, código comentado
5. **Evaluación**: Benchmarks, comparativas, resultados
6. **Conclusiones**: Lecciones aprendidas, trabajo futuro

---

## 📞 Contacto y Profesor

- **Profesor**: [Tu Profesor]
- **Email**: [Email del profesor]
- **Plazo de entrega**: Antes de Junio de 2025

---

## 📄 Licencia

Este proyecto es de código abierto bajo licencia [MIT/GPL]. Ver `LICENSE.md`

---

## 🔗 Referencias Principales

- [ROS2 Jazzy Documentation](https://docs.ros.org/en/jazzy/)
- [Vosk ASR](https://alphacephalo.github.io/vosk-api/)
- [Whisper.cpp](https://github.com/ggerganov/whisper.cpp)
- [OpenAI Whisper API](https://platform.openai.com/docs/guides/speech-to-text)
- [Gazebo Simulator](http://gazebosim.org/)

---

## ✅ Checklist de Progreso

- [ ] Instalación de dependencias completada
- [ ] Modelo Vosk descargado y probado
- [ ] Primer nodo ASR funcionando
- [ ] Dataset de pruebas creado
- [ ] Integración Gazebo completada
- [ ] Evaluación de rendimiento documentada
- [ ] Migración a Whisper.cpp + GPU
- [ ] Comparativa cloud vs local
- [ ] Pruebas en robot físico
- [ ] Memoria TFG escrita
- [ ] Presentación preparada

---

**Última actualización**: Noviembre 2025

**Estado**: 🟡 En desarrollo - Fase 1 (Prototipo Vosk)
