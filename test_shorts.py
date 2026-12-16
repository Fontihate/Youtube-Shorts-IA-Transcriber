"""python test_shorts.py: sin red ni modelos; Whisper, torch, yt-dlp, YouTube y Ollama son falsos."""

import os
import sys
from unittest.mock import MagicMock

for name in ("whisper", "torch", "ollama", "googleapiclient", "googleapiclient.discovery", "yt_dlp"):
    sys.modules[name] = MagicMock()
import procesador_ia as p  # noqa: E402
import restaurador_guiones as r  # noqa: E402

for ext in ("m4a", "webm"):  # no todos los vídeos tienen m4a
    visto = []

    class Descarga:
        def __init__(self, opts):
            self.ruta = opts["outtmpl"] % {"ext": ext}

        def __enter__(self):
            return self

        def __exit__(self, *a):
            pass

        def download(self, links):
            with open(self.ruta, "w") as f:
                f.write("audio")

    class Modelo:
        def transcribe(self, ruta, fp16):
            visto.append(ruta)
            with open(ruta) as f:
                assert f.read() == "audio"
            return {"text": " Hola "}

    p.YoutubeDL = Descarga
    assert p.transcribir_audio("link", Modelo()) == "Hola"
    assert visto[0].endswith(ext) and not os.path.exists(os.path.dirname(visto[0]))  # no deja restos

limpiar = r.limpiar_basura_ia
assert limpiar("Este vídeo va de gatos.") == "Este vídeo va de gatos."
assert limpiar("Aquí tienes el guion corregido:\n\nEste vídeo va de gatos.") == "Este vídeo va de gatos."
assert limpiar("Hoy toca:\nAquí va la lista.") == "Hoy toca:\n\nAquí va la lista."
r.ollama.chat.side_effect = ConnectionError("apagado")
assert r.restaurar_guion_con_ia("x") is None  # un error no se guarda como guion
print("ok")
