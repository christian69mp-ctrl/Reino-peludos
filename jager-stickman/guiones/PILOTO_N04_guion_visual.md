# PILOTO N · Fase 3 · Guion visual plano a plano (v1)
«Lo vendían en la FARMACIA» · se lee con el guion v2 (PILOTO_N03_guion.md, aprobado el 28-12-2026).
Formato: unos 9:10 · 1920×1080 · 30 fps · motor 3D real (three.js, motor3d_real) · Jager ORIGINAL (camiseta negra con cuello de pico blanco, ribetes blancos, escudo pequeño y «69»; el 69 grande a la espalda; sin «NATOS Y WAOR») · −14 LUFS.
**Estado:** APROBADO por Operaciones el 28-12-2026, con el rótulo de cierre «¿CUÁL ES MÁS BESTIA?». Las gotas de cocaína van RECREADAS: no se ha podido verificar la NLM.

## Reglas del primer segundo (D-ESTUDIO-078)
1. **El primer fotograma** es el frasco de la miniatura A, con HEROÍNA y «para la tos».
2. **La voz suena desde el fotograma 1.**
3. **De 0 a 30 s** hay un cambio cada 2-3 s, cada uno con su gag o su SFX, el dato que asombra y la pregunta abierta «¿QUIÉN LA FABRICABA?».
4. **El logo va solo después del gancho**, hacia el segundo 30.
→ En la hoja de contactos de 0 a 30 s (un fotograma cada segundo) se marca la prueba de cada regla.

## Biblia cinematográfica (Operaciones, 28-12) · se aplica en TODAS las escenas
- **Animación:** anticipación antes de cada gesto grande; rebote (overshoot `backOut`/`spring`) al llegar; estirar y encoger en saltos, sustos e impactos (escala ±8-12 % que conserva el volumen).
- ***Punch-in* en cada remate:** zoom digital del 8-15 % en 3-4 fotogramas, que se mantiene hasta el siguiente corte.
- **Parallax de 3 capas** en los planos abiertos: primer término (atrezo desenfocado), personajes y fondo. La cámara hace travelling lateral.
- **Desenfoque de movimiento** en los movimientos rápidos (latigazos de cámara, brazos): mezcla de subfotogramas.
- **Pausa cómica de 0,4-0,8 s** antes de cada remate: gesto congelado o mirada a cámara, sin voz encima.

## Reglas para cada fila
- **Sin subtítulos grabados** (decisión de Christian del 28-12). La franja inferior, del 18 % de alto, queda LIMPIA. Los subtítulos van en un .srt aparte, que se genera de la voz final con tools/srt_largo_m.py.
- **Rótulos:** solo en la franja superior o en placa arriba a la izquierda. Un rótulo nunca repite la voz: añade un dato.
- **Sello «RECREACIÓN»:** cualquier etiqueta, anuncio, documento u objeto con texto hecho en el motor lo lleva. Es una placa pequeña arriba a la derecha, en blanco sobre negro al 70 %, de 26 px, y está en pantalla todo el plano. Las tres imágenes de época llevan en su lugar «ARCHIVO · LoC» y la fecha.
- **Nada fijo más de 4 s.** Deriva continua de cámara (zoom del 3-8 %) y un punch-in (PI) del 110-120 % cada 20-40 s.
- **Cortes:** alrededor del 90 % en seco. Hay tres transiciones únicas que no se repiten: el desplazamiento del archivo, el humo y el zoom a través de la etiqueta.
- **Marca** (regla de Christian del 27-12): logo animado de 1,4 s después del gancho; stinger de logo de 0,7 s antes de cada tarjeta «N.º X», con el mismo diseño y un efecto distinto cada vez; tarjeta final de 4,5 s con el logo grande; SIN marca de agua.
- **Tarjetas «N.º X»:** corte seco con 0,5 s de silencio, stinger, tarjeta y cambio de música. Es el mismo sistema que en M (tarjeta() en comun.js), con la paleta de botica: ámbar y verde frasco.
- **Prohibido:** marcas actuales o logos (ni la cruz de Bayer, ni botellas o colores de refresco reconocibles); mostrar a un bebé sufriendo (el bebé siempre fuera de plano o dormido en paz); planos de consumo «atractivos», porque la droga siempre se cuenta con consecuencia o con ironía.

