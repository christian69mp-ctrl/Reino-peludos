# PILOTO N · Fase 4 · Guion sonoro plano a plano (v1)
«Lo vendían en la FARMACIA» · se lee junto al guion visual (PILOTO_N04_guion_visual.md), con los mismos tiempos.
**Estado:** APROBADO por Operaciones el 28-12-2026. **Coste: 0 créditos.** Todo sale de Kenney (CC0, ya descargado en motor3d_real/assets/kenney) o de la síntesis propia de tools/mezcla_largo_m.py. No hay que generar nada de pago.

## Reglas (las mismas que en M, auditadas por la herramienta)
- **Variedad:** mínimo 40 sonidos distintos en 6 familias (aire, agua, objetos/foley, impactos, interfaz, cómicos). Cada archivo de Kenney se usa como mucho 3 veces y nunca dos veces en menos de 90 s. Las variantes sintetizadas cambian de semilla en cada uso, así que nunca suenan igual.
- **Callbacks intencionados**, las dos únicas repeticiones buscadas: la campanilla de la puerta de la botica (0:00 = 9:05) y la caja de música (gancho = n.º 1 en menor).
- **Cortes:** al menos el 50 % en seco. Las transiciones con efecto se reservan a las tarjetas y a las tres transiciones únicas (desplazamiento del archivo, humo y zoom a través de la etiqueta).
- **Foley ligado a la acción:** cada efecto corresponde a un gesto o a un objeto en pantalla.
- **Música:** un tema por capítulo; calla 0,4 s antes de cada remate ⟂ y durante cada tarjeta; ducking bajo la voz.
- **Antirruido:** si la planitud de un efecto es mayor de 0,3, se recorta a 0,8 s, pasa por un paso bajo y baja 8 dB. Objetivo de la cama (música más efectos): planitud mediana menor de 0,05.
- **Marca:** el sting del logo (salida/r3d/logo_sting.wav) después del gancho. El stinger de 0,7 s antes de cada tarjeta lleva whoosh_v y pop_v con semilla distinta cada vez, así que el efecto nunca se repite. Tarjeta final con el logo.
- **Tono:**
  - En el n.º 3 (bebés), ningún efecto cómico sobre el bebé: no hay llanto en primer plano, solo un llanto lejano y filtrado que se corta. Los efectos cómicos van solo con Jager adulto.
  - En el giro legal, piano solo, sin efectos cómicos.
  - Nada de efectos «de colocón» que glamuricen: el gag del n.º 7 es acelerado y cómico, con consecuencia.

## Música por capítulo (síntesis propia; «nuevo» = tema nuevo, sintetizado localmente con 0 créditos)
| Capítulo | Tema | Estado |
|---|---|---|
| Gancho y Puck | `caja_musica` (vals lento, celesta) | existente |
| N.º 10 | `feria_pifano` (feria) | existente |
| N.º 9 | `minueto_moda` (salón) | existente |
| N.º 8 | `vals_oscuro` (armonio) | existente |
| N.º 7 | `ragtime_inventos` → big band de los años 30 | existente (ajuste de tempo) |
| N.º 6 | `cuarteto_elegante` (cuerda pizzicato solemne) | nuevo |
| N.º 5 | `musette` (acordeón de valse musette) | nuevo |
| N.º 4 | `ragtime_piano` (variante sin metales de ragtime_inventos) | nuevo (derivado) |
| N.º 3 | `nana_celesta` (nana que se desafina poco a poco) | nuevo |
| N.º 2 | `polka_limpia` | existente |
| Giro legal | `piano_serio` (piano solo, menor) | nuevo |
| N.º 1 | `caja_musica` en menor (callback) | existente (transpuesto) |
| Cierre | `polka_limpia` → tarjeta final | existente |

