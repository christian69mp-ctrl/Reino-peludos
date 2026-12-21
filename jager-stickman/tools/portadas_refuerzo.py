"""Portadas-hook para Instagram de los Shorts ya publicados (Krampus, Perchta, Mari Lwyd).
Fotograma del propio vídeo animado + amenaza grande arriba + pregunta de dos bandos abajo."""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f"{R}/salida/portadas_refuerzo"
F = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
P = [
    ("n02_krampus", 0.5, ["TE METE", "EN EL SACO"], "¿REGALO O PALOS?"),
    ("n04_perchta", 0.5, ["TE ABRE", "LA TRIPA"], "¿TE SALVARÍAS?"),
    ("n05_mari", 0.5, ["UNA CALAVERA", "EN TU PUERTA"], "¿LE GANARÍAS?"),
    ("n11_espumillon", 1.0, ["TU ÁRBOL", "TE ENVENENABA"], "¿ESPUMILLÓN O BOLAS?", 1560),
    ("n14_titanic", 1.0, ["BAÑERA", "PARA 700"], "¿EN QUÉ CLASE IRÍAS TÚ?", 1560),
    ("n17_radio", 1.0, ["RADIO", "EN TU CARA"], "¿TE LA HABRÍAS ECHADO?", 1560),
    ("n12_tesoro", 1.0, ["VAS A CAVAR", "PARA NADA"], "¿ENTERRARLO O GASTARLO?", 1560),
    ("n13_cuevas", 1.0, ["TE DESPERTARÍA", "UN OSO"], "¿CABAÑA DE HUESOS DE MAMUT?", 1560),
    ("n16_pis", 1.0, ["TU ROPA", "OLERÍA A PIS"], "¿TE PONDRÍAS ESTA TOGA?", 1560),
    ("n15_tripp", 1.0, ["VAS A VER", "GATITOS"], "¿CUÁNTO HAS AGUANTADO SIN DORMIR?", 1560),
    ("n18_cabra", 5.7, ["PEOR QUE", "KRAMPUS"], "¿KRAMPUS O LA CABRA?", 1560),
    ("n19_kalli", 5.9, ["NO ES", "PAPÁ NOEL"], "¿KRAMPUS O UN KALLIKÁNTZARO?", 1560),
    ("n20_kraken", 5.8, ["NO BAJES", "DEL BARCO"], "¿KRAMPUS O EL KRAKEN?", 1560),
    ("n21_oso", 2.6, ["NO ENTRES", "EN LA CUEVA"], "¿CUEVA O FUERA?", 1560),
    ("n22_pisadiella", 2.6, ["NO ABRAS", "LOS OJOS"], "¿GRITAR O HACERTE EL DORMIDO?", 1560),
    ("n23_gong", 3.0, ["NO ABRAS", "LA VENTANA"], "¿LO HARÍAS POR MUCHO DINERO?", 1560),
    ("n24_iceberg", 4.0, ["NO SIGAS", "RECTO"], "¿GIRAR O CHOCAR DE FRENTE?", 1560),
    ("n25_arsenico", 4.6, ["NO TOQUES", "LA PARED"], "¿A LA MODA O VIVO?", 1560),
]
RED, YEL, WHITE, DARK = (228, 32, 38), (255, 214, 0), (255, 255, 255), (20, 16, 22)

def band(d, img, y, h, col, alpha):
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle([0, y, img.width, y + h], fill=col + (alpha,))
    return Image.alpha_composite(img, ov)

def fit(text, maxw, size):
    while True:
        f = ImageFont.truetype(F, size)
        if f.getlength(text) <= maxw or size < 40: return f
        size -= 4

def centered(d, text, y, f, fill, stroke=10):
    w = f.getlength(text)
    d.text(((1080 - w) / 2, y), text, font=f, fill=fill, stroke_width=stroke, stroke_fill=DARK)

os.makedirs(OUT, exist_ok=True)
for sid, t, hook, preg, *rest in P:
    yq = rest[0] if rest else 1160
    png = f"{OUT}/_{sid}.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", f"{R}/salida/shorts/{sid}.mp4",
                    "-frames:v", "1", png], check=True)
    img = Image.open(png).convert("RGBA")
    img = band(None, img, 150, 420, DARK, 250)      # tapa el sticker original: el gancho manda
    img = band(None, img, yq, 200, DARK, 240)       # tapa los subtítulos (o, si yq≠1160, deja ver la escena y los subtítulos)
    d = ImageDraw.Draw(img)
    f1 = fit(max(hook, key=len), 1000, 170)
    centered(d, hook[0], 190, f1, WHITE)
    centered(d, hook[1], 370, f1, YEL if sid != "n04_perchta" else RED)
    f2 = fit(preg, 980, 110)
    centered(d, preg, yq + 35, f2, WHITE, 8)
    img.convert("RGB").save(f"{OUT}/{sid}_portada_IG.jpg", quality=92)
    os.remove(png)
    print(sid)
