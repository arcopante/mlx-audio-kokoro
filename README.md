# 🎙️ TTS en español con Kokoro (mlx-audio) en Apple Silicon

Pruebas de síntesis de voz en español usando [mlx-audio](https://github.com/Blaizzy/mlx-audio)
y el modelo `mlx-community/Kokoro-82M-4bit` en un Mac con Apple Silicon.

## Requisitos

- Mac con Apple Silicon (M1 o superior)
- Python 3.10+
- [Homebrew](https://brew.sh)

## Instalación

1. Instalar `espeak-ng` (necesario para el español):

   ```bash
   brew install espeak-ng
   ```

2. Crear y activar el entorno virtual:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install --upgrade pip
   ```

3. Instalar dependencias (con el venv activado):

   ```bash
   pip install "mlx-audio[tts]"
   pip install "spacy>=3.8,<4"
   python -m spacy download en_core_web_sm
   pip install misaki num2words phonemizer-fork espeakng-loader
   ```

## Uso

La primera vez se descargará el modelo (~270 MB) desde Hugging Face y quedará en caché.

- **Prueba básica** (genera `prueba_espanol.wav`):

  ```bash
  python test_kokoro.py
  ```

- **Texto desde un archivo `.txt`** (genera un `.wav` con el mismo nombre):

  ```bash
  python tts_from_file.py prueba.txt              # voz ef_dora, español
  python tts_from_file.py prueba.txt ef_dora e
  ```

- **Texto desde la consola** (genera `output.wav`):

  ```bash
  python tts_from_text_console.py "Hola, mundo"
  python tts_from_text_console.py "Hello" af_heart a
  ```

Parámetros opcionales: `voz` (por defecto `ef_dora`, femenina en español) y
`lang_code` (`e` = español, `a` = inglés, `f` = francés...).

## Audios de ejemplo

En el repositorio se incluyen `prueba_espanol.wav`, `prueba.wav` y `prueba2.wav`,
generados con los scripts anteriores (WAV a 24 kHz).
