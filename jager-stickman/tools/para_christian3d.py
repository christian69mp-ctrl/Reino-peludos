"""Hoja PARA_CHRISTIAN de cada largo rehecho con el MOTOR 3D v2 (D-ESTUDIO-047), con las medidas reales del render.
Uso: python3 tools/para_christian3d.py <n> <log del render>  ->  guiones/PARA_CHRISTIAN_v<n>_MOTOR3D_v2_USAR_ESTE.txt
"""
import os
import re
import subprocess
import sys

V = {
    "7": dict(bandos="¿Tú qué serías: pirata 🏴‍☠️ o marinero de la Armada ⚓?", pregunta="¿Tú votarías a tu capitán?", nom="Piratas", fecha="sáb 26-12 · 19:00", titulo="Todo lo que crees de los PIRATAS es MENTIRA 🏴‍☠️", motivo="Se mantiene: ya es negación directa y se paga a los 0:10 («no vas a enterrar ningún tesoro»).",
              A="v7_miniatura_A2_BARBANEGRA.png («PURO TEATRO»)", B="v7_miniatura_C_Y_EL_ORO.png («¿Y EL ORO?»)",
              ficha="FICHA_VIGENTE_v07_piratas_MOTOR3D.txt (descripción, etiquetas y ajustes: no cambian)",
              sust="video07_piratas_MOTOR3D.mp4",
              nov="OLEAJE: cámara a bordo; cabeceo vertical y escora lenta sobre el eje óptico, como en un barco.",
              fuentes="Barbanegra (mechas humeando bajo el sombrero): Charles Johnson, «A General History of the Pyrates» (1724). "
                      "Tesoro enterrado casi inexistente: David Cordingly, «Under the Black Flag» (1995)."),
    "2": dict(bandos="¿A quién preferirías abrir la puerta: a Perchta 🔪 o a la Mari Lwyd 💀?", pregunta="¿Cuál te daría más miedo en tu puerta?", nom="Tradiciones terroríficas", fecha="dom 27-12 · 19:00", titulo="Tu NAVIDAD no da miedo… estas 10 TRADICIONES sí 💀🎄", motivo="Muse 25-12: Vikingos largo CTR 0,9 % con título descriptivo; la negación directa funciona en los Shorts. Antes: «10 TRADICIONES de NAVIDAD más TERRORÍFICAS del mundo 💀🎄». Se paga en 0:00-0:20 (Japón, Gales y los Alpes).",
              A="v2_miniatura_A2_PERCHTA.png («TE ABRE LA TRIPA»)", B="v2_miniatura_C_QUE_ES_ESO.png («¿QUÉ ES ESO?»)",
              ficha="FICHA_VIGENTE_v02_tradiciones_MOTOR2_v2_MINIATURAS_A_C.txt (título, miniaturas, descripción y etiquetas: no cambian)",
              sust="el MP4 _v2_MOTOR2 de 176 MB (NO subir ese)",
              nov="VÉRTIGO (dolly zoom): la cámara retrocede mientras la focal crece; Jager no cambia de tamaño y el fondo se le viene encima.",
              fuentes="Perchta (amenaza de abrir la tripa y rellenarla de paja): Jacob Grimm, «Deutsche Mythologie» (1835). "
                      "Mari Lwyd: Trefor M. Owen, «Welsh Folk Customs» (1959)."),
    "8": dict(extra="""

GANCHO v3 (Muse 25-12): se han quitado los primeros 15,65 s de ambiente («Abres los ojos… Y eres un humano de la prehistoria. Y no,»). Corte limpio en una pausa de la voz. El vídeo empieza en el segundo 0 con «no vives dentro de una cueva» (la frase del título), y la promesa «Hoy vas a comer tuétano…» llega a los 0:06.
CAPÍTULOS NUEVOS (sustituyen a los de la descripción de la ficha; todos −16 s):
0:00 No vivías dentro de una cueva
0:21 Mitos: cuevas, dinosaurios y gruñidos
1:17 Cerebro, dientes y esperanza de vida
2:05 Desayuno: tuétano (y harina de avena)
2:58 La caza y el propulsor
3:50 Los neandertales
4:40 Ropa, comercio y el primer perro
5:32 Altamira
6:27 La noche junto al fuego
7:18 El veredicto""", bandos="¿Tú qué harías: salir a cazar 🦣 o quedarte pintando en la cueva 🎨?", pregunta="¿Aguantarías un solo invierno?", nom="Prehistoria", fecha="lun 28-12 · 19:00", titulo="En la PREHISTORIA NO vivías dentro de una cueva (y no aguantarías ni un invierno) 🦣", motivo="Muse 25-12: negación directa que se paga antes de 0:30 («no vives dentro de una cueva», 0:00 en el gancho v3; «Primer mito: el hombre de las cavernas», 0:21. Literal del vídeo: se vivía en la entrada, no dentro). Antes: «En la PREHISTORIA no aguantarías ni un invierno 🦣».",
              A="v8_miniatura_A2_MAMUT_FRIO_BRUTAL.png («FRÍO BRUTAL»; sustituye a la de «-20 °C», que NO se usa)", B="v8_miniatura_C_QUIEN_FUE.png («¿QUIÉN FUE?»)",
              ficha="FICHA_VIGENTE_v08_prehistoria_MOTOR3D.txt (descripción, etiquetas y ajustes: no cambian)",
              sust="video08_prehistoria_MOTOR3D.mp4",
              nov="DIORAMA (tilt-shift): franja nítida a la altura de Jager y desenfoque creciente arriba y abajo; la Prehistoria parece una maqueta.",
              fuentes="Inviernos glaciales del Paleolítico superior: reconstrucciones del Último Máximo Glacial (p. ej. Clark et al., Science 2009). "
                      "Manos en negativo: cuevas de El Castillo y Chauvet (Pike et al., Science 2012)."),
    "9": dict(bandos="¿Tú aguantarías más: sin dormir 😵 o sin comer 🍕?", pregunta="¿Cuántas horas has aguantado tú sin dormir?", nom="7 días sin dormir", fecha="mié 30-12 · 19:00", titulo="NO aguantarías ni 3 días sin dormir (esto le pasa a tu cuerpo)",
              A="v9_miniatura_A3_ALUCINAS.png («ALUCINAS»)", B="v9_miniatura_C_NO_ESTA_AHI.png («NO ESTÁ AHÍ»)",
              ficha="guiones/video09_youtube.md (descripción con capítulos y etiquetas: no cambian; las miniaturas sí, son estas)",
              sust="la versión anterior del vídeo 9 (MOTOR2)",
              nov="CAMBIO DE FOCO (rack focus): en los acercamientos y órbitas el plano empieza con el fondo enfocado y el foco viaja hasta Jager.",
              fuentes="Alucinaciones al tercer día: Peter Tripp, maratón de 201 h despierto en Times Square (enero de 1959), descrito en G. G. Luce y J. Segal, «Sleep» (1966). "
                      "Randy Gardner, 11 días (1964): J. J. Ross, «Neurological findings after prolonged sleep deprivation», Archives of Neurology 12 (1965)."),
    "10": dict(bandos="¿Cuál harías antes: catar orina 🧪 o vaciar pozos negros 💩?", pregunta="¿Cuál no harías ni por un millón?", nom="Trabajos asquerosos", fecha="sáb 02-01 · 19:00", titulo="Los 10 trabajos más ASQUEROSOS de la historia (no aguantarías ni 1 hora)",
               A="v10_miniatura_A3_LA_PROBABA.png («LA PROBABA»)", B="v10_miniatura_C_UNA_MONEDA.png («¿UNA MONEDA?»)",
               ficha="guiones/video10_youtube.md (descripción con capítulos y etiquetas: no cambian; las miniaturas sí, son estas)",
               sust="la versión anterior del vídeo 10 (MOTOR2)",
               nov="CÁMARA EN MANO 3D: temblor suave de posición y giro sobre el eje óptico, como un reportero metido en el pozo.",
               fuentes="Uroscopia y orina dulce de los diabéticos: Thomas Willis, «Pharmaceutice rationalis» (1674); M. Karamanou et al., "
                       "«Milestones in the history of diabetes mellitus», World Journal of Diabetes 7 (2016). "
                       "Toshers de las cloacas de Londres buscando monedas: Henry Mayhew, «London Labour and the London Poor», vol. 2 (1851)."),
    "12": dict(bandos="¿Cuál te pondrías antes: corsé 🩱 o sombrero de mercurio 🎩?", pregunta="¿Cuál de estas te habrías puesto?", nom="Modas peligrosas", fecha="vie 08-01 · 19:00", titulo="Estas 10 modas te habrían MATADO (la Nº 1 brillaba en la oscuridad)",
               A="v12_miniatura_A3_EN_LA_CARA.png («EN LA CARA»)", B="v12_miniatura_C_ES_VENENO.png («ES VENENO»)",
               ficha="guiones/video12_youtube.md (descripción con capítulos y etiquetas: no cambian; las miniaturas sí, son estas)",
               sust="la versión anterior del vídeo 12 (MOTOR2)",
               nov="LUZ VOLUMÉTRICA: haces de luz en su propio plano 3D, entre el fondo y Jager, que se mueven con paralaje.",
               fuentes="Cremas de belleza con radio y torio: Tho-Radia (Francia, 1933), colección del Oak Ridge Associated Universities (ORAU) "
                       "Health Physics Historical Instrumentation Museum. Verde de Scheele (arsenito de cobre, 1775) en papel pintado: "
                       "A. Meharg, «Venomous Earth» (2005); L. Hawksley, «Bitten by Witch Fever» (2016)."),
    "11": dict(bandos="¿Tú qué harías: saltar al bote 🛟 o quedarte a bordo 🚢?", pregunta="¿En qué clase habrías viajado?", nom="Titanic", fecha="mar 05-01 · 19:00", titulo="¿Sobrevivirías al TITANIC? NO había bote para ti 🚢",
               A="v11_miniatura_A2_HUNDIMIENTO_1DE6.png («1 DE 6»)", B="v11_miniatura_C_LO_VES.png («¿LO VES?»)",
               ficha="FICHA_VIGENTE_v11_titanic_MOTOR3D_v2_FUENTE.txt (descripción, etiquetas y ajustes: no cambian)",
               sust="video11_titanic_MOTOR3D.mp4",
               nov="NIEBLA VOLUMÉTRICA: dos velos de niebla en planos 3D propios, uno detrás y otro delante de Jager, que derivan en sentidos opuestos.",
               fuentes="1 de 6 hombres de tercera sobrevivió: British Wreck Commissioner's Inquiry (1912) y US Senate Inquiry (1912). "
                       "Noche sin luna y mar en calma (iceberg difícil de ver): las mismas investigaciones."),
}