## Decorados nuevos (motor)
| id | decorado | reutiliza |
|---|---|---|
| D1 | Botica de 1900: mostrador de madera, estanterías con tarros, luz de gas y boticario con bigote y manguitos | estanterías y tarros de M (n.º 1, MUMIA) |
| D2 | Feria del Oeste: carromato, farolillos y tarima | tarima de M |
| D3 | Tocador victoriano con espejo | salón victoriano de M (n.º 5) |
| D4 | Consulta de 1880 | consulta de M |
| D5 | Farmacia de 1935: mostrador cromado y carteles art déco SIN marcas | nuevo |
| D6 | Despacho de laboratorio de 1885 con estuche de terciopelo | nuevo |
| D7 | Rebotica de Atlanta en 1885 y calle con carteles de «LEY SECA» | calle de M (n.º 3) |
| D8 | Habitación infantil de 1900: cuna y bebé dormido | nuevo; el bebé es una figura de trapo estilizada y nunca se le ve llorar en primer plano |
| D9 | Juzgado o aula con pizarra para el bloque legal | pizarra de M (n.º 7) |

## Imágenes de época (las únicas reales)
| n.º | ítem | minuto | tratamiento |
|---|---|---|---|
| 1 | «The age of drugs», Dalrymple, Puck, 10-10-1900 (loc.gov/item/2010651336) | 0:35-1:10 | Ken Burns lento sobre la lámina entera y tres zooms: el letrero «Killem' Quick», el «Soothing Syrup» de la niña y el mostrador con «Opium, Cocaine» y «The Needle». Placa «ARCHIVO · LoC · PUCK, 1900». |
| 4 | Evening Star (Washington), 24-06-1898, anuncio de «Mariani Wine» | 5:40-6:00 | La página de periódico entra en la escena 3D como un papel sobre la mesa y luego hace dos zooms: «testimonials from eminent people» y la línea de los «sickly children». Placa «ARCHIVO · LoC · EVENING STAR, 1898». |
| 3 | The Tacoma Times, 30-05-1910, «The poisons we give to our babies» | 7:27-7:45 | La página del periódico, primero el titular y después la lista: zoom a «Mrs. Winslow's… (morphine sulphate)» y a «Dr. James' Soothing Sirup Cordial (heroin)». Placa «ARCHIVO · LoC · TACOMA TIMES, 1910». |
| (NLM) | Cocaine Toothache Drops, 1885 | 7:55-8:35 | DECIDIDO: RECREACIÓN, porque la ficha de la NLM no se ha podido verificar. Es una RECREACIÓN con el mismo diseño: título, «15 cts», «instantaneous cure» y dos niños jugando. |

Créditos de la descripción: los ítems 1, 3 y 4 de la LoC (más la NLM si se usa). «Recreaciones: motor 3D propio».

---

## GANCHO (0:00-0:35) · música: caja de música de botica (vals lento, celesta)
| t | voz | imagen | texto | anim. | trans. | por qué |
|---|---|---|---|---|---|---|
| 0:00 | «En 1900, si entrabas tosiendo en una farmacia…» (voz DESDE EL FOTOGRAMA 1) | **Fotograma 1 = la miniatura A:** el frasco ámbar con «HEROÍNA · para la tos» sobre el mármol, con luz dura lateral. A los 1,2 s, corte a Jager entrando por la puerta con campanilla, tosiendo | — | Fotograma 1 fijo y dolly in del 3 % | sin negro de entrada | D-ESTUDIO-078: el primer fotograma es la miniatura, y así el clic encuentra lo que se le prometió. |
| 0:03 | «…te podían dar esto.» | Primer plano: la mano del boticario deja un frasco ámbar sobre el mármol y se aparta. La etiqueta, igual que en la miniatura: «HEROÍNA · para la tos», sin fabricante | — | Frasco al centro, como en la miniatura | corte seco | Confirma enseguida lo que prometió la miniatura (Operaciones, 28-12). |
| 0:05 | ⟂ «Heroína. Para la tos.» | Jager destapa el frasco y lo huele, encantado | **HEROÍNA · PARA LA TOS** | PI 115 % a la cara | corte seco | Lo que promete la miniatura, cumplido en el segundo 5. |
| 0:07 | «Y no te la vendía un traficante…» | Gag: en un callejón oscuro, un tipo con gabardina abre el abrigo lleno de frascos; un sello rojo «NO» lo tacha | **NO** | Sello que entra con rebote | corte seco | Un gag y un SFX (sello) en 2 s. |
| 0:09 | «…la fabricaba una empresa que seguramente tienes hoy en el botiquín.» | Inserto: el botiquín de un baño de hoy se abre solo y Jager mira dentro, desconfiado | — | Puerta del botiquín que se abre de golpe | corte seco | Lo lleva a su casa: es personal. |
| 0:12 | ⟂ «Si crees que sabes cuál, escríbelo ahora en los comentarios. Al final lo comprobamos.» | Botica: el boticario gira el frasco hacia él y tapa con el pulgar la otra cara de la etiqueta; guiña un ojo a cámara | **¿QUIÉN LA FABRICABA?** + 💬 «APUESTA» | PI al pulgar y congelado de 8 fotogramas | corte seco | Bucle NUEVO, que se cierra en el n.º 1 (9:05). |
| 0:16 | «Te llevo de compras a la farmacia de tus bisabuelos: diez productos, todos reales y todos con fuente.» | Jager con una cesta de la compra recorre las estanterías; 10 frascos se encienden uno a uno, y en el cristal del fondo se refleja una foto familiar en sepia de 1905 | **10 · REALES · CON FUENTE** | Cascada de luz por los frascos | corte seco | Promesa de lista, de credibilidad y de cercanía familiar, todo en una frase (v3.1). |
| 0:28 | ⟂ «Y en el anuncio de la número dos… salen niños.» | Destello: un anuncio antiguo con dos siluetas infantiles, borroso y casi sin leer | **N.º 2 = 👀** | Zoom rápido y corte a negro | flash blanco de 3 fotogramas | Adelanto del n.º 2: un motivo para quedarse. |
| 0:33 | — | LOGO JAGER STICKMAN, 1,4 s | — | sting del logo | corte seco | Logo después del gancho. |

