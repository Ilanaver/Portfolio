"""Video de ejemplo por idioma en la página de un proyecto.

El video llega YA preparado para web (H.264, liviano, sin metadatos) con `scripts/preparar_video.py`, que corre en
local con ffmpeg: el Action no recodifica nada, solo valida y copia. El póster sí se reprocesa (WebP sin metadatos).

- Tipo real por los bytes (caja `ftyp` de MP4), ≤ 8 MB por video.
- `public/proyectos/<slug>-<idioma>.mp4` y `<slug>-<idioma>-poster.webp`; si no hay versión en inglés, `en`
  apunta a los archivos de `es`.
- Solo se reescribe un archivo si su contenido cambió (sin diff → sin commit).
"""

import io

from PIL import Image

from portfolio.imagenes import solo_pixeles

BYTES_MAXIMOS = 8 * 1024 * 1024
CARPETA_PUBLICA = "/proyectos/"
CALIDAD_POSTER = 80
IDIOMAS = ("es", "en")


class ErrorVideo(Exception):
    """tipo: video_invalido. motivo genérico (formato, tamaño, poster), sin texto del repo."""

    def __init__(self, motivo):
        super().__init__("video_invalido")
        self.tipo = "video_invalido"
        self.motivo = motivo


def es_mp4(contenido):
    return len(contenido) > 12 and contenido[4:8] == b"ftyp"


def validar_mp4(contenido):
    if len(contenido) > BYTES_MAXIMOS:
        raise ErrorVideo("tamaño")
    if not es_mp4(contenido):
        raise ErrorVideo("formato")


def poster_webp(contenido):
    """Re-codifica el póster a WebP sin metadatos. Devuelve (bytes, (ancho, alto))."""
    try:
        with Image.open(io.BytesIO(contenido)) as imagen:
            imagen.load()
            limpia = solo_pixeles(imagen)
    except Exception:
        raise ErrorVideo("poster") from None
    salida = io.BytesIO()
    limpia.save(salida, format="WEBP", quality=CALIDAD_POSTER, method=6)
    return salida.getvalue(), limpia.size


def escribir_si_cambio(ruta, contenido):
    if ruta.exists() and ruta.read_bytes() == contenido:
        return False
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_bytes(contenido)
    return True


def rutas_de_idioma(video, idioma):
    """(archivo, poster) del idioma; inglés sin archivo propio → los de español."""
    if idioma == "en" and video["en"] is not None:
        return video["en"]["archivo"], video["en"]["poster"]
    return video["es"]["archivo"], video["es"]["poster"]


def publicar_video(video, slug, leer, carpeta_destino):
    """Valida y copia los videos y pósters. Devuelve el objeto `video` de la salida.

    video: normalizado por archivo_estandar ({"es": {archivo, poster}, "en": {...} | None, "descripcion": {es, en}}).
    leer: función ruta relativa → bytes (archivo del repo o del proyecto extra).
    """
    salida = {"descripcion": dict(video["descripcion"])}
    publicados = {}
    for idioma in IDIOMAS:
        archivo, poster = rutas_de_idioma(video, idioma)
        if (archivo, poster) in publicados:
            salida[idioma] = dict(publicados[(archivo, poster)])
            continue
        mp4 = leer(archivo)
        validar_mp4(mp4)
        imagen, medida = poster_webp(leer(poster))
        base = slug + "-" + idioma
        escribir_si_cambio(carpeta_destino / (base + ".mp4"), mp4)
        escribir_si_cambio(carpeta_destino / (base + "-poster.webp"), imagen)
        datos = {
            "mp4": CARPETA_PUBLICA + base + ".mp4",
            "poster": CARPETA_PUBLICA + base + "-poster.webp",
            "ancho": medida[0],
            "alto": medida[1],
        }
        publicados[(archivo, poster)] = datos
        salida[idioma] = dict(datos)
    return salida
