"""Prepara un video para el portfolio (LOCAL, usa ffmpeg; no corre en el Action).

- Recodifica a H.264 + AAC liviano para web (lado corto 720 px, CRF 26, audio 96 kb/s), con `faststart` para que
  empiece a reproducirse antes de bajar entero.
- Saca TODOS los metadatos (título, comentario, encoder, fechas) y deja el contenedor en modo bit-exacto.
- Genera el póster (un cuadro del video) en WebP, sin metadatos.

Uso:
  python -X utf8 scripts/preparar_video.py ORIGEN.mp4 DESTINO_SIN_EXTENSION [--segundo-poster 0.5]
  → DESTINO.mp4 y DESTINO.webp
"""

import argparse
import io
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image

LADO_CORTO = 720
CRF = 26
AUDIO = "96k"
CALIDAD_POSTER = 80


def ffmpeg():
    ruta = shutil.which("ffmpeg")
    if ruta is None:
        raise SystemExit("No encontré ffmpeg en el PATH.")
    return ruta


def recodificar(origen, destino):
    # Escala para que el lado corto quede en 720 (sin agrandar), números pares para H.264.
    filtro = "scale='if(gt(iw,ih),-2,min(iw,{0}))':'if(gt(iw,ih),min(ih,{0}),-2)'".format(LADO_CORTO)
    comando = [
        ffmpeg(), "-v", "error", "-y", "-i", str(origen),
        "-map", "0:v:0", "-map", "0:a:0?",
        "-vf", filtro, "-c:v", "libx264", "-preset", "slow", "-crf", str(CRF), "-pix_fmt", "yuv420p",
        "-profile:v", "high", "-c:a", "aac", "-b:a", AUDIO,
        "-map_metadata", "-1", "-map_chapters", "-1", "-fflags", "+bitexact", "-flags:v", "+bitexact",
        "-flags:a", "+bitexact", "-metadata:s:v", "encoder=", "-metadata:s:a", "encoder=",
        "-movflags", "+faststart",
        str(destino),
    ]
    subprocess.run(comando, check=True)


def poster(origen, destino, segundo):
    comando = [ffmpeg(), "-v", "error", "-ss", str(segundo), "-i", str(origen), "-frames:v", "1", "-f", "image2pipe",
               "-vcodec", "png", "-"]
    cuadro = subprocess.run(comando, check=True, capture_output=True).stdout
    with Image.open(io.BytesIO(cuadro)) as imagen:
        limpia = Image.new("RGB", imagen.size)
        limpia.paste(imagen.convert("RGB"))
    escala = LADO_CORTO / min(limpia.size)
    if escala < 1:
        limpia = limpia.resize((round(limpia.width * escala), round(limpia.height * escala)), Image.Resampling.LANCZOS)
    limpia.save(destino, format="WEBP", quality=CALIDAD_POSTER, method=6)
    return limpia.size


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("origen")
    parser.add_argument("destino", help="ruta sin extensión: se escriben .mp4 y .webp")
    parser.add_argument("--segundo-poster", dest="segundo", type=float, default=0.5)
    opciones = parser.parse_args()
    destino = Path(opciones.destino)
    destino.parent.mkdir(parents=True, exist_ok=True)
    recodificar(opciones.origen, destino.with_suffix(".mp4"))
    medida = poster(opciones.origen, destino.with_suffix(".webp"), opciones.segundo)
    tamano = destino.with_suffix(".mp4").stat().st_size
    print(destino.with_suffix(".mp4").name, round(tamano / 1e6, 2), "MB · póster", medida)
    return 0


if __name__ == "__main__":
    sys.exit(main())
