<div align="center">

# 🎬 YouTube Shorts IA Transcriber

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) ![YouTube API](https://img.shields.io/badge/YouTube_API-FF0000?style=for-the-badge&logo=youtube&logoColor=white) ![OpenAI Whisper](https://img.shields.io/badge/OpenAI_Whisper-412991?style=for-the-badge&logo=openai&logoColor=white) ![Ollama](https://img.shields.io/badge/Ollama-000000?style=for-the-badge&logo=ollama&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)

[![test](https://github.com/Fontihate/Youtube-Shorts-IA-Transcriber/actions/workflows/test.yml/badge.svg)](https://github.com/Fontihate/Youtube-Shorts-IA-Transcriber/actions/workflows/test.yml)

</div>

Saca los Shorts más vistos de un canal, los transcribe y corrige el texto. La transcripción (Whisper) y la corrección (Llama 3 con Ollama) corren **en tu equipo**: no se paga por uso.

> **English:** Finds a channel's most viewed YouTube Shorts, transcribes them with Whisper and cleans up the text with a local LLM (Ollama). Streamlit UI or terminal, with CUDA acceleration when available.

![Pantalla del transcriptor](docs/transcriptor.png)
<p align="center"><sub>La aplicación, con datos de ejemplo</sub></p>

## ✨ Los tres pasos

```mermaid
flowchart LR
    A([Canal]) -->|API de YouTube| B[Shorts por visitas] --> C[(Excel)]
    C -->|yt-dlp + Whisper| D[Transcripción]
    D -->|Llama 3| E[Guion corregido]
```

| Paso | En la web | Por terminal |
|---|---|---|
| 1. Buscar los Shorts | Scraper de Canal | `python scraper_shorts.py` |
| 2. Transcribir | Transcriptor IA | `python procesador_ia.py` |
| 3. Corregir el texto | Restaurar Guiones | `python restaurador_guiones.py` |

## 🚀 Instalar

Necesitas Python 3.10 o superior, [FFmpeg](https://ffmpeg.org), [Ollama](https://ollama.com) con `ollama pull llama3` y una [clave de la API de YouTube](https://console.cloud.google.com/apis/library/youtube.googleapis.com).

```bash
git clone https://github.com/Fontihate/Youtube-Shorts-IA-Transcriber.git
cd Youtube-Shorts-IA-Transcriber
pip install -r requirements.txt
streamlit run app.py
```

La clave se escribe en la barra lateral y se guarda solo en tu equipo, en `API_KEYS.json`, que Git ignora.

## 🧠 Decisiones técnicas

- **Saber si es un Short.** La API no lo dice: se comprueba si la dirección `/shorts/` existe. Por terminal, con 20 comprobaciones a la vez.
- **Corregir sin inventar.** Temperatura 0 y ejemplos en el *prompt* para que el modelo solo toque ortografía y puntuación.
- **Sin restos.** El audio va a una carpeta temporal que se borra siempre, aunque algo falle.

## 🧪 Pruebas

`python test_shorts.py`: no necesita red, modelos ni claves.

> Diseñado, estructurado y supervisado por mí, con herramientas de IA como asistente de código.

## 📄 Licencia

[MIT](LICENSE.txt) · Hecho por [Fontihate](https://github.com/Fontihate)