## LA FARMACIA MÁTALOS-RÁPIDO (0:31-0:45, recortada a ~14 s en la v3.1) · música: caja de música (sigue)
| t | voz | imagen | texto | anim. | trans. | por qué |
|---|---|---|---|---|---|---|
| 0:31 | «Una caricatura de 1900: la farmacia "Killem' Quick".» | ARCHIVO 1 (Puck), lámina entera | placa «ARCHIVO · LoC · PUCK, 1900» | Ken Burns rápido | desplazamiento del archivo | Prueba visual de la época. |
| 0:34 | «O sea, "Mátalos Rápido".» | Zoom al letrero | **MÁTALOS RÁPIDO** | Zoom al 160 % | corte por zoom | Remate. |
| 0:36 | (SIN VOZ, 3 s) | 3 zooms secos: «Soothing Syrup» (niña) → «Opium, Cocaine» → la jeringuilla | — | 3 golpes de zoom, con SFX de golpe en cada uno | cortes secos | Siembra el n.º 3, el n.º 6 y el n.º 1 sin gastar voz. |
| 0:39 | ⟂ «Era humor. Pero se quedaba corto.» | Jager (3D) recortado delante de la lámina, mirando a cámara | **SE QUEDABA CORTO** | PI 112 % | corte seco | Puente y promesa. |
| 0:42 | — | STINGER 0,7 s + TARJETA «N.º 10 · ACEITE DE SERPIENTE» | — | tarjeta() | golpe | El n.º 10 empieza antes del 0:55 (Operaciones). |

## N.º 10 · ACEITE DE SERPIENTE (0:45-1:30; a partir de aquí, todos los minutos se adelantan unos 25 s y se recalculan con la voz) · música: banjo de feria
| t | voz | imagen | texto | anim. | trans. | por qué |
|---|---|---|---|---|---|---|
| 1:10 | «Un tal Clark Stanley… “el Rey de las Serpientes de Cascabel”…» | D2. Vendedor en la tarima con sombrero vaquero y serpiente de atrezo; Jager con la cartera en la mano | placa «OESTE · h. 1900» + **RECREACIÓN** | Grúa que baja | corte seco | Personaje pintoresco y fácil de leer. |
| 1:17 | «…para el dolor, para los músculos… para todo.» | Un cartel del carromato con iconos que van apareciendo: espalda, rodilla, diente, corazón… | **PARA TODO** | Los iconos se apilan hasta caerse | corte seco | Gag visual del «cura todo». |
| 1:23 | «Hacia 1917, los químicos del Gobierno…» | Laboratorio: probeta con el líquido; 4 iconos salen al decantar | **ANÁLISIS · h. 1917** | Decantación | corte seco | Cambio de lugar = cambio de capítulo interno. |
| 1:28 | «…aceite mineral, grasa animal, guindilla y trementina.» | Los 4 iconos: gota negra, trozo de grasa, guindilla y lata | (los 4 iconos sin texto) | Pop secuencial | corte seco | La lista se ve, no se lee. |
| 1:34 | ⟂ «De serpiente, nada.» | El hueco de un 5.º icono con una serpiente tachada | **0 % SERPIENTE** | Congelado | corte seco | Remate. |
| 1:37 | «¿Su castigo? Veinte dólares…» | Un mazo de juez golpea; un billete de 20 $ cae flotando | **MULTA: 20 $** | El billete cae | corte seco | Dato absurdo, visual. |
| 1:44 | «…hoy, en inglés, “snake oil” significa “timo”.» | Diccionario: entrada «snake oil = timo» | **SNAKE OIL = TIMO** | Subrayado | corte seco | Cierre con dato de cultura general. |
| 1:50 | — | STINGER + TARJETA «N.º 9 · OBLEAS DE ARSÉNICO» | — | — | silencio y golpe | — |

