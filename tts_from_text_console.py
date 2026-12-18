import sys
import numpy as np
import soundfile as sf
from mlx_audio.tts.utils import load_model

def main():
    if len(sys.argv) < 2:
        print("Uso: python tts_from_text_console.py \"Tu texto aquí\" [voz] [lang_code]")
        sys.exit(1)

    text   = sys.argv[1]
    voice  = sys.argv[2] if len(sys.argv) > 2 else "ef_dora"
    lang   = sys.argv[3] if len(sys.argv) > 3 else "e"

    print(f"🎙️  Voz: {voice} | Idioma: {lang}")
    print(f"📝 {text}")

    model = load_model("mlx-community/Kokoro-82M-4bit")

    chunks = []
    for result in model.generate(text=text, voice=voice, speed=1.0, lang_code=lang):
        chunks.append(np.array(result.audio))

    audio = np.concatenate(chunks)
    sf.write("output.wav", audio, 24000)
    print("✅ Guardado: output.wav")

if __name__ == "__main__":
    main()

