"""Hoja PARA_CHRISTIAN_vN_REAL_v6 a partir de la REAL_v4 (v10-v12): Jager original + logo + D-053 + Short→largo concreto.
Uso: python3 tools/ficha_v6.py N nombre_video segundos_logo
Lee LUFS/pico/duración del MP4 final.
"""
import os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from largo3d import mide  # noqa: E402

D = {
 10: dict(tit="No aguantarías ni 1 hora en estos TRABAJOS",
          A="«HASTA EL CUELLO»: Jager original (camiseta negra de fútbol, 69) metido en un pozo negro de noche, con cubo, pinza en la nariz y linterna.",
          B="«LA PROBABA»: Jager original mirando a contraluz un frasco de orina, con un médico antiguo detrás (el guion lo explica: la orina de algunos enfermos era dulce; «diabetes mellitus»).",
          promesa="El TOP 10 entero, y cuál es el nº 1, en el vídeo largo 👉"),
 11: dict(tit="¿Sobrevivirías al TITANIC? NO había bote para ti",
          A="«1 DE 6»: Jager original en la cubierta de 3ª clase, con chaleco salvavidas, viendo alejarse el último bote (investigaciones británica y estadounidense de 1912: se salvó 1 de cada 6 hombres de 3ª).",
          B="«¿LO VES?»: Jager original en la proa, de noche, señalando un iceberg casi invisible.",
          promesa="El hundimiento hora a hora, del iceberg al último bote, en el vídeo largo 👉"),
 12: dict(tit="Estas 10 modas de la historia te habrían MATADO",
          A="«EN LA CARA»: Jager original ante el espejo, poniéndose una crema verde que brilla en la oscuridad (radio).",
          B="«ES VENENO»: Jager original con levita verde esmeralda (verde de Scheele) y una calavera en el reflejo.",
          promesa="El ranking completo de las 10 modas, y la que mataba, en el vídeo largo 👉"),
}

def mmss(x):
    x = int(round(x)); return f"{x//60}:{x%60:02d}"

n, nom, tlogo = int(sys.argv[1]), sys.argv[2], float(sys.argv[3])
d = D[n]
mp4 = f"salida/{nom}_REAL_v6_USAR_ESTE.mp4"
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4]))
mb = round(os.path.getsize(mp4) / 1048576)
lufs, pico = mide(mp4)
s = open(f"guiones/PARA_CHRISTIAN_v{n}_REAL_v4_USAR_ESTE.txt").read()
s = s.replace("MOTOR 3D REAL (v4)", "MOTOR 3D REAL (v6 · JAGER ORIGINAL + LOGO)")
s = re.sub(r"Archivo: \S+_REAL_v4_USAR_ESTE\.mp4 \([^)]*\)", f"Archivo: {nom}_REAL_v6_USAR_ESTE.mp4 ({mmss(dur)}, {mb} MB)", s)
i = s.index("SUSTITUYE A:"); j = s.index("\n", i)
s = s[:i] + (f"SUSTITUYE A: {nom}_REAL_v4_USAR_ESTE.mp4 (y a la MOTOR3D_v3 y anteriores; NO subir esas: llevan la camiseta antigua «NATOS Y WAOR»). "
             "Misma voz y guion. Cambios: (1) Jager es el personaje ORIGINAL del avatar en el motor 3D (camiseta negra de fútbol con cuello de pico blanco, "
             "escudo y 69 pequeño delante, 69 grande detrás, pantalón negro con franjas blancas, medias blancas altas, zapatillas blancas y rojas, mofletes rosas). "
             "(2) LOGO animado del canal al acabar el gancho (todo lo de detrás va 1,4 s más tarde). (3) Título y miniaturas elegidos por Operaciones (D-ESTUDIO-053). "
             "Si ya estaba programado en Studio, decide Christian.") + s[j:]
# título elegido
i = s.index("TÍTULO (exacto):"); j = s.index("\n", i)
viejo = s[i:j].split(":", 1)[1].strip()
s = s[:i] + f"TÍTULO (exacto, D-ESTUDIO-053): {d['tit']}\n  Antes: «{viejo}»." + s[j:]
s = re.sub(r"(  - Sonoridad: )[^\n]*", lambda m: f"{m.group(1)}{lufs} LUFS integrados; pico real {pico} dBTP; congelados: 0 (objetivo −14 LUFS, pico ≤ −1,5).", s)
s = s.replace("Jager 3D articulado", "Jager 3D articulado (personaje original del avatar)")
def boton(m):
    a, b = m.group(1).split(":"); t = int(a) * 60 + int(b) + 1.4
    return f"en el minuto {mmss(t)} ({m.group(1)} + 1,4 s del logo)"
s = re.sub(r"en el minuto (\d:\d\d)", boton, s, count=1)
s = s.replace("«la historia completa está en el vídeo largo» + flecha",
              f"«{d['promesa']}» (promesa concreta, Muse 26-12) en pantalla, en el subtítulo y en el comentario fijado, nunca en la voz + flecha")
s = re.sub(r"MINIATURAS \(«Probar y comparar», D-044, sin Jager\):\n  A: [^\n]*\n  B: [^\n]*\n",
           "MINIATURAS: las del bloque PROPUESTA (más abajo), con el Jager original; las .png de la v4 ya NO se usan.\n", s)
s = s.replace("«La historia completa 👉 [enlace del largo]", f"«{d['promesa']} [enlace del largo]")
k = s.index("NORMA D-ESTUDIO-047")
bloque = ("PROPUESTA TÍTULO/MINIATURA (D-ESTUDIO-053: ELEGIDO por Operaciones 26-12; la imagen la hace Christian con Gemini):\n"
          f"  Título: {d['tit']} ({len(d['tit'])} car.)\n  Miniatura A: {d['A']}\n  Miniatura B: {d['B']}\n"
          "  (Las miniaturas .png de la v4 quedan sustituidas por estas.)\n\n")
s = s[:k] + bloque + s[k:]
k = s.index("SUSCRIPCIÓN A MITAD")
s = s[:k] + (f"LOGO DEL CANAL (D-ESTUDIO-049): en {mmss(tlogo)}, al terminar el gancho y sin cortarlo. 1,4 s en el motor 3D real: Jager 3D entra de un salto y saluda "
             "sobre los rayos naranjas del avatar, cae el rótulo 3D «JAGER / STICKMAN» y un destello lo barre; con sonido (whoosh + golpe + campanita). "
             f"Si la descripción lleva capítulos, súmales 1 s a los que van después de {mmss(tlogo)}.\n"
             "PUBLICACIÓN (D-ESTUDIO-051): sube y programa Christian, también el Short.\n\n") + s[k:]
out = f"guiones/PARA_CHRISTIAN_v{n}_REAL_v6_USAR_ESTE.txt"
open(out, "w").write(s); print(out, mmss(dur), mb, lufs, pico)