## N.º 9 · OBLEAS DE ARSÉNICO (1:55-2:40) · música: vals de salón (cuerda pulsada)
| t | voz | imagen | texto | anim. | trans. | por qué |
|---|---|---|---|---|---|---|
| 1:55 | «Si querías una piel bonita… del doctor Campbell.» | D3. Tocador; cajita «SAFE ARSENIC COMPLEXION WAFERS» | **RECREACIÓN** | Dolly in | corte seco | Objeto del capítulo de entrada. |
| 2:01 | «Prometían un cutis “deliciosamente claro”.» | Destellos de anuncio alrededor de la caja | **«DELICIOSAMENTE CLARO»** | Destellos | corte seco | Cita del anuncio. |
| 2:06 | «El ingrediente estaba en el nombre: arsénico.» | Jager se come una oblea delante del espejo; su reflejo empalidece por pasos | **ARSÉNICO** (verde veneno) | Pérdida de color del reflejo | corte seco | El veneno se ve en el reflejo, no en Jager: humor, no gore. |
| 2:12 | «Sí, el veneno de las novelas de misterio.» | Inserto: libro de misterio con una calavera y un frasco | — | Se abre el libro | corte seco | Referencia popular. |
| 2:16 | «Pero tranquilo, que en la caja ponía “seguras”.» | Macro de la caja: la palabra «SAFE» brilla | **SAFE = «SEGURAS»** | PI 118 % | corte seco | La ironía está en la propia etiqueta. |
| 2:21 | «Ciento veinte obleas por un dólar.» | Cascada de 120 obleas que llenan la pantalla y una moneda de 1 $ | **120 × 1 $** | Cascada | corte seco | Cifra visual. |
| 2:26 | «…testimonios de señoras de la alta sociedad…» | Tres señoras (siluetas) con abanicos, encantadas | — | Saludan con el abanico | corte seco | Gag de los testimonios. |
| 2:31 | ⟂ «Y, si el arsénico te parece poco…» | Jager pálido mira a cámara; una pitillera entra en cuadro | **N.º 8 → RESPIRAR MEJOR** | — | corte seco | Puente al siguiente capítulo. |
| 2:35 | — | STINGER + TARJETA «N.º 8 · CIGARRILLOS PARA EL ASMA» | — | — | silencio y golpe | — |

## N.º 8 · CIGARRILLOS PARA EL ASMA (2:40-3:30) · música: armonio victoriano
| t | voz | imagen | texto | anim. | trans. | por qué |
|---|---|---|---|---|---|---|
| 2:40 | «¿Tienes asma? Fuma.» | D4. Jager se ahoga y el médico le ofrece una pitillera | placa «CONSULTA · 1880» | Corte en dos tiempos | corte seco | Gancho de 2 palabras. |
| 2:43 | «No es un chiste…» | Jager enciende; humo verde | **RECETA MÉDICA** | El humo sube | corte seco | La autoridad médica es el chiste. |
| 2:48 | «…fumar estramonio, de la familia de la belladona.» | Primer plano de la planta: flor blanca y fruto con pinchos | **ESTRAMONIO** | Rotación lenta | **humo** (única: el humo llena el cuadro y descubre la planta) | Que sepas qué planta es. |
| 2:56 | «Se vendía en cigarrillos y en polvos…» | Lata de polvos (RECREACIÓN, genérica, sin marca); Jager quema una pizca en un platito | **RECREACIÓN** | Brasa | corte seco | — |
| 3:02 | «…como quien se hace unos vahos. Unos vahos… de planta venenosa.» | Jager con una toalla sobre la cabeza, inclinado sobre el humo, como con los vahos | — | Humo bajo la toalla | corte seco | Comparación doméstica española (los vahos). |
| 3:10 | ⟂ «…en 1988.» | Calendario que corre de 1880 a 1988 | **1988** (enorme) | Hojas que vuelan | corte seco | El dato que choca. |
| 3:16 | «Ya había ordenadores en las casas.» | Ordenador beige de los 80 sobre la mesa de la consulta, junto al platito humeante | — | Parpadea el cursor | corte seco | Anacronismo = risa. |
| 3:24 | — | STINGER + TARJETA «N.º 7 · EL INHALADOR» | — | — | silencio y golpe | — |

