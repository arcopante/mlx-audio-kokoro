import sys
import numpy as np
import soundfile as sf
from mlx_audio.tts.utils import load_model

def main():
    if len(sys.argv) < 2:
        print("Uso: python tts_from_file.py <archivo.txt> [voz] [lang_code]")
        sys.exit(1)

    filepath = sys.argv[1]
    voice    = sys.argv[2] if len(sys.argv) > 2 else "ef_dora"
    lang     = sys.argv[3] if len(sys.argv) > 3 else "e"

    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read().strip()

    if not text:
        print("El archivo está vacío.")
        sys.exit(1)

    print(f"📄 Leyendo: {filepath}")
    print(f"🎙️  Voz: {voice} | Idioma: {lang}")
    print(f"📝 Texto ({len(text)} chars): {text[:80]}...")

    model = load_model("mlx-community/Kokoro-82M-4bit")

    chunks = []
    for result in model.generate(text=text, voice=voice, speed=1.0, lang_code=lang):
        chunks.append(np.array(result.audio))

    audio = np.concatenate(chunks)
    out = filepath.replace(".txt", ".wav")
    sf.write(out, audio, 24000)
    print(f"✅ Guardado: {out}")

if __name__ == "__main__":
    main()

