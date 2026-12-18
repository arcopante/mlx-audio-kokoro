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