## N.º 7 · EL INHALADOR DE ANFETAMINA (3:30-4:25) · música: swing de big band (años 30)
| t | voz | imagen | texto | anim. | trans. | por qué |
|---|---|---|---|---|---|---|
| 3:30 | «1933. Tienes la nariz tapada…» | D5. Farmacia art déco; Jager, con la nariz roja | placa «1933 · SIN RECETA» | Dolly lateral | corte seco | Época nueva, color nuevo (cromados). |
| 3:35 | «…te dan un inhalador: Benzedrine.» | Tubito inhalador genérico: «BENZEDRINE INHALER» (RECREACIÓN) | **RECREACIÓN** | El tubo gira | corte seco | Es un nombre histórico, no una marca viva activa en su forma original. |
| 3:40 | «…la nariz se te destapa. Bueno, la nariz y todo lo demás.» | Jager inhala: ojos como platos y ordena toda la farmacia a cámara rápida | **×10** | Acelerado al 400 % | corte seco | Gag físico de la anfetamina, con consecuencia cómica (no glamuroso). |
| 3:48 | «…más de 250 miligramos en cada tubo.» | Corte esquemático del tubo: la tira de papel empapada | **> 250 mg** | Rayos X del tubo | corte seco | Dato técnico visual. |
| 3:54 | «…se vendió durante unos quince años.» | Calendario de 1933 a 1948 | **~15 AÑOS** | — | corte seco | — |
| 3:58 | «…abrían el tubo… y se lo comían.» | Jager abre el tubo con una navaja y saca la tira | — | PI 115 % | corte seco | Cómo se abusaba, contado sin instrucciones de detalle (sin cantidades ni pasos). |
| 4:05 | ⟂ «…añadirle extracto de pimiento picante…» | Un gotero de líquido rojo cae sobre la tira | **+ 🌶️** | — | corte seco | Remate. |
| 4:10 | «Sigue masticando.» (acción) | A Jager le sale fuego por la boca y sigue masticando | — | Llamarada cómica | corte seco | Gag. |
| 4:14 | «Años después lo cambiaron por otro inhalador… sin anfetamina.» | Tubo nuevo, gris, «SIN ANFETAMINA»; Jager, decepcionado | — | — | corte seco | Cierre del capítulo. |
| 4:19 | — | STINGER + TARJETA «N.º 6 · EL ESTUCHE» | — | — | silencio y golpe | — |

## N.º 6 · EL ESTUCHE DE COCAÍNA (4:25-5:20) · GIRO 1 · música: cuarteto de cuerda «elegante»
| t | voz | imagen | texto | anim. | trans. | por qué |
|---|---|---|---|---|---|---|
| 4:25 | «Ahora, un regalo elegante. 1885…» | D6. Estuche cerrado de terciopelo con lazo, sobre un escritorio | placa «DETROIT · 1885» | Dolly in | corte seco | El envoltorio de lujo contrasta con el contenido. |
| 4:31 | «…Parke-Davis… uno de los grandes laboratorios…» | Fachada de fábrica victoriana con chimeneas (genérica) | **LABORATORIO, NO CALLEJÓN** | Grúa que sube | corte seco | Desmonta el tópico del «camello». |
| 4:38 | «Entre sus productos se anunciaba incluso un estuche…» | Jager abre el estuche como una caja de bombones: frasquitos y jeringuilla | **RECREACIÓN** | Se abre la tapa | corte seco | Rótulo obligatorio (dato 🟡). |
| 4:45 | «¿Y quién le había dado fama a la cocaína?» | Un señor con barba escribe a toda prisa en un cuaderno, con luz de vela | placa «VIENA · 1884» | — | corte seco | — |
| 4:52 | «…Se llamaba Sigmund Freud.» | El señor se gira: gafas redondas y puro | **SIGMUND FREUD** | PI 115 % | corte seco | Nombre famoso = sorpresa. |
| 4:57 | ⟂ «Sí, ese Freud.» | Diván de psicoanálisis; Jager tumbado mira a cámara | — | Congelado | corte seco | Remate. |
| 5:01 | REENGANCHE: «…lo que más vas a reconocer de esta lista: una bebida. Bueno, dos.» | Dos copas que se llenan: vino y refresco (genérico), a contraluz | **2 BEBIDAS** | Burbujas | corte seco | Reenganche en el 55 % del vídeo. |
| 5:14 | — | STINGER + TARJETA «N.º 5 · VINO CON COCA» | — | — | silencio y golpe | — |

> **SUSCRIPCIÓN (D-ESTUDIO-076), justo antes del stinger del n.º 5:** «Por cierto: si a estas alturas sigues aquí, suscríbete. Te prometo que lo que viene es peor.» Jager a cámara con el estuche cerrado bajo el brazo, guiña un ojo y aparece un botón de suscripción dibujado a mano (sin el logo de YouTube). SFX: ding + campanilla de la puerta de la botica.