## Plano a plano
| t | plano | corte | efectos (familia · id · qué es) | música | por qué |
|---|---|---|---|---|---|
| 0:00 | Jager entra en la botica tosiendo | seco | **objetos** · `campanilla_puerta` (síntesis: campanilla de tienda, 2 golpes)<br>**objetos** · `doorOpen_1` (la puerta)<br>**cómicos** · `tos_jager` (tos seca, síntesis de ruido filtrado y corto) | caja_musica entra a los 0,4 s | La campanilla sitúa la tienda antes que la imagen. Es el callback de 9:05. |
| 0:03 | La mano deja el frasco ámbar | seco | **impactos** · `impactGlass_light_000` (el frasco sobre el mármol) | caja | Un vidrio pequeño y nítido: atención al objeto. |
| 0:06 | Jager destapa y huele | seco | **objetos** · `pop_v` (corcho)<br>**aire** · `sorbo_v` (inhalación al oler) | caja | — |
| 0:10 | Congelado; el boticario mira a cámara | seco | — (silencio 0,4 s) | CALLA | Hueco para el remate. |
| 0:12 | Caen las esposas | seco | **impactos** · `impactMetal_light_001` (esposas)<br>**impactos** · `impactMetal_light_003` (rebote) | caja vuelve | — |
| 0:16 | 10 frascos se iluminan | seco | **impactos** · `impactGlass_light_001..004` (4 tintineos de vidrio afinados) + `glass_001..006` (6) = 10 sonidos distintos | caja | Cada frasco suena distinto: la lista se oye. |
| 0:22 | Foto escolar de 1905 | seco | **objetos** · `card-place-1` (la foto que gira y cae) | caja | — |
| 0:28 | Destello del anuncio con niños | flash | **interfaz** · `glitch_001` (destello)<br>**impactos** · `impactBell_heavy_000` (campana grave) | CALLA | Adelanto solemne del n.º 2. |
| 0:33 | LOGO | seco | **interfaz** · `logo_sting` (sting del canal) | — | Marca. |
| 0:35 | ARCHIVO 1 (Puck) | desplazamiento del archivo | **aire** · `whoosh_v` (paso de papel)<br>**objetos** · `bookFlip1` (lámina de papel) | caja (baja −3 dB) | El archivo suena a papel. |
| 0:42 | Zoom «Killem' Quick» | seco | **interfaz** · `click_001` (enfoque de lupa) | caja | — |
| 0:48 | Zoom «Soothing Syrup» | seco | **interfaz** · `click_003` | caja | — |
| 0:52 | 3 golpes de zoom al mostrador | seco | **impactos** · `impactWood_light_000`, `impactWood_light_002`, `impactWood_light_004` (tres golpes de madera distintos) | caja | Ritmo de enumeración. |
| 0:58 | Jager de recorte delante de la lámina | seco | **cómicos** · `boing_v` (aparece) | caja CALLA antes de «se quedaba corto» | — |
| 1:04 | STINGER + tarjeta N.º 10 | silencio y golpe | **aire** · `whoosh_v` (s1) + **cómicos** · `pop_v` (s1)<br>**impactos** · `boom_v` (tarjeta 10) | → feria_pifano | Stinger con semilla 1. |
| 1:10 | Vendedor en la tarima | seco | **objetos** · `footstep_wood_000..002` (pasos en la tarima)<br>**cómicos** · `cascabel_v` (la serpiente de atrezo) | feria | Cascabel = serpiente de cascabel (juego de palabras sonoro). |
| 1:17 | Se apilan los iconos y se caen | seco | **cómicos** · `pop_v` ×4 (semillas distintas)<br>**impactos** · `impactPlank_medium_000` (caída) | feria | — |
| 1:23 | Probeta del laboratorio | seco | **agua** · `gota_v` ×3 (decantación)<br>**impactos** · `impactGlass_medium_000` (probeta) | feria −3 dB | — |
| 1:28 | 4 iconos (aceite, grasa, guindilla, lata) | seco | **agua** · `burbuja_aceite` (síntesis: gloop grave)<br>**objetos** · `impactSoft_medium_000` (grasa)<br>**cómicos** · `fuego_chispa` (síntesis: chispa de la guindilla)<br>**impactos** · `impactTin_medium_000` (lata de trementina) | feria | Un sonido por ingrediente. |
| 1:34 | 0 % serpiente | seco | **cómicos** · `grillo_v` (silencio cómico) | CALLA | — |
| 1:37 | Mazo; billete de 20 $ | seco | **impactos** · `impactWood_heavy_000` (mazo)<br>**aire** · `papel_flota` (síntesis: aleteo de papel) | feria | — |
| 1:44 | Diccionario «snake oil = timo» | seco | **objetos** · `bookOpen` | feria | — |
| 1:50 | STINGER + tarjeta N.º 9 | silencio y golpe | `whoosh_v` (s2) + `pop_v` (s2) + `boom_v` (9) | → minueto_moda | — |
| 1:55 | Tocador y cajita | seco | **interfaz** · `open_001` (la cajita) | minueto | — |
| 2:01 | Destellos del anuncio | seco | **interfaz** · `maximize_001` (destello brillante) | minueto | — |
| 2:06 | El reflejo empalidece | seco | **aire** · `riser_v` (subida tensa, 1 s)<br>**cómicos** · `gulp_jager` (trago) | minueto −6 dB | El veneno se oye como tensión, no como dolor. |
| 2:12 | Libro de misterio | seco | **objetos** · `bookFlip2` | minueto | — |
| 2:16 | «SAFE» brilla | seco | **interfaz** · `confirmation_001` (el «visto bueno» irónico) | minueto | Ironía: el sonido de «correcto» sobre el veneno. |
| 2:21 | Cascada de 120 obleas y moneda | seco | **objetos** · `chips-stack-1..6` (6 archivos, obleas que se apilan)<br>**objetos** · `handleCoins` (la moneda) | minueto | — |
| 2:26 | Señoras con abanico | seco | **aire** · `abanico` (síntesis: aleteo de tela)<br>**cómicos** · `risita_v` (síntesis: «ohoho» con tono) | minueto | — |
| 2:31 | Entra la pitillera | seco | **objetos** · `metalLatch` (pitillera) | CALLA | — |
| 2:35 | STINGER + tarjeta N.º 8 | silencio y golpe | `whoosh_v` (s3) + `pop_v` (s3) + `boom_v` (8) | → vals_oscuro | — |
| 2:40 | Jager se ahoga | seco | **cómicos** · `silbido_asma` (síntesis: pitido respiratorio cómico, corto)<br>**objetos** · `metalClick` (abre la pitillera) | vals | — |
| 2:43 | Enciende; humo verde | seco | **objetos** · `cerilla` (síntesis: raspado de cerilla)<br>**objetos** · `crepita_v` (brasa) | vals | — |
| 2:48 | La planta (transición de humo) | humo | **aire** · `humo_barrido` (síntesis: soplo largo y suave) | vals | Transición única: suena una sola vez en el vídeo. |
| 2:56 | Lata de polvos; pizca en el platito | seco | **objetos** · `metalPot1` (la lata)<br>**objetos** · `crepita_v` (otra semilla) | vals | — |
| 3:02 | Jager con la toalla haciendo vahos | seco | **objetos** · `cloth1` (la toalla)<br>**agua** · `vapor_v` (síntesis: siseo de vapor suave) | vals | Los vahos se oyen domésticos. |
| 3:10 | El calendario corre hasta 1988 | seco | **objetos** · `hoja_calendario_1..6` (síntesis, todas distintas)<br>**impactos** · `impactBell_heavy_002` (llega al 1988) | vals CALLA en «1988» | — |
| 3:16 | Ordenador de los 80 | seco | **interfaz** · `pitido_ordenador` (síntesis: «bip» de arranque de 8 bits)<br>**interfaz** · `click_004` (tecla) | vals | Anacronismo sonoro = risa. |
| 3:24 | STINGER + tarjeta N.º 7 | silencio y golpe | `whoosh_v` (s4) + `pop_v` (s4) + `boom_v` (7) | → ragtime (big band) | — |
| 3:30 | Farmacia art déco | seco | **objetos** · `footstep_concrete_000..002` (pasos sobre el terrazo)<br>**cómicos** · `sorbo_v` (sorbido de nariz tapada) | big band | — |
| 3:35 | El tubito gira | seco | **interfaz** · `maximize_004` | big band | — |
| 3:40 | Jager ordena la farmacia a cámara rápida | seco | **aire** · `whoosh_v` ×5 (semillas distintas)<br>**objetos** · `impactPlate_light_000..004` (cosas que coloca) | big band acelerada al 150 % | Gag cómico: la música también se acelera. |
| 3:48 | Rayos X del tubo | seco | **interfaz** · `glitch_002` (rayos X) | big band −6 dB | — |
| 3:54 | Calendario de 1933 a 1948 | seco | **objetos** · `hoja_calendario_7..9` | big band | — |
| 3:58 | Navaja y tubo | seco | **objetos** · `drawKnife1` (navaja)<br>**objetos** · `knifeSlice` (corta el tubo) | big band | — |
| 4:05 | Gotero picante | seco | **agua** · `gota_v` (gota roja, grave) | CALLA | — |
| 4:10 | Fuego por la boca | seco | **cómicos** · `llamarada` (síntesis: ¡fuuush! cómico)<br>**cómicos** · `masticar_v` (síntesis: mastica que te mastica) | big band | — |
| 4:14 | Inhalador nuevo «sin anfetamina» | seco | **interfaz** · `error_001` (el «no» de la decepción) | big band | — |
| 4:19 | STINGER + tarjeta N.º 6 | silencio y golpe | `whoosh_v` (s5) + `pop_v` (s5) + `boom_v` (6) | → cuarteto_elegante | — |
| 4:25 | Estuche con lazo | seco | **objetos** · `cloth3` (el lazo)<br>**objetos** · `handleSmallLeather` (el estuche) | cuarteto | — |
| 4:31 | Fábrica victoriana | seco | **aire** · `vapor_fabrica` (síntesis: silbato de vapor lejano) | cuarteto | — |
| 4:38 | Se abre el estuche (RECREACIÓN) | seco | **objetos** · `creak1` (bisagra)<br>**impactos** · `impactGlass_light_002` (frasquitos; 2.º uso, más de 4 min después del 0:16) | cuarteto −3 dB | Reutilización permitida: más de 90 s y 2.º uso. |
| 4:45 | Freud escribe | seco | **objetos** · `pluma_v` (síntesis: rasgueo de pluma)<br>**objetos** · `vela` (síntesis: chisporroteo de vela muy bajo) | cuarteto | — |
| 4:52 | Freud se gira | seco | **cómicos** · `fanfarria_v` (minifanfarria de revelación) | cuarteto | — |
| 4:57 | Diván | seco | **objetos** · `impactSoft_heavy_000` (Jager cae en el diván) | CALLA | — |
| 5:01 | Dos copas que se llenan | seco | **agua** · `vino_servir` (síntesis: glu-glu de botella)<br>**agua** · `burbujas_v` (síntesis: efervescencia) | cuarteto → riser | Reenganche: el sonido promete «bebida». |
| 5:14 | STINGER + tarjeta N.º 5 | silencio y golpe | `whoosh_v` (s6) + `pop_v` (s6) + `boom_v` (5) | → musette | — |
| 5:20 | Cartel modernista (paralaje) | seco | **objetos** · `bookFlip3` (cartel de papel) | musette | — |
| 5:28 | Hojas en la copa | seco | **agua** · `gota_v` ×2 + `hojas_caen` (síntesis: susurro de hojas) | musette | — |
| 5:34 | Globo con botellitas | seco | **cómicos** · `pop_v` ×5 (botellitas que brotan, todas distintas) | musette | — |
| 5:40 | ARCHIVO 4 (Evening Star) cae sobre la mesa | seco | **objetos** · `periodico_cae` (síntesis: papel de periódico)<br>**impactos** · `impactSoft_medium_002` | musette −6 dB | — |
| 5:48 | Zoom «eminent people» | seco | **interfaz** · `click_005` | musette | — |
| 5:54 | Zoom «sickly children» | seco | **impactos** · `impactBell_heavy_004` (campana grave: el dato serio) | CALLA | — |
| 5:59 | Jager con babero recibe la cucharada | seco | **objetos** · `metalClick` (cuchara; 2.º uso, más de 3 min después del 2:40)<br>**cómicos** · `gulp_jager` (2.º uso, más de 3 min) | musette | — |
| 6:04 | Medalla que gira | seco | **impactos** · `impactMetal_medium_000` (medalla)<br>**interfaz** · `maximize_007` (destello) | CALLA | — |
| 6:10 | STINGER + tarjeta N.º 4 | silencio y golpe | `whoosh_v` (s7) + `pop_v` (s7) + `boom_v` (4) | → ragtime_piano | — |
| 6:15 | Rebotica de Atlanta | seco | **objetos** · `bookPlace1` (el farmacéutico apoya el cartel) | ragtime | — |
| 6:22 | Botella de «FRENCH WINE COCA» | seco | **impactos** · `impactGlass_medium_002` | ragtime | — |
| 6:30 | Caen los carteles de «LEY SECA» | seco | **impactos** · `impactPlank_medium_002`, `impactPlank_medium_004` (2 carteles) | ragtime | — |
| 6:36 | Zoom a través de la etiqueta | zoom de etiqueta | **aire** · `whoosh_etiqueta` (síntesis: barrido con resonancia, una sola vez) | ragtime | Transición única. |
| 6:42 | Vaso liso con burbujas | seco | **agua** · `burbujas_v` (otra semilla)<br>**agua** · `hielo_vaso` (síntesis: cubitos) | ragtime | — |
| 6:48 | Mesa de cumpleaños | seco | **cómicos** · `matasuegras` (síntesis: matasuegras de fiesta) | ragtime | — |
| 6:52 | Jager aparta el vaso | seco | **objetos** · `impactGlass_light_003` (arrastre corto) | CALLA | — |
| 6:57 | STINGER + tarjeta N.º 3 | silencio y golpe | `whoosh_v` (s8) + `pop_v` (s8) + `boom_v` (3) | → nana_celesta | — |
| 7:00 | Habitación infantil de noche | seco | **cómicos** · NINGUNO. **agua** · `llanto_lejano` (síntesis: gemido muy filtrado y lejano, se corta a los 2 s)<br>**objetos** · `reloj_pared` (síntesis: tic-tac lento) | nana | Tono: el llanto se sugiere, no se muestra. |
| 7:07 | Frasco «SOOTHING SYRUP» | seco | **impactos** · `impactGlass_light_004` | nana | — |
| 7:13 | Jager lee la etiqueta y pone cara de horror | seco | **aire** · `riser_v` (tensión) | nana −6 dB | — |
| 7:16 | Etiqueta «MORPHINE · ALCOHOL» | seco | **impactos** · `impactBell_heavy_001` | nana desafina | La nana se desafina aquí. |
| 7:22 | Jager se duerme de pie | seco | **cómicos** · `ronquido_v` (síntesis: ronquido de Jager adulto)<br>**objetos** · `creak2` (se apoya en la cuna) | nana | Humor solo con el adulto (condición). |
| 7:27 | ARCHIVO 3 (Tacoma Times) | seco | **objetos** · `periodico_cae` (2.º uso, más de 90 s) | nana −6 dB | — |
| 7:35 | Círculo rojo «morphine» | seco | **objetos** · `rotulador_v` (síntesis: trazo de rotulador) | nana | — |
| 7:39 | Círculo rojo «heroin» | seco | **objetos** · `rotulador_v` (otra semilla) | nana | — |
| 7:45 | «BABY KILLER» en negro | seco | — (silencio total 1,2 s) | CALLA | El dato más duro va sin ningún efecto. |
| 7:50 | STINGER + tarjeta N.º 2 | silencio y golpe | `whoosh_v` (s9) + `pop_v` (s9) + `boom_v` (2) | → polka_limpia | — |
| 7:55 | Anuncio de las Toothache Drops | seco | **objetos** · `bookPlace2` (el anuncio entra) | polka | — |
| 8:02 | 2 zooms: «Instantaneous cure» y «15 cts» | seco | **objetos** · `handleCoins2` (las monedas de 15 centavos)<br>**interfaz** · `confirmation_003` («cura instantánea» irónica) | polka | — |
| 8:08 | Zoom hacia los niños | seco | **aire** · `riser_v` (otra semilla) | polka −6 dB | — |
| 8:11 | «DOS NIÑOS» congelado | seco | **impactos** · `impactBell_heavy_003` | CALLA | Remate serio. |
| 8:16 | Jager con el pañuelo; la cara se le escurre | seco | **objetos** · `cloth4` (pañuelo)<br>**agua** · `gota_v` ×2 (gotas)<br>**cómicos** · `plastilina_v` (síntesis: «flop» blando de la cara) | polka | — |
| 8:24 | Mapa con chinchetas | seco | **objetos** · `chip-lay-1..3` + `chips-collide-1..4` (7 chinchetas distintas) | polka | — |
| 8:31 | STINGER + «¿Y CÓMO ERA ESTO LEGAL?» | silencio y golpe | `whoosh_v` (s10) + `pop_v` (s10) + **impactos** · `impactPunch_heavy_000` (en lugar de boom: no es una tarjeta numerada) | → piano_serio | — |
| 8:35 | Jager con toga y pizarra | seco | **objetos** · `cloth2` (la toga) | piano | Sin efectos cómicos en este bloque. |
| 8:41 | Tiza «1906» y etiqueta gigante | seco | **objetos** · `tiza_v` (síntesis: tiza en la pizarra) | piano | — |
| 8:50 | Lupa; deja la etiqueta | seco | **objetos** · `bookPlace3` (deja la etiqueta) | piano | — |
| 8:56 | Tiza «1914»; el candado se cierra | seco | **objetos** · `tiza_v` (otra semilla)<br>**impactos** · `impactMetal_heavy_000` (candado) | piano | — |
| 9:01 | STINGER + tarjeta N.º 1 | silencio y golpe | `whoosh_v` (s11) + `pop_v` (s11) + `boom_v` (1) | → caja_musica en menor | — |
| 9:05 | Misma botica, mismo encuadre | seco | **objetos** · `campanilla_puerta` (CALLBACK del 0:00) | caja en menor | El oído reconoce el principio. |
| 9:09 | La mano se aparta despacio | seco | **objetos** · `cloth1` (2.º uso, más de 6 min) | caja −6 dB | — |
| 9:12 | «HEROIN» (etiqueta recreada) | seco | **impactos** · `impactBell_heavy_000` (2.º uso, más de 8 min) + silencio de 0,5 s | CALLA | — |
| 9:17 | ASPIRIN y HEROIN lado a lado | seco | **impactos** · `impactGlass_medium_003`, `impactGlass_medium_004` | caja | — |
| 9:24 | Balanza | seco | **objetos** · `metalPot2` (platillo)<br>**objetos** · `metalPot3` (oscila) | caja | — |
| 9:31 | Anuncio de 1901 RECREADO | seco | **objetos** · `card-place-3` | caja | — |
| 9:37 | Jager abraza el frasco | seco | **cómicos** · `suspiro_v` (síntesis: suspiro largo) | caja | — |
| 9:41 | Se vuelca la balanza; sello «PROHIBIDO · 1924» | seco | **impactos** · `impactMetal_heavy_002` (balanza)<br>**impactos** · `impactPunch_heavy_002` (sello) | CALLA en el sello | Consecuencia: golpe seco, no gag. |
| 9:50 | La botica se vacía | seco | **objetos** · `footstep_wood_003..004` (pasos que se alejan) | polka_limpia (cierre) | — |
| 9:58 | El brujo ofendido | seco | **cómicos** · `boing_v` (última semilla)<br>**cómicos** · `grillo_v` (otra semilla) | polka | — |
| 10:04 | Jager con un frasco en cada mano | seco | **interfaz** · `maximize_009` (aparece «¿CUÁL ES MÁS BESTIA?») | polka | — |
| 10:10 | TARJETA FINAL con el logo | seco | **interfaz** · `logo_sting` (2.º uso, más de 9 min) | final | — |

## Recuento previsto (lo audita mezcla_largo_m.py al montar)
- **Archivos de Kenney distintos:** más de 75. **Variantes sintetizadas:** más de 30 (whoosh_v, pop_v, boom_v, gota_v, crepita_v, riser_v, grillo_v, boing_v, cascabel_v, sorbo_v, fanfarria_v + las nuevas de abajo).
- **Las 6 familias** están presentes en todos los capítulos, salvo en el giro legal (a propósito: solo objetos e impactos).
- **Síntesis nueva que hay que programar en mezcla_largo_m.py** (0 créditos): campanilla_puerta, tos_jager, burbuja_aceite, fuego_chispa, papel_flota, abanico, risita_v, silbido_asma, cerilla, humo_barrido, vapor_v, hoja_calendario (ya existe en M), pitido_ordenador, llamarada, masticar_v, vapor_fabrica, pluma_v, vela, vino_servir, burbujas_v, hojas_caen, periodico_cae, whoosh_etiqueta, hielo_vaso, matasuegras, llanto_lejano (muy filtrado), reloj_pared, ronquido_v, rotulador_v, plastilina_v, tiza_v, suspiro_v.
- **Repeticiones:** solo las dos de callback, más los segundos usos marcados, todos con más de 90 s de separación.
