si# Tabla Completa de Librerías Python - Robot Voice Commands TFG

## 📋 Todas las librerías que necesitas para empezar

| # | Librería | Versión | Instalación | Categoría | Descripción | Por qué la necesitas |
|----|----------|---------|------------|-----------|-------------|-------------------|
| **1** | `rclpy` | 0.18.0 | `pip install rclpy==0.18.0` | ROS2 Core | Cliente ROS2 en Python | Crear nodos ROS2 (asr_node, intent_parser, etc) |
| **2** | `geometry_msgs` | 0.0.12 | `pip install geometry_msgs==0.0.12` | ROS2 Messages | Mensajes de geometría (Twist, etc) | Publicar `/cmd_vel` para mover el robot |
| **3** | `std_msgs` | 0.0.10 | `pip install std_msgs==0.0.10` | ROS2 Messages | Mensajes estándar (String, Bool, etc) | Publicar transcripciones y estados |
| **4** | `sensor_msgs` | 0.0.11 | `pip install sensor_msgs==0.0.11` | ROS2 Messages | Mensajes de sensores (LaserScan, etc) | Leer datos de LIDAR para seguridad |
| **5** | `vosk` | 0.3.45 | `pip install vosk==0.3.45` | **ASR (Fase 1)** | **Motor de reconocimiento de voz offline** | **Transcribir comandos hablados en español** |
| **6** | `pysounddevice` | 0.4.6 | `pip install pysounddevice==0.4.6` | Audio Input | Captura de audio del micrófono | Grabar audio en tiempo real |
| **7** | `soundfile` | 0.12.1 | `pip install soundfile==0.12.1` | Audio I/O | Lectura/escritura de archivos WAV | Guardar y procesar archivos de audio |
| **8** | `numpy` | 1.24.3 | `pip install numpy==1.24.3` | Numerical | Operaciones con arrays numéricos | Procesamiento de señales de audio |
| **9** | `scipy` | 1.11.4 | `pip install scipy==1.11.4` | Signal Processing | Procesamiento avanzado de señales | Filtrado, análisis de audio |
| **10** | `PyYAML` | 6.0.1 | `pip install PyYAML==6.0.1` | Config Files | Parser de archivos YAML | Leer `config/intents.yaml` |
| **11** | `pydantic` | 2.5.0 | `pip install pydantic==2.5.0` | Data Validation | Validación de datos con tipos | Validar configuración e intents |
| **12** | `jiwer` | 3.0.1 | `pip install jiwer==3.0.1` | **Evaluation** | Calcular WER (Word Error Rate) | **Medir precisión del ASR** |
| **13** | `pytest` | 7.4.3 | `pip install pytest==7.4.3` | Testing | Framework de testing | Escribir y ejecutar tests |
| **14** | `python-dotenv` | 1.0.0 | `pip install python-dotenv==1.0.0` | Config | Cargar variables de entorno (.env) | Leer configuración desde .env |
| **15** | `black` | 23.12.0 | `pip install black==23.12.0` | Code Style | Formateador de código | Mantener código limpio (opcional) |
| **16** | `flake8` | 6.1.0 | `pip install flake8==6.1.0` | Linting | Verificador de estilo Python | Detectar errores de código (opcional) |
| **17** | `librosa` | 0.10.0 | `pip install librosa==0.10.0` | Audio Analysis | Análisis avanzado de audio | Extracción de features (Fase 2+) |

---

## 🎯 Tabla Simplificada: Lo que instalar AHORA vs DESPUÉS

### **FASE 1 - INSTALAR AHORA (Prototipo Vosk)**

| # | Librería | Razón |
|----|----------|-------|
| 1 | `rclpy` | Nodos ROS2 |
| 2 | `geometry_msgs` | Movimiento robot (`Twist`) |
| 3 | `std_msgs` | Mensajes texto |
| 4 | `vosk` | **ASR offline en español** |
| 5 | `pysounddevice` | Captura micrófono |
| 6 | `soundfile` | Procesar WAV |
| 7 | `numpy` | Procesamiento de audio |
| 8 | `scipy` | Filtrado de señales |
| 9 | `PyYAML` | Leer intents.yaml |
| 10 | `pydantic` | Validar config |
| 11 | `jiwer` | Medir WER |
| 12 | `pytest` | Testing |
| 13 | `python-dotenv` | Variables .env |

**Total Fase 1**: 13 librerías Python

---

### **FASE 2+ - INSTALAR DESPUÉS (Whisper.cpp + GPU)**

| # | Librería | Razón | Cuándo |
|----|----------|-------|--------|
| 14 | `librosa` | Análisis audio avanzado | Semana 8+ |
| 15 | `black` | Formato código | Opcional siempre |
| 16 | `flake8` | Linter | Opcional siempre |
| + | `whisper-python` | (si usamos Whisper Python en lugar de whisper.cpp) | Semana 9+ |