## N.º 5 · EL VINO CON COCA (5:20-6:15) · música: valse musette (acordeón)
| t | voz | imagen | texto | anim. | trans. | por qué |
|---|---|---|---|---|---|---|
| 5:20 | «Un químico francés, Angelo Mariani…» | Cartel modernista (RECREACIÓN, sin copiar carteles reales): botella de Burdeos con hojas verdes | placa «PARÍS · h. 1863» + **RECREACIÓN** | Paralaje del cartel | corte seco | Estética modernista = época. |
| 5:28 | «…meter hojas de coca en vino de Burdeos.» | Hojas verdes que caen en una copa de vino | — | Las hojas se hunden | corte seco | La mezcla, visual. |
| 5:34 | «…y triunfa en medio mundo.» | Globo terráqueo con botellitas brotando en las capitales | **MEDIO MUNDO** | — | corte seco | — |
| 5:40 | «Esto es un anuncio de 1898, en un periódico de Washington…» | ARCHIVO 4 (Evening Star): la página aterriza sobre la mesa 3D | placa «ARCHIVO · LoC · EVENING STAR, 1898» | Cae el papel y zoom | corte seco | Prueba real en su minuto. |
| 5:48 | «…presume de testimonios de “gente eminente”…» | Zoom a «testimonials from eminent people» | **«GENTE EMINENTE»** | Zoom | corte seco | — |
| 5:54 | «…y lo recomienda para los niños enfermizos.» | Zoom a «sickly children» | **PARA NIÑOS ENFERMIZOS** | Zoom al 180 % | corte seco | El dato choca: está en el anuncio real. |
| 5:59 | (acción) | Jager adulto con babero recibe una cucharada de vino (es él, no un niño) | — | — | corte seco | Humor con el adulto, nunca con el niño. |
| 6:04 | ⟂ «Y el cartel más famoso presumía de una medalla… del Papa.» | Una medalla dorada gira y destella | **¿EN SERIO?** | Congelado | corte seco | Fórmula prudente: «presumía». |
| 6:10 | — | STINGER + TARJETA «N.º 4 · EL REFRESCO» | — | — | silencio y golpe | — |

## N.º 4 · EL REFRESCO QUE ERA VINO DE COCA (6:15-7:00) · música: ragtime de piano
| t | voz | imagen | texto | anim. | trans. | por qué |
|---|---|---|---|---|---|---|
| 6:15 | «…en Atlanta un farmacéutico, John Pemberton…» | D7. Rebotica: un farmacéutico copia de un cartel francés | placa «ATLANTA · 1885» | — | corte seco | — |
| 6:22 | «…el “vino francés de coca”… para los nervios y el dolor de cabeza.» | Botella de etiqueta manuscrita «FRENCH WINE COCA» (RECREACIÓN) | **RECREACIÓN** | — | corte seco | Es nombre histórico, no la marca actual. |
| 6:30 | «Pero en 1886 Atlanta prohíbe el alcohol.» | La calle se llena de carteles «LEY SECA» | **1886 · LEY SECA** | Los carteles caen | corte seco | — |
| 6:36 | «Así que le quita el vino, añade azúcar y agua con gas…» | La botella se transforma | — | **zoom a través de la etiqueta** (única) | — | Transformación mágica. |
| 6:42 | «…y nace un refresco de cola muy famoso…» | Vaso LISO, genérico, con líquido oscuro y burbujas; fondo neutro; sin colores corporativos, sin botella con forma y sin tipografía | — | Las burbujas suben | corte seco | Cumple la regla de no usar marca. |
| 6:48 | «Del vino para los nervios al refresco del cumpleaños.» | El vaso en una mesa de cumpleaños con globos y gorritos | — | — | corte seco | — |
| 6:52 | ⟂ «…al principio llevaba coca de verdad… a principios del siglo veinte.» | Jager mira su vaso y lo aparta despacio con un dedo | **A PRINCIPIOS DEL S. XX** | PI 112 % | corte seco | Fórmula prudente. |
| 6:57 | — | STINGER + TARJETA «N.º 3 · EL JARABE “CALMANTE”» | — | — | silencio y golpe | — |

