"""Fichas de los verticales n11–n17 (tanda 3) para la cola de Drive de Jager Stickman."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = f"{R}/guiones/shorts_nativos"
OUT = f"{G}/fichas"
TJ = json.load(open(f"{G}/_tiempos.json"))
W = "https://en.wikipedia.org/wiki/"
PREV = ("Gato (48 h): 54,2 % se quedó a verlo, media 0:23 de 0:40, +2 suscriptores. "
        "Perchta (24 h): 62,8 % se quedó, +3 suscriptores. La amenaza personal directa en el gancho retuvo mejor.")

V = [
 dict(n=1, sid="n11_espumillon", dia="Miércoles 23-12-2026", carp="mié 23-12 13h", tema="Espumillón de plomo",
  yt="Tu árbol de Navidad te podía ENVENENAR 🎄☠️",
  desc="El espumillón no siempre fue de plástico: durante décadas se hizo con plomo. Brillaba más, colgaba perfecto… y los niños lo chupaban. El primero, en Alemania, era de plata de verdad.",
  ig="Tu árbol de Navidad te podía ENVENENAR 🎄☠️ Durante décadas el espumillón se hizo con PLOMO… y los niños lo chupaban.\n¿Tú eres de espumillón o de bolas? 👇",
  tags="#navidad #curiosidades #historia #arboldenavidad #datoscuriosos",
  fijado="Equipo ESPUMILLÓN ✨ o equipo BOLAS 🔴: elige bando 👇 (yo, bolas… y sin chupar nada 😅)",
  preg="¿Tú eres de espumillón o de bolas?", rehook="«Y el primero de todos, en Alemania, se hacía con plata de verdad» (~0:22, cambio a Alemania y sticker «PLATA DE VERDAD»)",
  loop="«Así que antes de chupar el árbol, acuérdate:» → «Tu árbol de Navidad te podía envenenar.»",
  s0="Salón con árbol cubierto de espumillón; Jager asustado; sticker rojo «TU ÁRBOL TE ENVENENABA».",
  s3="Sticker «NO ERA DE PLÁSTICO» y luego la casilla de la tabla periódica Pb (plomo).",
  smid="Niño chupando el espumillón → sticker «1972: ¡FUERA!».",
  largo=("En 1950 regalaban URANIO a los niños por Navidad (y otros 9 regalos peligrosísimos)", "18-12-2026, ya público", True),
  pill="LOS 10 REGALOS MÁS PELIGROSOS",
  fuentes=["Tinsel"]),
 dict(n=2, sid="n14_titanic", dia="Viernes 25-12-2026", carp="vie 25-12 13h", tema="Titanic · 2 bañeras",
  yt="En el Titanic, 700 personas compartían 2 BAÑERAS 🚢🛁",
  desc="En tercera clase del Titanic había dos bañeras para más de setecientos pasajeros. En primera, piscina climatizada, baños turcos y pista de squash. Y aun así, la tercera del Titanic era mejor que la de muchos barcos.",
  ig="Si viajabas en tercera en el Titanic, compartías BAÑERA con 700 personas 🛁🚢 Había dos. DOS.\n¿Tú en qué clase habrías viajado? 👇",
  tags="#titanic #historia #curiosidades #datoscuriosos #barcos",
  fijado="¿PRIMERA 🥂 o TERCERA 🛁? Sé sincero: ¿en cuál habrías viajado? 👇",
  preg="¿Tú en qué clase habrías viajado?", rehook="«El problema llegó a las doce menos veinte de la noche…» (~0:22, noche, iceberg y sticker «23:40»)",
  loop="«Y ya sabes:» → «Si viajabas en tercera en el Titanic, compartías bañera con setecientas personas.»",
  s0="Camarote de tercera con una bañera; Jager enfadado; sticker rojo «BAÑERA PARA 700».",
  s3="Sticker «BAÑERA PARA 700» y paso a la ficha gigante «2 BAÑERAS» (~0:05).",
  smid="Cubierta de primera con piscina → litera de tercera «Y ERA DE LO MEJORCITO» (~0:16).",
  largo=("Había BOTES PARA LA MITAD: ¿sobrevivirías un día en el Titanic?", "martes 05-01-2027, 19:00", False),
  pill="VÍDEO COMPLETO: 5 DE ENERO",
  relac_ahora="¿Sobrevivirías UN DÍA en la Edad Media? (mismo formato «¿Sobrevivirías…?», ya público; búscalo por tema)",
  fuentes=["RMS_Titanic", "Lifeboats_of_the_Titanic"]),
 dict(n=3, sid="n17_radio", dia="Sábado 26-12-2026", carp="sáb 26-12 13h", tema="Cremas con radio",
  yt="Hace 100 años te habrías puesto RADIO en la cara ☢️💄",
  desc="En los años 20 y 30 el radio, el elemento radiactivo, estaba de moda: cremas, polvos, pasta de dientes y hasta agua con radio. Mientras, las chicas que pintaban relojes con pintura de radio enfermaban.",
  ig="Hace 100 años te habrías untado la cara con RADIO ☢️ Sí, el elemento radiactivo. Se vendía como si fuera salud.\n¿Te habrías echado esta crema? 👇",
  tags="#historia #curiosidades #belleza #radiactivo #datoscuriosos",
  fijado="¿Te la habrías echado? SÍ ✨ (brillar es brillar) o NO ☢️ (ni loco) 👇",
  preg="¿Te habrías echado esta crema?", rehook="«Mientras, en Estados Unidos, las chicas que pintaban relojes…» (~0:20, fábrica de relojes y sticker «PINTABAN RELOJES»)",
  loop="«Así que si algo te promete brillar demasiado, piensa:» → «Hace cien años te habrías untado la cara con radio.»",
  s0="Tocador con tarro verde brillante «CREMA RADIO»; Jager asustado; sticker rojo «RADIO EN TU CARA».",
  s3="Casilla de la tabla periódica Ra y sticker «RADIACTIVO».",
  smid="Estantería de productos con radio → «¡HASTA AGUA CON RADIO!» y «COSMÉTICA CON RADIO».",
  largo=("Las 10 modas más PELIGROSAS de la historia (la Nº 1 brillaba en la oscuridad)", "viernes 08-01-2027, 19:00", False),
  pill="VÍDEO COMPLETO: 8 DE ENERO",
  relac_ahora="En 1950 regalaban URANIO a los niños por Navidad (y otros 9 regalos peligrosísimos) (ya público; también va de radiactividad)",
  fuentes=["Radium_Girls", "Tho-Radia", "Radium"]),
 dict(n=4, sid="n12_tesoro", dia="Domingo 27-12-2026", carp="dom 27-12 13h", tema="Tesoros piratas",
  yt="Si buscas el tesoro de un pirata, vas a cavar PARA NADA 🏴‍☠️",
  desc="Los piratas casi nunca enterraban tesoros: el botín se repartía y se gastaba en el siguiente puerto. El único caso famoso, el del capitán Kidd en 1699, se desenterró enseguida para usarlo como prueba en su juicio.",
  ig="Si buscas el tesoro de un pirata, vas a cavar para NADA 🏴‍☠️ Los piratas casi nunca enterraban tesoros.\n¿Tú lo habrías enterrado o te lo habrías gastado? 👇",
  tags="#piratas #historia #curiosidades #mitos #datoscuriosos",
  fijado="¿ENTERRARLO 🪙⛏️ o GASTARLO 🍻? ¿Qué harías tú con el botín? 👇",
  preg="¿Tú lo habrías enterrado o te lo habrías gastado?", rehook="«El único caso famoso es el del capitán Kidd…» (~0:17, sticker «CAPITÁN KIDD · 1699»)",
  loop="«Así que olvida el mapa con la equis, porque» → «Si buscas el tesoro de un pirata, vas a cavar para nada.»",
  s0="Playa con cofre vacío; Jager con pala, enfadado; sticker rojo «VAS A CAVAR PARA NADA».",
  s3="Sticker «NO ENTERRABAN TESOROS» → «CASI NUNCA».",
  smid="Calendario «KIDD 1699» → isla de Nueva York con el cofre.",
  largo=("Los piratas NO enterraban tesoros: ¿sobrevivirías un día como pirata?", "sábado 26-12-2026, 19:00", True),
  pill="¿SOBREVIVIRÍAS COMO PIRATA?",
  fuentes=["Buried_treasure", "William_Kidd", "Gardiners_Island"]),
 dict(n=5, sid="n13_cuevas", dia="Martes 29-12-2026", carp="mar 29-12 13h", tema="Cavernícolas sin cueva",
  yt="Si vivieras en una cueva prehistórica, te despertaría un OSO 🐻",
  desc="Los cavernícolas casi nunca vivían dentro de las cuevas: eran frías, húmedas, oscuras y muchas tenían osos. Acampaban en la entrada o en cabañas, algunas de huesos de mamut. Al fondo entraban a pintar.",
  ig="Si vivieras en una cueva prehistórica, te despertaría un OSO 🐻 Por eso los cavernícolas no vivían dentro.\n¿Vivirías en una cabaña de huesos de mamut? 👇",
  tags="#prehistoria #historia #curiosidades #cavernicolas #datoscuriosos",
  fijado="¿CABAÑA de huesos de mamut 🦣 o CUEVA con oso 🐻? Elige dónde duermes esta noche 👇",
  preg="¿Tú vivirías en una cabaña de huesos de mamut?", rehook="«Y al fondo de la cueva, donde no llegaba la luz…» (~0:20, lámpara de grasa y pintura de bisonte)",
  loop="«Y aunque te lo contaran en el cole:» → «Si vivieras en una cueva prehistórica, te despertaría un oso.»",
  s0="Interior de cueva oscura con un oso detrás; Jager asustado; sticker rojo «TE DESPERTARÍA UN OSO».",
  s3="Sticker «NO VIVÍAN EN CUEVAS».",
  smid="Cabaña de huesos de mamut → «AL FONDO, A PINTAR» con lámpara de grasa.",
  largo=("Los cavernícolas NO vivían en cuevas: ¿sobrevivirías un día en la Prehistoria?", "lunes 28-12-2026, 19:00", True),
  pill="¿SOBREVIVIRÍAS EN LA PREHISTORIA?",
  fuentes=["Cave_of_Altamira", "Mezhyrich_settlement", "Caveman"]),
 dict(n=6, sid="n16_pis", dia="Miércoles 30-12-2026", carp="mié 30-12 13h", tema="Roma lavaba con pis",
  yt="Si vivieras en la antigua Roma, tu ropa olería a PIS 🏛️",
  desc="En Roma no lavaban con jabón: lavaban con orina. El amoniaco quitaba la grasa y blanqueaba las togas, y la ropa se pisaba durante horas. El emperador Vespasiano le puso un impuesto al pis: «el dinero no huele».",
  ig="Si vivieras en la antigua Roma, tu ropa olería a PIS 🏛️ Lavaban con orina… y la pisaban con los pies.\n¿Te pondrías una toga lavada así? 👇",
  tags="#roma #historia #curiosidades #antiguaroma #datoscuriosos",
  fijado="¿Te pondrías la toga? SÍ 🏛️ (queda blanquísima) o NO 🤢 (ni muerto) 👇",
  preg="¿Te pondrías una toga lavada así?", rehook="«El negocio era tan bueno que el emperador Vespasiano le puso un impuesto al pis» (~0:20, sticker «IMPUESTO AL PIS»)",
  loop="«Así que la próxima vez que pongas la lavadora, recuerda:» → «Si vivieras en la antigua Roma, tu ropa olería a pis.»",
  s0="Lavandería romana con togas colgadas y olor; Jager asqueado; sticker rojo «TU ROPA OLERÍA A PIS».",
  s3="Sticker «NO USABAN JABÓN».",
  smid="Tinas con gente pisando ropa «¡Y LO PISABAN!» → moneda «IMPUESTO AL PIS».",
  largo=("Los 10 trabajos más ASQUEROSOS de la historia (el Nº 1 te quitará las ganas de comer)", "sábado 02-01-2027, 19:00", False),
  pill="VÍDEO COMPLETO: 2 DE ENERO",
  relac_ahora="¿Sobrevivirías UN DÍA en la Antigua Roma? (ya público; búscalo por tema)",
  fuentes=["Fullonica", "Pecunia_non_olet", "Vespasian"]),
 dict(n=7, sid="n15_tripp", dia="Jueves 31-12-2026", carp="jue 31-12 13h", tema="Peter Tripp sin dormir",
  yt="Si no duermes en 3 días, vas a ver GATITOS que no existen 🐱",
  desc="En 1959 el locutor de radio Peter Tripp estuvo 201 horas sin dormir por caridad, en una cabina de cristal en Times Square. Al tercer día veía gatitos y telarañas en sus zapatos. Al final creyó que su médico era un enterrador.",
  ig="Si no duermes en 3 días, vas a ver GATITOS que no existen 🐱 Le pasó a un locutor de radio en 1959.\n¿Cuántas horas has aguantado tú sin dormir? 👇",
  tags="#sueño #curiosidades #historia #insomnio #datoscuriosos",
  fijado="¿Cuántas horas has aguantado sin dormir? MENOS de 24 😴 o MÁS de 24 🧟 👇",
  preg="¿Cuántas horas has aguantado tú sin dormir?", rehook="«Al final llegó a creer que el médico… era un enterrador» (~0:20, sticker «¿EL MÉDICO? UN ENTERRADOR»)",
  loop="«Y no lo intentes en casa, porque» → «Si no duermes en tres días, vas a ver gatitos que no existen.»",
  s0="Dormitorio de noche, Jager con ojeras y ojos en espiral, gatitos flotando; sticker rojo «VAS A VER GATITOS».",
  s3="Estudio de radio, sticker «PETER TRIPP».",
  smid="Cabina en Times Square «TIMES SQUARE · 1959» → «VEÍA GATITOS».",
  largo=("Estuve 7 DÍAS SIN DORMIR (y esto le pasó a mi cuerpo)", "miércoles 30-12-2026, 19:00", True),
  pill="7 DÍAS SIN DORMIR",
  fuentes=["Peter_Tripp", "Sleep_deprivation"]),
]

def dur(sid): return TJ[sid]["end"]
def first_sentence(sid):
    t = open(f"{G}/{sid}.txt").read().strip()
    return t.split(". ")[0] + "."

NEXT = {"n11_espumillon": "el Titanic, donde 700 personas compartían bañera", "n14_titanic": "la crema con RADIO que se ponían en la cara",
        "n17_radio": "los piratas que NO enterraban tesoros", "n12_tesoro": "los cavernícolas que NO vivían en cuevas",
        "n13_cuevas": "la Roma que lavaba la ropa con pis", "n16_pis": "el hombre que estuvo 8 días sin dormir",
        "n15_tripp": "más secretos de la historia en 2027"}

def ficha(v):
    d = dur(v["sid"]); mm = f"0:{int(d):02d}"
    titulo, cuando, publicado = v["largo"]
    if publicado:
        relac = f"«{titulo}» (largo del {cuando}; el Short sale después)."
        aviso = (f"OJO: este Short anuncia un largo que se publica el {cuando}. Si ese largo NO está publicado antes de las 13:00 "
                 "de este día, NO publiques el Short: avísame y se mueve al día siguiente al estreno del largo.") if "ya público" not in cuando else ""
        texto_largo = "Vídeo completo en el canal 👉"
    else:
        relac = (f"Hasta el estreno: {v['relac_ahora']}. "
                 f"El {cuando.split(',')[0]}, en cuanto el largo esté público, edita el Short y cambia «Vídeo relacionado» a «{titulo}».")
        aviso = (f"Este Short sale ANTES que su largo ({cuando}). Por eso NO dice «está en el canal»: lleva la píldora «{v['pill']}». "
                 "Nada que hacer salvo cambiar el vídeo relacionado el día del estreno.")
        texto_largo = f"Vídeo completo el {cuando.split(',')[0]} a las 19:00 en el canal 🔔"
    L = []
    a = L.append
    a(f"FICHA · VERTICAL {v['n']} · {v['tema']} · Jager Stickman")
    a(f"Archivo: {v['sid']}.mp4 · 1080x1920 · {mm} · subtítulos y música ya incluidos · final en bucle (no recortar)")
    a(f"Portada: {v['sid']}_portada.jpg (= primer fotograma)")
    a("")
    a("DESTINO Y HORA (Europe/Madrid) · SIN TikTok")
    a(f"- YouTube Shorts @JagerStickman: {v['dia']}, 13:00")
    a(f"- Instagram Reels @jagerstickman: {v['dia']}, 20:00")
    if aviso: a(f"- {aviso}")
    a("")
    a("YOUTUBE")
    a(f"Título: {v['yt']}")
    a("Descripción:")
    a(v["desc"])
    a(texto_largo)
    a(f"#shorts {v['tags']} #jagerstickman")
    a("Fuentes: " + " · ".join(W + f for f in v["fuentes"]))
    a(f"Vídeo relacionado: {relac}")
    a("Ajustes: No es contenido para niños · Categoría: Educación · Contenido alterado o sintético: Sí (voz con IA, animación por ordenador) · Sin música ni subtítulos de la app.")
    a("")
    a("INSTAGRAM (Reel)")
    a(v["ig"])
    a(("Vídeo completo en YouTube: Jager stickman (enlace en la bio)" if publicado else
       f"Vídeo completo el {cuando.split(',')[0]} en YouTube: Jager stickman (enlace en la bio) 🔔"))
    a(f"👉 Sígueme, que en el próximo: {NEXT[v['sid']]}.")
    a(f"{v['tags']} #jagerstickman")
    a("Ajustes: «Compartir también en el feed» activado · Portada: el primer fotograma (o subir el JPG de portada) · Etiqueta IA si la app la pide · Sin música de la app.")
    a("")
    a("COMENTARIO FIJADO (YouTube e Instagram, publicar y fijar nada más salir):")
    a(v["fijado"])
    a("Durante la primera hora, responder a los comentarios eligiendo bando con humor.")
    a(f"Solo en Instagram, tras el fijado, un 2.º comentario de la cuenta: «Parte siguiente: {NEXT[v['sid']]} 👀 Sígueme para no perdértela».")
    a("")
    a("PUERTA ANTI-SCROLL (PROTOCOLO_ENGANCHE)")
    a(f"- Texto del primer fotograma: {v['s0'].split('sticker rojo ')[-1].rstrip('.')}")
    a(f"- Primera frase exacta: «{first_sentence(v['sid'])}»")
    a(f"- Pregunta abierta: «{v['preg']}» (tarjeta COMENTA en pantalla)")
    a(f"- Rehook a mitad: {v['rehook']}")
    a(f"- Frase de bucle: {v['loop']}")
    a(f"- En pantalla en 0 s: {v['s0']}")
    a(f"- En pantalla en 3 s: {v['s3']}")
    a(f"- En pantalla a mitad: {v['smid']}")
    a(f"- Píldora final: «{v['pill']}»")
    a(f"- Referencia anterior: {PREV}")
    a(f"- Hipótesis medible (24 h): «Se quedó a verlo» ≥ 65 % (Perchta 62,8 %, Gato 54,2 %) y duración media ≥ 60 % de {mm}; "
      f"≥ 3 comentarios gracias a la pregunta de dos bandos (Gato: 1).")
    a("- Mejora aplicada: gancho de amenaza personal en 2.ª persona (lo que mejor retuvo en Perchta), texto grande de 2–5 palabras desde el fotograma 0, "
      f"un cambio visual cada 2–3 s, pregunta fácil de dos opciones dentro del vídeo (tarjeta COMENTA en pantalla) y en el comentario fijado, llamada a seguir la serie en Instagram (Perchta 48 h: 1.249 vistas IG y 0 seguidores), mención al largo al final y vídeo más corto ({mm} frente a 0:40 de Gato).")
    a("")
    a("Hecho por el chat de Claude de Jager Stickman. Jager solo programa lo que está aquí, con el APROBADO de Christian.")
    return "\n".join(L) + "\n"

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for v in V:
        open(f"{OUT}/{v['n']}_{v['sid']}_ficha.txt", "w").write(ficha(v))
        print(v["n"], v["carp"], v["sid"])