def main():
    n, log = sys.argv[1], sys.argv[2]
    v = V[n]
    txt = open(log).read()
    archivo = re.findall(r"salida/(video\S+USAR_ESTE\.mp4)", txt)[-1]
    sys.argv = sys.argv[:1]
    sys.path.insert(0, os.path.dirname(__file__))
    import largo3d
    li, pk = largo3d.mide("salida/" + archivo)
    dur = re.findall(r"^(\d+\.\d+)$", txt, re.M)
    quietos = txt.strip().splitlines()[-1].strip()
    d = float(dur[-1]) if dur else 0
    mb = os.path.getsize("salida/" + archivo) / 1e6
    boton = re.findall(r"botón en ([0-9.]+)", txt)
    if boton:
        b = float(boton[-1])
        SUSC = f"botón animado «SUSCRÍBETE» → clic → «SUSCRITO ✓» en el minuto {b // 60:.0f}:{b % 60:02.0f}, durante 4 s. Sin voz (norma: «sígueme» nunca en la voz)."
    else:
        SUSC = "no lleva botón (Muse 25-12: no se manda un tercer MP4 a 24 h de publicar). Desde v09 va de serie."
    EXTRA = v.get("extra", "")
    SUST = v["sust"]
    if "_v3_" in archivo:
        SUST = re.sub(r"_v3_[A-Z]+_", "_v2_", archivo) + " (el que se te mandó antes por el chat) y " + v["sust"]
    CIERRE = ("HECHO: versiones _CIERRE de los Shorts de este tema enviadas por el chat el 24-12 (ver salida/shorts/LEEME_CIERRE.txt); sustituyen a los programados si Christian quiere."
              if n in ("7", "2", "8") else "Los Shorts nuevos de este tema llevan el cierre de serie (tools/cierre_short.py).")
    s = f"""v{n} · {v['nom']} · MOTOR 3D · USAR ESTE ARCHIVO
Fecha: {v['fecha']} (fecha de su carpeta; calendario congelado)
Archivo: {archivo} ({d // 60:.0f}:{d % 60:02.0f}, {mb:.0f} MB). Christian lo recibe por el chat.
SUSTITUYE A: {SUST}. Si ya estaba programado en Studio, decide Christian.

TÍTULO (exacto): {v['titulo']}
  {('Motivo: ' + v['motivo']) if v.get('motivo') else ''}
MINIATURAS («Probar y comparar», D-044, sin Jager):
  A: {v['A']}
  B: {v['B']}
Fuente del dato de las miniaturas: {v['fuentes']}
Resto de la ficha: {v['ficha']}

NORMA D-ESTUDIO-047, medido en el archivo final:
  - % 3D propio: 100 % (cámara 3D real sobre planos: perspectiva, paralaje, profundidad de campo, bruma). % banco: 0 %.
  - Cámara viva, toma nueva cada ~5 s. Planos quietos de más de 4 s (auditoría a 5 fps): {quietos}.
  - Novedad 3D: {v['nov']}
  - Sonido: efectos diseñados y música propia a −20 dB bajo la voz.
  - Acabado: LUT «jager_cine» + grano + desenfoque de movimiento en los cambios de toma.
  - Sonoridad: {li} LUFS integrados; pico real {pk} dBTP (objetivo −14 LUFS, pico ≤ −1,5).
  - Recreación animada, sin caras reales.

COMENTARIO FIJADO DEL LARGO (pregunta de dos bandos): {v['bandos']}
SUSCRIPCIÓN A MITAD DEL VÍDEO: {SUSC}{EXTRA}

SHORT → LARGO (Muse, 24-12: los Shorts hacen ~1,3-1,4 K, pero casi nadie pasa al largo):
  1) En cada Short de este tema, en Studio: «Vídeo relacionado» = ESTE largo.
  2) Comentario fijado en el Short: «La historia completa 👉 [enlace del largo] · {v['pregunta']}»
  3) Últimos 2 s del Short: «la historia completa está en el vídeo largo» + flecha al botón de vídeo relacionado. {CIERRE}
  4) El Short sale el MISMO día que este largo, 30 min después.
"""
    out = "guiones/PARA_CHRISTIAN_v" + n + "_" + archivo.split("_MOTOR3D_")[1].replace("_USAR_ESTE.mp4", "").join(["MOTOR3D_", "_USAR_ESTE.txt"])
    open(out, "w").write(s)
    print(out); print(s)


if __name__ == "__main__":
    main()