## N.º 3 · EL JARABE «CALMANTE» (7:00-7:55) · música: nana en celesta que se desafina
| t | voz | imagen | texto | anim. | trans. | por qué |
|---|---|---|---|---|---|---|
| 7:00 | «Si tu bebé lloraba porque le salían los dientes…» | D8. Habitación infantil de noche; la cuna en sombra (el bebé no se ve). Jager, de niñero, ojeroso, con un llanto fuera de plano | placa «1900» | Dolly in | corte seco | El bebé NUNCA en primer plano. |
| 7:07 | «…el jarabe calmante de la señora Winslow.» | Frasco genérico «SOOTHING SYRUP» (RECREACIÓN) | **RECREACIÓN** | — | corte seco | Callback del Puck (0:48). |
| 7:13 | (acción) | Jager da una cucharadita fuera de plano; lee la etiqueta y pone cara de horror | — | PI 115 % | corte seco | El horror lo pone el adulto. |
| 7:16 | «Y “funcionaba”… morfina y alcohol… se quedaba drogado.» | Etiqueta del frasco: «MORPHINE · ALCOHOL» | **MORFINA + ALCOHOL** | — | corte seco | El dato, en el objeto. |
| 7:22 | (acción) | Jager prueba una cucharada «para probar» y se queda dormido de pie, roncando apoyado en la cuna (el bebé no se ve) | 💤 | Balanceo | corte seco | Humor con el adulto (condición de Operaciones). |
| 7:27 | «Y no lo decimos ahora… En 1910, este periódico…» | ARCHIVO 3 (Tacoma Times): el titular «The poisons we give to our babies» | placa «ARCHIVO · LoC · TACOMA TIMES, 1910» | Ken Burns | corte seco | Prueba real en su minuto. |
| 7:35 | «Ahí está: morfina.» | Zoom a «Mrs. Winslow's… (morphine sulphate)» | — | Círculo rojo dibujado | corte seco | — |
| 7:39 | «Y, al lado, otro jarabe para bebés… con heroína.» | Zoom a «Dr. James' Soothing Sirup Cordial (heroin)» | **CON HEROÍNA** | Círculo rojo | corte seco | Siembra el n.º 1. |
| 7:45 | ⟂ «…los médicos ya lo llamaban… “asesino de bebés”.» | Fondo negro; el frasco solo, con luz dura | **«BABY KILLER»** | Congelado | corte seco | Sin año ni AMA (condición). Tono serio: la música calla. |
| 7:50 | — | STINGER + TARJETA «N.º 2 · GOTAS PARA LAS MUELAS» | — | — | silencio y golpe | — |

## N.º 2 · GOTAS DE COCAÍNA PARA LAS MUELAS (7:55-8:35) · música: polca de feria
| t | voz | imagen | texto | anim. | trans. | por qué |
|---|---|---|---|---|---|---|
| 7:55 | «Te lo prometí. 1885, Albany, Nueva York…» | Anuncio (NLM si es de dominio público; si no, RECREACIÓN): «COCAINE TOOTHACHE DROPS» | placa «ALBANY · 1885» (+ **RECREACIÓN** si aplica) | Ken Burns | corte seco | Cierra el adelanto del gancho (0:28). |
| 8:02 | «…Cura instantánea. Quince centavos.» | Zoom a «Instantaneous cure» y «15 cts» | **15 CENTAVOS** | 2 zooms | corte seco | — |
| 8:08 | «¿Y quién sale en el anuncio?» | Zoom lento hacia las figuras | — | Suspense | corte seco | — |
| 8:11 | ⟂ «Dos niños jugando. Para anunciar cocaína.» | Los dos niños del anuncio (ilustración de época o recreada, siempre como dibujo) | **DOS NIÑOS** | Congelado | corte seco | Condición: «salen en el anuncio», sin decir que fueran para niños. |
| 8:16 | (acción) | Jager adulto, con un pañuelo atado a la cabeza por el dolor de muelas, se echa unas gotas; sonríe; no siente ni la cara | — | La cara se le queda «dormida» (se le escurre como plastilina, cómico) | corte seco | Humor con el adulto. |
| 8:24 | ⟂ «…según la etiqueta, se vendían en todas las droguerías.» | Mapa con cientos de chinchetas de droguerías | **EN TODAS LAS DROGUERÍAS** | Las chinchetas aparecen | corte seco | — |
| 8:31 | — | STINGER + rótulo «¿Y CÓMO ERA ESTO LEGAL?» (no es una tarjeta numerada) | — | — | silencio y golpe | El giro 2 se marca con su propio rótulo. |

## ¿Y CÓMO ERA ESTO LEGAL? (8:35-9:05) · GIRO 2 · música: piano solo, serio
| t | voz | imagen | texto | anim. | trans. | por qué |
|---|---|---|---|---|---|---|
| 8:35 | «Te estarás preguntando cómo era esto legal…» | D9. Jager con toga delante de una pizarra | — | — | corte seco | Responde a la pregunta del espectador. |
| 8:41 | «…1906… solo obligaba a poner en la etiqueta…» | Pizarra «1906 → ETIQUETA»; una etiqueta gigante con «contiene cocaína» | **1906: SOLO ETIQUETA** | Se escribe con tiza | corte seco | — |
| 8:50 | ⟂ «O sea, que te lo avisaban… y te lo vendían igual.» | Jager lee la etiqueta con lupa, se encoge de hombros y la deja | — | — | corte seco | Cambio respecto al guion (no se la bebe): no mostramos consumo. |
| 8:56 | «Hasta 1914 no empiezan a controlar de verdad…» | Pizarra «1914 → CONTROL»; un candado se cierra sobre los frascos | **1914: CONTROL** | El candado cae | corte seco | — |
| 9:01 | — | STINGER + TARJETA «N.º 1 · QUIÉN LA FABRICABA» | — | — | silencio y golpe | — |