---

## 📥 Comando para instalar TODO (Fase 1)

```bash
pip install \
  rclpy==0.18.0 \
  geometry_msgs==0.0.12 \
  std_msgs==0.0.10 \
  sensor_msgs==0.0.11 \
  vosk==0.3.45 \
  pysounddevice==0.4.6 \
  soundfile==0.12.1 \
  numpy==1.24.3 \
  scipy==1.11.4 \
  PyYAML==6.0.1 \
  pydantic==2.5.0 \
  jiwer==3.0.1 \
  pytest==7.4.3 \
  python-dotenv==1.0.0
```

O simplemente:
```bash
pip install -r requirements.txt
```

---

## 🔍 ¿Qué hace cada librería?

### **ROS2 (Nodos y mensajería)**
- `rclpy`: Te permite crear nodos ROS2 que publican/suscriben topics
- `geometry_msgs`: Define el mensaje `Twist` para mover el robot
- `std_msgs`: Mensajes simples como `String` para transcripciones
- `sensor_msgs`: Para leer datos de LIDAR/sensores

### **ASR (Reconocimiento de Voz)**
- `vosk`: El corazón del proyecto. Transforma audio en texto
- `pysounddevice`: Captura audio del micrófono en tiempo real
- `soundfile`: Guarda y carga archivos WAV para pruebas

### **Procesamiento de Audio**
- `numpy`: Maneja arrays de audio como matrices numéricas
- `scipy`: Filtra ruido, analiza frecuencias, etc
- `librosa`: Extrae características de audio (Fase 2)

### **Configuración**
- `PyYAML`: Lee `intents.yaml` (mapeo frases → comandos)
- `pydantic`: Valida que los datos cumplan tipos esperados
- `python-dotenv`: Lee `.env` para variables de entorno

### **Evaluación y Testing**
- `jiwer`: Calcula WER (precisión del ASR)
- `pytest`: Ejecuta tests automáticos de tu código

### **Desarrollo (Opcional)**
- `black`: Formatea código automáticamente
- `flake8`: Detecta errores y mal estilo

---

## 📊 Desglose por Categoría

### **Categoría: ROS2 (Comunicación)**
```
Necesaria para: Crear nodos, comunicarse entre procesos
Instalar: rclpy, geometry_msgs, std_msgs, sensor_msgs
```

### **Categoría: ASR (Reconocimiento de Voz)**
```
Necesaria para: Convertir audio a texto en español
Instalar: vosk (la más importante)
```

### **Categoría: Audio (Captura y procesamiento)**
```
Necesaria para: Grabar, procesar, analizar audio
Instalar: pysounddevice, soundfile, numpy, scipy
```

### **Categoría: Configuración**
```
Necesaria para: Leer intents, variables de entorno
Instalar: PyYAML, pydantic, python-dotenv
```

### **Categoría: Testing & Evaluation**
```
Necesaria para: Medir precisión, escribir tests
Instalar: jiwer, pytest
```

---

## ✅ Checklist de Instalación

```bash
# 1. Crear entorno virtual
python3 -m venv venv
source venv/bin/activate

# 2. Actualizar pip
pip install --upgrade pip setuptools wheel

# 3. Instalar librerías (opción A: una por una)
pip install vosk==0.3.45
pip install pysounddevice==0.4.6
# ... etc

# 4. O instalar todas de una vez
pip install -r requirements.txt

# 5. Verificar instalación
python3 -c "import vosk; import rclpy; print('✓ Todo OK')"

# 6. Descargar modelo Vosk español
mkdir models
cd models
wget https://alphacephalo.github.io/vosk-api/models/vosk-model-small-es-0.42.zip
unzip vosk-model-small-es-0.42.zip
```

---

## 🎯 Respuesta Corta: ¿Cuál es la librería MÁS IMPORTANTE?

**`vosk`** - Sin ella, no hay reconocimiento de voz. Es el corazón del proyecto.

Luego:
- `pysounddevice` - para grabar
- `rclpy` - para integrar con ROS2
- `geometry_msgs` - para mover el robot

---

## 📝 Notas Importantes

1. **`vosk` es Python puro**: Se instala con pip, no hay compilación
2. **Modelo Vosk es aparte**: 50 MB, se descarga por separado
3. **Whisper.cpp (Fase 2) es C++**: Se compilará después, pero tiene Python wrapper
4. **ROS2 Jazzy ya debe estar instalado**: No lo instalamos con pip, viene del sistema
5. **GPU NVIDIA 1650**: Para Fase 2, no necesaria para Vosk

---

**¿Algo que aclarar sobre estas librerías?**
