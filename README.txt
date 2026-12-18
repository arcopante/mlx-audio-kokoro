Requisitos: Mac con Apple Silicon (M1 o superior) y Python 3.10+.

1. Instalar espeak-ng (necesario para español)
# macOS
brew install espeak-ng

2. Crear un entorno virtual
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip

3. Instalar mlx-audio con dependencias TTS
pip install "mlx-audio[tts]"

4. Descargar el modelo spaCy (requerido por el pipeline)
pip install "spacy>=3.8,<4"
python -m spacy download en_core_web_sm

5. Descargas resto de módulos de Kokoro
pip install misaki num2words phonemizer-fork espeakng-loader

6. Script de prueba en Python
Crea un archivo test_kokoro.py:

from mlx_audio.tts.utils import load_model
import soundfile as sf
import numpy as np

# Cargar el modelo 4-bit
model = load_model("mlx-community/Kokoro-82M-4bit")

# Generar audio en español
for result in model.generate(
    text="Hola, esta es una prueba de voz en español con Kokoro.",
    voice="ef_dora",       # femenina en español
    speed=1.0,
    lang_code="e"          # español
):
    audio = np.array(result.audio)
    sf.write("prueba_espanol.wav", audio, 24000)
    print("✅ Guardado: prueba_espanol.wav")

7. Ejecutar
python test_kokoro.py

La primera vez descargará el modelo (~270 MB) desde Hugging Face y lo cacheará. El resultado será un WAV a 24 kHz.