## N.º 1 · QUIÉN LA FABRICABA (9:05-9:50) · música: caja de música del gancho, ahora en menor (callback)
| t | voz | imagen | texto | anim. | trans. | por qué |
|---|---|---|---|---|---|---|
| 9:05 | «¿Te acuerdas de la empresa del botiquín? Vamos a comprobar si acertaste.» | D1 otra vez: el mismo encuadre que a las 0:08, con el pulgar del boticario tapando | — | Encuadre espejo | corte seco | Cierre del bucle: el espectador lo reconoce. |
| 9:09 | ⟂ (silencio) | El pulgar se aparta despacio | — | Paneo lento | corte seco | Suspense. |
| 9:12 | ⟂ «Bayer. La de la aspirina.» | Macro de la etiqueta RECREADA: «HEROIN» y «Bayer» solo como texto en tipografía de 1900; SIN la cruz de Bayer ni ningún logotipo | **RECREACIÓN** | Congelado | corte seco | Condición: el nombre se dice, el logo no aparece. |
| 9:15 | (rótulo) | — | **1898 · PARA LA TOS** | — | — | — |
| 9:17 | «Y en 1898, la heroína.» | Dos frascos genéricos lado a lado: «ASPIRIN» y «HEROIN», sin logos | **MISMO LABORATORIO** | — | corte seco | Contraste que sorprende. |
| 9:24 | «…sustituto de la morfina que, en teoría, no enganchaba.» | Balanza: morfina contra heroína; el platillo de la heroína marca «NO ENGANCHA*» | **\*EN TEORÍA** | La balanza oscila | corte seco | Ironía visual. |
| 9:31 | «Un anuncio de 1901… el remedio más barato para la tos.» | Anuncio RECREADO en tipografía de 1901 | **RECREACIÓN** | Ken Burns | corte seco | Condición: anuncio recreado y rotulado. |
| 9:37 | ⟂ «Para la tos… de cualquiera.» | Jager, de pronto muy tranquilo, abrazado al frasco | — | PI 115 % | corte seco | — |
| 9:41 | «Spoiler: enganchaba más que la morfina. Bayer acabó retirándola… 1924.» | La balanza se vuelca; el frasco se aleja de Jager; un sello «PROHIBIDO · EE. UU. 1924» | **PROHIBIDO · 1924** | Sello | corte seco | Consecuencia al final del arco (no se glamuriza). |

## CIERRE + PREGUNTA (9:50-10:15)
| t | voz | imagen | texto | anim. | trans. | por qué |
|---|---|---|---|---|---|---|
| 9:50 | «Lo de la caricatura de 1900… era una broma. ⟂ Lo de la vida real era el catálogo.» | La botica se vacía; la lámina de Puck en un marco en la pared | — | Grúa hacia atrás | corte seco | Callback del archivo 1. |
| 9:58 | «…ninguno de estos productos lo vendía un brujo en una cueva…» | Un brujo de cueva (silueta) se cruza de brazos ofendido | — | — | corte seco | Gag de cierre. |
| 10:04 | «¿Cuál te parece más bestia…?» | Jager a cámara con un frasco en cada mano (las gotas y la «heroína» recreada), sin consumir nada | **¿CUÁL ES MÁS BESTIA?** + 💬 | — | corte seco | Pregunta de opinión, no de consumo (condición). |
| 10:10 | — | TARJETA FINAL con el logo grande, 4,5 s | — | — | — | Hueco para la pantalla final de Studio. |

## Comprobaciones antes del render
- [ ] Hoja de contactos cada 20 s con la franja inferior limpia.
- [ ] Todas las piezas recreadas con texto llevan el sello RECREACIÓN.
- [ ] 0 logos: Bayer, el refresco y los carteles art déco.
- [ ] El bebé nunca visible llorando o sufriendo.
- [ ] Ninguna escena de consumo «atractiva»: toda ingesta tiene una consecuencia cómica o informativa.
- [ ] Imágenes de época solo en sus minutos: Puck (0:35), Evening Star (5:40) y Tacoma Times (7:27).
