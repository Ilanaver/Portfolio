"""videos.py y su integración: validación, copia sin reescrituras, inglés de respaldo, limpieza y privados."""

import io

import pytest
from PIL import Image

from portfolio.archivo_estandar import leer_archivo_estandar
from portfolio.salida import limpiar_imagenes
from portfolio.videos import BYTES_MAXIMOS, ErrorVideo, publicar_video

from tests.utiles import FIXTURES

MP4 = b"\x00\x00\x00\x18ftypisom" + b"\x00" * 64


def poster_png():
    salida = io.BytesIO()
    imagen = Image.new("RGB", (72, 128), (10, 20, 30))
    imagen.save(salida, format="PNG", pnginfo=None)
    return salida.getvalue()


def video(con_ingles=True):
    datos = {
        "es": {"archivo": "videos/a-es.mp4", "poster": "videos/a-es.png"},
        "en": None,
        "descripcion": {"es": "Ejemplo", "en": "Sample"},
    }
    if con_ingles:
        datos["en"] = {"archivo": "videos/a-en.mp4", "poster": "videos/a-en.png"}
    return datos


def lector(archivos):
    return lambda ruta: archivos[ruta]


def archivos_de_prueba():
    return {
        "videos/a-es.mp4": MP4 + b"es",
        "videos/a-en.mp4": MP4 + b"en",
        "videos/a-es.png": poster_png(),
        "videos/a-en.png": poster_png(),
    }


def test_publica_un_video_por_idioma(tmp_path):
    salida = publicar_video(video(), "app", lector(archivos_de_prueba()), tmp_path)
    assert salida["es"] == {"mp4": "/proyectos/app-es.mp4", "poster": "/proyectos/app-es-poster.webp", "ancho": 72, "alto": 128}
    assert salida["en"]["mp4"] == "/proyectos/app-en.mp4"
    assert (tmp_path / "app-es.mp4").read_bytes() == MP4 + b"es"
    assert (tmp_path / "app-en.mp4").read_bytes() == MP4 + b"en"
    with Image.open(tmp_path / "app-es-poster.webp") as poster:
        assert poster.format == "WEBP" and not poster.getexif()


def test_sin_ingles_usa_los_archivos_de_espanol(tmp_path):
    salida = publicar_video(video(con_ingles=False), "app", lector(archivos_de_prueba()), tmp_path)
    assert salida["en"] == salida["es"]
    assert not (tmp_path / "app-en.mp4").exists()


def test_no_reescribe_si_no_cambio(tmp_path):
    publicar_video(video(), "app", lector(archivos_de_prueba()), tmp_path)
    marcas = {}
    for ruta in tmp_path.iterdir():
        marcas[ruta.name] = ruta.stat().st_mtime_ns
    publicar_video(video(), "app", lector(archivos_de_prueba()), tmp_path)
    for ruta in tmp_path.iterdir():
        assert ruta.stat().st_mtime_ns == marcas[ruta.name]


@pytest.mark.parametrize("contenido,motivo", [(b"no es un video", "formato"), (MP4 + b"\0" * BYTES_MAXIMOS, "tamaño")])
def test_video_invalido(tmp_path, contenido, motivo):
    archivos = archivos_de_prueba()
    archivos["videos/a-es.mp4"] = contenido
    with pytest.raises(ErrorVideo) as error:
        publicar_video(video(), "app", lector(archivos), tmp_path)
    assert error.value.tipo == "video_invalido" and error.value.motivo == motivo


def test_poster_invalido(tmp_path):
    archivos = archivos_de_prueba()
    archivos["videos/a-es.png"] = b"no es imagen"
    with pytest.raises(ErrorVideo) as error:
        publicar_video(video(), "app", lector(archivos), tmp_path)
    assert error.value.motivo == "poster"


def test_limpiar_conserva_videos_usados_y_borra_huerfanos(tmp_path):
    proyecto = {"imagen": None, "video": publicar_video(video(), "app", lector(archivos_de_prueba()), tmp_path)}
    (tmp_path / "viejo-es.mp4").write_bytes(MP4)
    (tmp_path / "viejo-es-poster.webp").write_bytes(b"w")
    assert limpiar_imagenes([proyecto], tmp_path) == ["viejo-es-poster.webp", "viejo-es.mp4"]
    assert (tmp_path / "app-es.mp4").exists() and (tmp_path / "app-en-poster.webp").exists()


def test_archivo_estandar_normaliza_el_video():
    texto = (FIXTURES / "portfolio" / "valido.md").read_text(encoding="utf-8").replace(
        "bitacora:\n",
        "video:\n  archivo: docs/v-es.mp4\n  poster: docs/v-es.png\n  descripcion: Ejemplo\nbitacora:\n",
        1,
    )
    contexto = {"tipo": "repo", "es_privado": False, "nombre_repo": "x", "creado": "2025-01-01"}
    datos = leer_archivo_estandar(texto, contexto)["datos"]
    assert datos["video"] == {
        "es": {"archivo": "docs/v-es.mp4", "poster": "docs/v-es.png"},
        "en": None,
        "descripcion": {"es": "Ejemplo", "en": None},
    }
