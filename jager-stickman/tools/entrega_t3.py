"""Entrega de la tanda 3 (Reels tanda 2 · 28-12): por cada reel, en el orden de publicación, deja en salida/reels_t3/entrega/
  NN_<sid>.mp4 (≤ 7 MB, 1080x1920 si cabe; si no, 720x1280 a más bitrate, con el texto nítido),
  NN_<sid>_portada.jpg (1080x1920) y NN_<sid>.txt (título, texto de Instagram, texto de Shorts, color del ciclo).
Uso: python3 tools/entrega_t3.py [--guia]   (--guia usa los *_GUIA.mp4 sin voz)."""
import os, subprocess, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R)
GUIA = "--guia" in sys.argv
OUT = "salida/reels_t3/entrega"; os.makedirs(OUT, exist_ok=True)
COLOR = {"A": "AMARILLO (#F5A623)", "B": "AZUL CIELO (#4FC3F7)", "C": "MENTA (#2EC4B6)"}
# (sid, color, título, gancho IG, pregunta, hashtags, parte 1)
R10 = [
    ("t3_10_gryla", "A", "Su dueña COME NIÑOS 😱 (el Gato de Navidad tiene jefa)",
     "El Gato de Navidad no es lo peor de la Navidad islandesa: su dueña, Grýla, baja de las montañas a por los niños que se portan mal 😬",
     "¿Quién da más miedo: Grýla o el gato?", "#navidad #islandia #leyendas #curiosidades #historia", "El Gato de Navidad que te come"),
    ("t3_03_radio", "B", "Se bebió 1.400 botellas de AGUA CON RADIO ☢️",
     "Un millonario se tomaba a diario un «tónico» de agua con radio… y el titular del periódico cuando murió es de no creer ☢️",
     "¿Te la habrías bebido?", "#historia #curiosidades #radiactivo #ciencia #datoscuriosos", "La crema de belleza con radio"),
    ("t3_01_trex", "C", "Los bracitos del T. rex levantaban 200 KILOS 🦖",
     "Ese bracito ridículo levantaba más que tú: unos 200 kilos POR BRAZO 💪🦖",
     "¿Sobrevivirías al «abrazo» de un T. rex?", "#dinosaurios #trex #ciencia #curiosidades #paleontologia", "El T. rex vivió más cerca de ti que del estegosaurio"),
    ("t3_04_llave", "A", "Al Titanic le FALTABA UNA LLAVE 🔑🚢",
     "Los vigías del Titanic no tenían prismáticos… porque alguien se fue con la llave del armario en el bolsillo 🔑",
     "¿Lo habrían esquivado con prismáticos? Sí o no", "#titanic #historia #curiosidades #misterio #datoscuriosos", "Dos bañeras para 700 pasajeros"),
    ("t3_09_barril", "B", "El BARRIL de San Nicolás (la leyenda que no te contaron) 🎅",
     "El origen de Papá Noel no es un trineo: es un barril. Y la leyenda es más bestia de lo que crees 🎅",
     "¿Conocías esta leyenda? Sí o no", "#navidad #papanoel #leyendas #historia #curiosidades", "Los huesos robados de San Nicolás"),
    ("t3_07_vikingos", "C", "Los vikingos SE PEINABAN más que tú 💇‍♂️⚔️",
     "Los guerreros más temidos de Europa… y un cronista se quejaba de que se peinaban a diario para ligar 😂",
     "¿Vikingo presumido o vikingo sucio?", "#vikingos #historia #curiosidades #edadmedia #datoscuriosos", "El casco con cuernos nunca existió"),
    ("t3_08_rayosx", "A", "RAYOS X para comprarte zapatos 🦶☢️",
     "En los años 50, para probarte zapatos metías el pie en una máquina de rayos X… y los niños hacían cola para jugar 😳",
     "¿Te habrías metido? Sí o no", "#historia #curiosidades #años50 #ciencia #datoscuriosos", "El juguete con uranio de 1950"),
    ("t3_05_tesoro", "B", "El ÚNICO pirata que enterró un tesoro 🏴‍☠️",
     "Los piratas no enterraban tesoros… salvo uno. Y le salió fatal 🏴‍☠️",
     "¿Enterrarlo o gastarlo?", "#piratas #historia #tesoro #curiosidades #datoscuriosos", "Los piratas no enterraban tesoros"),
    ("t3_06_arbol", "C", "Árbol de Navidad de PLUMAS DE GANSO 🎄🪿",
     "El primer árbol de Navidad artificial era de plumas de ganso teñidas de verde… y lo decoraban con velas de verdad 🔥",
     "¿Lo pondrías en tu salón? Sí o no", "#navidad #arboldenavidad #historia #curiosidades #datoscuriosos", "El espumillón era de plomo"),
    ("t3_02_tabla", "A", "Lo de CAMINAR POR LA TABLA es casi mentira 🏴‍☠️",
     "Lo más famoso de los piratas… es lo que menos hacían 🏴‍☠️",
     "¿Qué otro mito pirata te creías?", "#piratas #historia #mitos #curiosidades #datoscuriosos", "Los piratas tenían seguro médico"),
]


def comprime(src, dst):
    for res, br in ((1080, "1500k"), (1080, "1150k"), (720, "1200k"), (720, "900k")):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", f"scale={res}:-2:flags=lanczos", "-c:v", "libx264", "-preset", "slow",
                        "-b:v", br, "-maxrate", br, "-bufsize", "3M", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", dst], check=True)
        if os.path.getsize(dst) <= 7 * 1024 * 1024:
            return res, br
    return res, br


for n, (sid, cl, titulo, gancho, preg, tags, parte1) in enumerate(R10, 1):
    base = f"{OUT}/{n:02d}_{sid}"
    src = f"salida/reels_t3/{sid}{'_GUIA' if GUIA else ''}.mp4"
    if os.path.exists(src):
        res, br = comprime(src, base + ".mp4")
        print(sid, res, br, round(os.path.getsize(base + ".mp4") / 1e6, 2), "MB")
    else:
        print(sid, "SIN VÍDEO todavía")
    subprocess.run(["cp", f"salida/reels_t3/portadas/{sid}_portada.jpg", base + "_portada.jpg"], check=True)
    open(base + ".txt", "w").write(f"""REEL {n:02d} de 10 · serie «LO QUE NO TE CONTARON» · PARTE 2
Color de portada (ciclo A→B→C): {cl} = {COLOR[cl]}   ·   orden de publicación: {n}
{'(VERSIÓN GUÍA SIN VOZ: no publicar hasta tener la voz)' if GUIA else ''}

TÍTULO
{titulo}

INSTAGRAM (texto de publicación)
{gancho}

Parte 1 en mi perfil: «{parte1}».

{preg} 👇
{tags}

COMENTARIO FIJADO
Parte 1: «{parte1}» (está en mi perfil) 👆

YOUTUBE SHORTS
Título: {titulo}
Descripción: {gancho} {preg} Parte 1: «{parte1}».
{tags}
""")
nxt = {"A": "B", "B": "C", "C": "A"}[R10[-1][1]]
open(f"{OUT}/00_LEEME.txt", "w").write(f"""Reels tanda 2 · 28-12 (Jager Stickman, 2D mejorado) · 10 reels
Publicar EN ESTE ORDEN (01 → 10): cada portada lleva el color del ciclo A→B→C para que cada columna del perfil de Instagram quede de un color.
Después del 10, el siguiente reel debe ir en color {nxt} ({COLOR[nxt]}).
Maqueta del feed: T3_feed_COLUMNAS.jpg.
""")
print("ok")
