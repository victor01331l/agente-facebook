"""
Paso 3: Superpone texto profesional sobre la imagen de fondo.
Pillow puro: texto nítido, tipografía elegante, decoraciones doradas.
Resultado similar a las imágenes 1-7 de los ejemplos.
"""
import json, textwrap
from PIL import Image, ImageDraw, ImageFont

ANCHO, ALTO = 1080, 1350  # Formato vertical Instagram/Facebook


def cargar_fuente(tamaño, negrita=False):
    """Intenta cargar fuentes descargadas, si no usa las del sistema."""
    rutas = (
        ["assets/fonts/Cinzel-Bold.ttf",
         "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
         "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"]
        if negrita else
        ["assets/fonts/OpenSans.ttf",
         "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
         "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"]
    )
    for ruta in rutas:
        try:
            return ImageFont.truetype(ruta, tamaño)
        except Exception:
            continue
    return ImageFont.load_default()


def preparar_fondo(img):
    """Resize con crop centrado + overlays oscuros para legibilidad."""
    # Resize manteniendo aspecto
    ratio = max(ANCHO / img.width, ALTO / img.height)
    nw, nh = int(img.width * ratio), int(img.height * ratio)
    img = img.resize((nw, nh), Image.LANCZOS)

    # Crop centrado
    left = (nw - ANCHO) // 2
    top  = (nh - ALTO)  // 2
    img  = img.crop((left, top, left + ANCHO, top + ALTO)).convert("RGBA")

    # Banda oscura superior (zona del título)
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    for i in range(300):
        alpha = int(190 * (1 - i / 300))
        d.line([(0, i), (ANCHO, i)], fill=(0, 0, 0, alpha))

    # Banda oscura inferior
    for i in range(220):
        alpha = int(170 * (1 - i / 220))
        d.line([(0, ALTO - i), (ANCHO, ALTO - i)], fill=(0, 0, 0, alpha))

    # Overlay central semitransparente
    centro = Image.new("RGBA", img.size, (0, 0, 0, 105))
    img = Image.alpha_composite(img, centro)
    img = Image.alpha_composite(img, overlay)
    return img.convert("RGB")


def sombra_texto(draw, texto, x, y, fuente, color=(255, 255, 255), offset=4):
    """Texto con sombra difusa para máxima legibilidad sobre cualquier fondo."""
    for dx in range(-offset, offset + 1, 2):
        for dy in range(-offset, offset + 1, 2):
            a = max(0, 130 - abs(dx) * 15 - abs(dy) * 15)
            draw.text((x + dx, y + dy), texto, font=fuente, fill=(0, 0, 0, a))
    draw.text((x, y), texto, font=fuente, fill=color)


def cx_texto(draw, texto, fuente):
    """Retorna X para centrar horizontalmente."""
    bb = draw.textbbox((0, 0), texto, font=fuente)
    return (ANCHO - (bb[2] - bb[0])) // 2


def crear_imagen_final(contenido):
    img = preparar_fondo(Image.open("fondo_raw.jpg").convert("RGB"))
    draw = ImageDraw.Draw(img, "RGBA")

    ORO    = (212, 175, 55)
    BLANCO = (255, 255, 255)
    GRIS   = (200, 200, 200)
    cx     = ANCHO // 2

    f_titulo = cargar_fuente(54, negrita=True)
    f_frase  = cargar_fuente(43)
    f_sub    = cargar_fuente(29)

    # ── Decoración superior ───────────────────────────────────────
    y0 = 52
    draw.line([(60, y0),     (ANCHO - 60, y0)],     fill=ORO, width=1)
    draw.line([(60, y0 + 7), (ANCHO - 60, y0 + 7)], fill=ORO, width=1)
    draw.polygon([(cx - 9, y0 + 3), (cx, y0 - 6),
                  (cx + 9, y0 + 3), (cx, y0 + 12)], fill=ORO)

    # ── Título ───────────────────────────────────────────────────
    titulo = contenido.get("titulo", "").upper()
    y_tit  = 82
    sombra_texto(draw, titulo, cx_texto(draw, titulo, f_titulo),
                 y_tit, f_titulo, color=ORO)

    # Línea bajo título
    y_lin = y_tit + 72
    draw.line([(60, y_lin), (ANCHO - 60, y_lin)], fill=ORO, width=1)

    # ── Frase principal ──────────────────────────────────────────
    frase  = contenido.get("frase", "")
    lineas = textwrap.wrap(frase, width=25)
    h_lin  = 70
    h_bloque = len(lineas) * h_lin
    y_ini  = (ALTO - h_bloque) // 2 - 30

    for i, linea in enumerate(lineas):
        sombra_texto(draw, linea,
                     cx_texto(draw, linea, f_frase),
                     y_ini + i * h_lin,
                     f_frase, color=BLANCO)

    # ── Subtítulo / autor ────────────────────────────────────────
    sub = contenido.get("subtitulo")
    if sub:
        texto_sub = f"— {sub} —"
        y_sub = y_ini + h_bloque + 38
        sombra_texto(draw, texto_sub,
                     cx_texto(draw, texto_sub, f_sub),
                     y_sub, f_sub, color=GRIS)

    # ── Decoración inferior ──────────────────────────────────────
    yi = ALTO - 70
    draw.line([(60, yi),     (ANCHO - 60, yi)],     fill=ORO, width=1)
    draw.line([(60, yi + 7), (ANCHO - 60, yi + 7)], fill=ORO, width=1)
    draw.polygon([(cx - 9, yi + 3), (cx, yi - 6),
                  (cx + 9, yi + 3), (cx, yi + 12)], fill=ORO)

    img.save("imagen_final.jpg", quality=96, optimize=True)
    print("✅ imagen_final.jpg — texto profesional superpuesto")


if __name__ == "__main__":
    with open("contenido.json", "r", encoding="utf-8") as f:
        contenido = json.load(f)
    crear_imagen_final(contenido)
