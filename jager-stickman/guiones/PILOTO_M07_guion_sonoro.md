# PILOTO M · Fase 4 · Guion sonoro plano a plano (regla de variedad sonora)
«Los 10 tratamientos médicos más ASQUEROSOS de la historia» · se lee junto al guion visual v2 (PILOTO_M04_guion_visual.md), con los mismos tiempos.

**Reglas aplicadas**
- Mínimo 40 sonidos distintos en 6 familias. Un mismo sonido, nunca antes de 90 s y como mucho 3 veces por vídeo. La única repetición es el callback intencionado del fuelle (0:00 = 13:20).
- Al menos el 50 % de los cortes, en seco. Las transiciones con efecto se reservan a las tarjetas y a las tres transiciones únicas.
- Foley ligado a la acción: cada efecto tiene un gesto o un objeto en pantalla.
- Un tema musical por capítulo. La música calla antes de cada remate.
- **Variantes:** si dos variantes suenan igual al oído, cuentan como el mismo sonido. Los bombeos de fuelle bajan de 13 a 7 en todo el vídeo y cada uno tiene otro carácter (cuero, silbido, ronco, rápido, eco, largo).
- **Banco:** los nombres son de Kenney (CC0) o de nuestra síntesis. Cuando llegue ESTUDIO/SFX_BANCO por Drive, se sustituyen por sus ID sin cambiar la intención.

## Música por capítulo
| Capítulo | Tema |
|---|---|
| Prólogo | polka cómica |
| N.º 10 | pizzicato |
| N.º 9 | acordeón parisino |
| N.º 8 | lira romana |
| N.º 7 | percusión egipcia |
| N.º 6 | laúd renacentista desafinado |
| N.º 5 | clavecín victoriano |
| N.º 4 | swing de los años 20 |
| N.º 3 | flauta y tambor de feria |
| N.º 2 | clavecín barroco solemne |
| N.º 1 | coro grave |
| Cierre | pizzicato (callback del n.º 10) |

## Plano a plano
| t | plano | corte | efectos (familia · id · qué es) | música | por qué |
|---|---|---|---|---|---|
| 0:00 | Primerísimo plano: boquilla de un fuelle humeante que entra en cuadro … | seco | **aire** · `soplo_fuelle_A` (bombeo de fuelle grave, cuero que cruje)<br>**objetos/foley** · `tabaco_crepita_A` (brasa de tabaco) | polka (entra a los 0,3 s) | El fuelle se oye antes de entenderse: la curiosidad empieza por el oído. |
| 0:02 | Gran angular: Jager empapado, boca abajo en la camilla; médico con pel… | seco | **agua** · `gotas_ropa_A` (6 gotas de tono distinto cayendo de la ropa)<br>**impactos** · `impactGlass_light_001` (destello de la farola) | polka | Las gotas cuentan que está empapado sin decirlo. |
| 0:05 | Punch-in 118 % a la cara de Jager, que gira los ojos hacia atrás | seco | **cómicos/voces/animales** · `boing_grave` (muelle grave al congelar)<br>**interfaz** · `glitch_001` (parón de imagen) | polka CALLA 0,4 s antes | Silencio + boing: el remate necesita hueco. |
| 0:08 | Plano medio: Jager se sienta en una camilla de hospital neutra, con ba… | seco | **objetos/foley** · `card-slide-1..8` (10 cartas en cascada (8 archivos + card-place-1/2)) | polka | Cada carta suena distinta: la cascada se oye como una lista. |
| 0:12 | Contador 10→1 sobre una pila de libros antiguos que se abren | seco | **objetos/foley** · `bookOpen + bookFlip1/2/3` (un libro por palabra) | polka | Libros que se abren al ritmo de «reales, con fuente». |
| 0:16 | Destello: una cuchara entra en un tarro de botica «MUMIA» y asoma la m… | flash | **objetos/foley** · `metalClick` (cuchara en el tarro)<br>**impactos** · `impactBell_heavy_000` (campana grave (no boom))<br>**impactos** · `impactSoft_medium_001` (la mano de la momia asoma) | polka CALLA | El adelanto del n.º 1 suena solemne: campana, no explosión. |
| 0:20 | Calendario de pared que pasa hojas desde 1600 hasta 1924; coche de épo… | seco | **objetos/foley** · `hoja_calendario_1..8` (8 hojas arrancadas (síntesis, todas distintas))<br>**cómicos/voces/animales** · `bocina_antigua` (bocina de coche de 1924) | polka | La bocina sitúa los años 20 por el oído. |
| 0:24 | LOGO JAGER STICKMAN, 1,4 s | seco | **interfaz** · `sting_logo` (sting del canal) | — (sting) | Logo después del gancho. |
| 0:26 | Jager se agarra a la camilla; el médico con peluca entra por la izquie… | seco | **cómicos/voces/animales** · `gulp_jager` (trago de saliva)<br>**objetos/foley** · `drawKnife1` (sale la sierra)<br>**objetos/foley** · `cloth1` (Jager se encoge (tela))<br>**objetos/foley** · `drawKnife3` (guarda la sierra) | polka | Foley pegado a cada gesto del gag. |
| 0:30 | Primer plano de la mirada a cámara | seco | **cómicos/voces/animales** · `grillos` (grillos (silencio cómico)) | polka CALLA | El grillo es el chiste: nadie se ríe. |
| 0:33-0:45 | TARJETA N.º 10: un «10» de lacre rojo cae sobre un pergamino | TARJETA | **aire** · `riser_10` (subida de 1 s)<br>**impactos** · `impactSoft_heavy_000` (golpe de sello de lacre)<br>**objetos/foley** · `lacre_salpica` (cera que salpica (síntesis)) | silencio 0,5 s → entra PIZZICATO | Cada tarjeta tiene un golpe hecho del material de su número. |
| 0:45 | Exterior de una casa colonial nevada, al atardecer | seco | **aire** · `viento_nieve` (viento invernal)<br>**cómicos/voces/animales** · `caballo_relincha` (relincho lejano (síntesis)) | pizzicato | Invierno y Virginia por el oído en 4 s. |
| 0:49 | Jager en la cama con una bufanda; la garganta brilla en rojo | seco | **cómicos/voces/animales** · `tos_ronca` (tos ronca (síntesis grave)) | pizzicato | El síntoma se oye. |
| 0:52 | Tres médicos con peluca aparecen a la vez al lado de la cama | seco | **cómicos/voces/animales** · `trompeta_desafinada` («tadaa» desafinado) | pizzicato | La entrada triunfal ridícula de los médicos. |
| 0:55 | Cuencos de latón: 1, 2, 3 en fila sobre la mesilla | seco | **impactos** · `impactPlate_light_000/001/002` (tres cuencos de latón, un archivo cada uno) | pizzicato al ritmo | Tres golpes distintos sobre el pulso de la música. |
| 1:00 | Retrato al óleo con marco dorado; Jager con peluca blanca encima | seco | **interfaz** · `bong_001` (campanita de museo) | pizzicato | El retrato suena a museo. |
| 1:04 | Botellas de agua de 1 l que se llenan de rojo junto a Jager; reloj de … | seco | **objetos/foley** · `tictac_acelera` (reloj de pared que se acelera (síntesis))<br>**agua** · `botella_llena` (líquido llenando (síntesis)) | pizzicato | Tiempo y litros a la vez. |
| 1:09 | Jager se vuelve gris por zonas (desaturación) | seco | **interfaz** · `error_003` (barra de vida que baja) | pizzicato se desafina | Lenguaje de videojuego para el 40 %. |
| 1:13 | Los 4 humores: 4 jarras que hierven (sangre, flema, bilis amarilla y n… | seco | **agua** · `burbujeo_jarras` (4 jarras hirviendo) | pizzicato | Los humores burbujean. |
| 1:19 | Un médico señala con el dedo la jarra roja | seco | **interfaz** · `select_001` («ding» del dedo en la jarra) | pizzicato | Señalar con sonido de selección. |
| 1:23 | La vela de la mesilla se apaga | seco | **aire** · `vela_soplo` (vela que se apaga (único sonido)) | SILENCIO total 0,6 s | La muerte de Washington: casi nada suena. |
| 1:27 | Jager-fantasma, transparente, se levanta de la cama y se mira las mano… | seco | **cómicos/voces/animales** · `fantasma_feria` («uuuh» de feria (síntesis)) | pizzicato vuelve flojo | Rompe la tristeza. |
| 1:31 | Primer plano del fantasma de Jager, que mira a cámara | seco | **aire** · `riser_giro1` (subida de 2 s) | pizzicato sube | GIRO 1: el sonido promete lo que viene. |
| 1:35 | Destello: una fábrica de ladrillo con chimenea y un frasco con la etiq… | seco | **impactos** · `sello_censura` (sello de goma corto) | pizzicato | La censura suena a burocracia. |
| 1:40-1:55 | TARJETA N.º 9: un tarro de cristal cae y en él se forma un «9» con san… | TARJETA | **impactos** · `impactGlass_heavy_001` (tarro de cristal que cae)<br>**agua** · `squelch_sanguijuelas` (chapoteo viscoso (síntesis)) | silencio 0,6 s → ACORDEÓN parisino | El n.º 9 suena a cristal y viscoso. |
| 1:55 | Sala de hospital de París de 1833: filas de camas, ventanales | seco | **cómicos/voces/animales** · `murmullo_sala` (murmullo de hospital) | acordeón | Sala llena por el oído. |
| 1:59 | Un médico con bigote abre un tarro enorme | seco | **objetos/foley** · `cards-pack-open-1` (tapa del tarro que salta) | acordeón | «Plop» de tapa con un archivo inesperado (paquete de cartas): suena a tapón. |
| 2:03 | Sanguijuela que cae sobre el brazo de Jager, en primerísimo plano | seco | **agua** · `splat_sanguijuela` (caída húmeda (síntesis)) | acordeón | Asco de 1 s, sonoro y no visual. |
| 2:06 | Retrato-cartel de Broussais con un megáfono | seco | **cómicos/voces/animales** · `megafono` (voz por megáfono, ininteligible) | acordeón | Broussais como charlatán. |
| 2:10 | Tres pacientes: con tos, con una pierna rota, con hipo; a todos les ca… | seco | **agua** · `plic_1/2/3` (tres caídas de tono distinto) | acordeón | Tres pacientes, tres sonidos. |
| 2:14 | Jager convertido en perchero de sanguijuelas, con un contador que lleg… | seco | **objetos/foley** · `chips-stack-1..3` (contador de tragaperras con fichas) | acordeón | El contador suena a casino: absurdo. |
| 2:19 | Mapa de Europa de pergamino: barcos y carros desde España y Hungría | seco | **agua** · `olas_mapa` (olas cortas)<br>**objetos/foley** · `creak3` (carromato) | acordeón | Rutas por mar y tierra. |
| 2:26 | Una montaña de tarros cubre la torre de una iglesia de París | seco | **impactos** · `impactGlass_medium_000..004` (cascada de tarros) | acordeón | La pila crece en sonido. |
| 2:31 | Un estanque vacío con un cartel: «AGOTADO» | seco | **cómicos/voces/animales** · `rana_triste` (croar descendente (síntesis)) | acordeón CALLA | Gag de la rana. |
| 2:37 | Quirófano moderno y limpio; una mano reimplantada con una sanguijuela … | barrido blanco (único) | **interfaz** · `monitor_pitido` (pitido de monitor moderno) | cambia a pad moderno 6 s | Contraste de época. |
| 2:45 | Jager con bata de cirujano le guiña el ojo a la sanguijuela | seco | **interfaz** · `toggle_001` (guiño) | acordeón vuelve | Guiño sonoro. |
| 2:50 | El médico con peluca se asoma por la puerta del quirófano con el fuell… | seco | **aire** · `soplo_fuelle_B` (soplido corto del médico (reenganche)) | acordeón | El fuelle anuncia el n.º 3. |
| 2:55-3:05 | TARJETA N.º 8: un «8» de espuma dental en un espejo de bronce | TARJETA | **impactos** · `impactPlate_heavy_000` (espejo de bronce)<br>**agua** · `gargaras` (gárgaras (síntesis)) | silencio 0,5 s → LIRA romana | Bronce + gárgaras: el n.º 8. |
| 3:05 | Foro romano soleado; Catulo con un rollo de papiro y cara de mala lech… | seco | **cómicos/voces/animales** · `gaviotas_foro` (gaviotas del Mediterráneo) | lira | Roma soleada. |
| 3:10 | Egnatius sonríe con unos dientes que deslumbran (bloom) | seco | **interfaz** · `glass_001` (destello de dientes) | lira | El brillo suena. |
| 3:15 | Montaje: Egnatius sonríe en un funeral y en un juicio | seco | **cómicos/voces/animales** · `murmullo_escandalo` («¡oh!» de escándalo) | lira | Reacción del público romano. |
| 3:20 | Catulo susurra a cámara tapándose la boca | seco | **cómicos/voces/animales** · `psst` (susurro) | lira baja | Intriga. |
| 3:24 | Un vaso dorado sobre un pedestal con un foco | seco | **cómicos/voces/animales** · `coro_celestial_corte` (coro cortado en seco) | lira CALLA | Solemnidad ridícula. |
| 3:28 | Jager se acerca el vaso a la boca y frena; pantalla partida: su cara /… | seco | **impactos** · `impactWood_light_002` (golpe de pantalla partida) | silencio | Golpe seco de la pantalla partida. |
| 3:32 | Mapa de Hispania de pergamino que se enrolla; una flecha cae en la Mes… | seco | **objetos/foley** · `chop` (flecha que se clava en el mapa) | lira | La flecha se clava. |
| 3:37 | Jager mira a cámara, señalando el mapa | seco | **cómicos/voces/animales** · `gaita_breve` (dos notas de gaita) | lira | Guiño local. |
| 3:42 | Catulo, rojo de ira, rompe el papiro | seco | **aire** · `olla_silba` (vapor por las orejas) | lira | Catulo cabreado. |
| 3:48 | Gráfico con un signo de interrogación gigante sobre Hispania | seco | **cómicos/voces/animales** · `hmm_contrabajo` (nota de duda) | lira | Duda histórica. |
| 3:53 | Fórmula NH₃ que flota sobre el vaso; burbujas | seco | **agua** · `burbujas_quimica` (burbujas finas) | lira | Química. |
| 4:00 | Egnatius dice «hola» a Jager y a Jager se le marchitan las plantas de … | seco | **cómicos/voces/animales** · `trombon_marchita` (gemido de trombón) | lira CALLA | Gag del aliento. |
| 4:07-4:15 | TARJETA N.º 7: un «7» de jeroglíficos que se graba en la piedra | TARJETA | **impactos** · `impactMining_002` (cincel en piedra)<br>**impactos** · `impactMining_004` (segundo golpe) | silencio 0,4 s → PERCUSIÓN egipcia | Cambio de acto con piedra. |
| 4:15 | Templo egipcio con antorchas; un papiro gigante que se desenrolla por … | seco | **objetos/foley** · `papiro_cruje` (papiro que se desenrolla (síntesis))<br>**aire** · `antorcha` (llama de antorcha) | percusión | Templo vivo. |
| 4:21 | Jeroglíficos que se iluminan uno a uno | seco | **interfaz** · `sistro` (campanillas de sistro (síntesis)) | percusión | Jeroglíficos que se encienden. |
| 4:26 | Jager con gafas de lectura, inclinado sobre el papiro | seco | **interfaz** · `maximize_002` (lupa que amplía) | percusión | Lupa. |
| 4:30 | Redoble; el jeroglífico del cocodrilo crece | seco | **impactos** · `redoble` (redoble de tambor (síntesis)) | percusión se para | Tensión. |
| 4:33 | Un cocodrilo real aparece detrás de Jager | seco | **cómicos/voces/animales** · `rugido_cocodrilo` (rugido grave)<br>**cómicos/voces/animales** · `pedorreta_suave` (pedorreta corta) | SILENCIO 0,5 s antes | El susto y el chiste. |
| 4:37 | Plano y contraplano: Jager ↔ cocodrilo, que se miran | seco | **cómicos/voces/animales** · `grillo_egipcio` (sistro muy lento) | silencio | Silencio incómodo. |
| 4:41 | Pizarra con dos columnas: «DENTRO?» / «QUEMADO?» | seco | **objetos/foley** · `scratch_003` (tiza que chirría) | percusión suave | Pizarra. |
| 4:48 | Una pareja egipcia se aleja de una nube de humo verde | seco | **aire** · `whoosh_huida` («fiuuu» de huida) | percusión | Huida. |
| 4:53 | Jager con una pinza en la nariz asiente a cámara | seco | **objetos/foley** · `metalPot1` (pinza de la nariz «clac») | percusión | Remate. |
| 4:57 | Jager sale corriendo por el pasillo del templo; el cocodrilo bosteza | seco | **objetos/foley** · `footstep00..04` (carrera de 5 pasos de madera (rpg)) | percusión rápida | Acción. |
| 5:01 | Dos macetas, una de trigo y otra de cebada, que crecen en time-lapse | seco | **cómicos/voces/animales** · `brote_pop` (brotes que asoman (síntesis)) | percusión | Dato bonito. |
| 5:10 | Un río lleno de cocodrilos que saludan | seco | **agua** · `chapoteo_rio` (chapoteos de cocodrilos) | percusión | Remate. |
| 5:16-5:25 | TARJETA N.º 6: un «6» de mercurio líquido que rueda y se forma | TARJETA | **impactos** · `impactMetal_medium_003` (gota metálica que cae)<br>**agua** · `mercurio_rueda` (bola líquida que rueda (síntesis)) | silencio 0,5 s → LAÚD desafinado | Metal líquido. |
| 5:25 | Taberna del s. XVI, de noche y festiva; Jager brinda | seco | **objetos/foley** · `jarras_brindis` (jarras que chocan (impactGlass_light_003))<br>**cómicos/voces/animales** · `taberna` (murmullo de taberna) | laúd festivo | Fiesta. |
| 5:30 | Gallo; Jager en la cama con manchas rojas, horrorizado ante el espejo | seco | **cómicos/voces/animales** · `gallo` (quiquiriquí (síntesis)) | laúd para | Elipsis. |
| 5:35 | Un frasco de mercurio sobre la mesa, que refleja la cara de Jager | seco | **agua** · `gloop_metal` (gloop metálico) | laúd | Mercurio. |
| 5:39 | Montaje: pomada plateada / pastilla / Jager en una caja de vapor con l… | seco | **objetos/foley** · `crema` (chapoteo de crema)<br>**cómicos/voces/animales** · `glup` (trago)<br>**aire** · `vapor_caja` (vapor) | laúd | Tres formas, tres sonidos. |
| 5:45 | Médico con lupa examina la boca de Jager | seco | **cómicos/voces/animales** · `hmm_medico` («hmm») | laúd | Examen. |
| 5:49 | Un cubo bajo la barbilla que se llena; medidor de litros | seco | **agua** · `cubo_desborda` (goteo que pasa a cascada) | laúd | Litros. |
| 5:55 | Un diente cae en un plato de estaño | seco | **impactos** · `impactTin_medium_002` (diente en plato de estaño) | laúd | Detalle seco. |
| 5:58 | El flequillo de Jager cae en bloque | seco | **objetos/foley** · `cloth_pelo` (swish de pelo (síntesis)) | laúd | Gag. |
| 6:02 | Una estatua de Venus guiña un ojo en un pedestal | seco | **interfaz** · `arpa` (arpa corta (síntesis)) | laúd | Venus. |
| 6:07 | Estatua de Mercurio con sandalias aladas que esposa a Jager | seco | **objetos/foley** · `esposas` (esposas «clic-clac» (metalLatch no; síntesis)) | laúd | Remate. |
| 6:13 | Zoom lento hacia atrás: Jager desdentado mira a cámara rodeado de fras… | seco | **aire** · `whoosh_zoom_atras` (aire inverso del zoom) | laúd CALLA | Revelación. |
| 6:18 | Una placa de Petri con moho verde que brilla; los microbios huyen | seco | **cómicos/voces/animales** · `fanfarria_penicilina` (fanfarria de 3 notas) | laúd vuelve | Alivio. |
| 6:28-6:40 | TARJETA N.º 5: un «5» hecho con píldoras metálicas que ruedan | TARJETA | **impactos** · `impactTin_medium_000` (píldoras metálicas)<br>**objetos/foley** · `dice-throw-1` (bolitas que ruedan) | silencio 0,7 s → CLAVECÍN victoriano | Píldoras. |
| 6:40 | Salón victoriano con chimenea; una cajita de terciopelo se abre y apar… | seco | **objetos/foley** · `doorOpen_1` (bisagra de cajita (puerta pequeña, acelerada))<br>**interfaz** · `glass_003` (destello) | clavecín | Joya. |
| 6:45 | Diagrama cómico del intestino como tobogán de parque acuático | seco | **cómicos/voces/animales** · `tobogan_wiii` («wiii» de tobogán) | clavecín | Diagrama. |
| 6:51 | Jager se la traga; se oye una tubería | seco | **agua** · `tuberia` (tubería que ruge) | clavecín CALLA | Gag sonoro. |
| 6:55 | La bolita sale disparada al final del tobogán | seco | **interfaz** · `pluck_002` («pling») | clavecín | Intacta. |
| 7:00 | Jager con guantes de goma y un colador, de espaldas, junto a un orinal… | seco | **objetos/foley** · `guantes_goma` (guantes «flap») | clavecín | Sugerir. |
| 7:06 | Jager mira a cámara con la bolita en dos dedos; congelado | seco | — seco: sin efecto | SILENCIO 0,6 s | GIRO 2: silencio total. |
| 7:11 | Retrato familiar victoriano: abuelo, padre e hijo con la misma cajita | seco | **objetos/foley** · `footstep_carpet_000..002` (pasos de vals sobre alfombra) | clavecín | La familia. |
| 7:18 | Testamento con lacre: «A mi hijo le dejo… la píldora» | seco | **objetos/foley** · `pluma_rasga` (pluma sobre pergamino) | clavecín | Testamento. |
| 7:25 | Abuelo en la cama le entrega la cajita a Jager con solemnidad | seco | **cómicos/voces/animales** · `coro_solemne` (coro breve) | clavecín grave | Ceremonia. |
| 7:33 | Jager, con cara de horror absoluto | seco | **cómicos/voces/animales** · `trompeta_wahwah` («wah-wah») | clavecín CALLA | Reacción. |
| 7:37 | Un diploma enmarcado y un estetoscopio; una luz verde se cuela por la … | seco | **interfaz** · `zumbido_electrico` (zumbido de neón) | clavecín | Reenganche. |
| 7:45-7:55 | TARJETA N.º 4: un «4» de neón verde que se enciende con chisporroteo | TARJETA | **impactos** · `chispa_neon` (chispazo de neón (síntesis))<br>**interfaz** · `switch_003` (interruptor) | silencio 0,5 s → SWING años 20 | Neón. |
| 7:55 | Escaparate art déco: crema, chocolate y pasta de dientes que brillan e… | seco | **interfaz** · `campanilla_tienda` (campanilla de puerta) | swing | Tienda. |
| 8:01 | Cartel publicitario: «RADITHOR ¡ENERGÍA PERPETUA!» | seco | **cómicos/voces/animales** · `radio_anuncio` (voz de radio ininteligible) | swing | Publicidad. |
| 8:06 | Jager brinda con una botellita verde y empieza a brillar | seco | **cómicos/voces/animales** · `glup_2` (trago)<br>**interfaz** · `zzzt` (brillo eléctrico) | swing | Brillo. |
| 8:10 | Campo de golf; Byers se lesiona el brazo con un swing | seco | **impactos** · `impactWood_medium_001` (golpe de golf)<br>**impactos** · `impactPunch_medium_003` («crac» del brazo) | swing | Byers. |
| 8:16 | Consulta: un médico le receta las botellas con una sonrisa | seco | **impactos** · `impactPlank_medium_002` (sello en la receta) | swing | Receta. |
| 8:21 | Montaña de botellas vacías que crece; contador | seco | **impactos** · `impactGlass_light_004` (botellas en aumento) | swing | Cantidad. |
| 8:28 | Plano en rayos X: el esqueleto de Jager, verde y brillante | seco | **interfaz** · `geiger` (Geiger «tic-tic») | swing se apaga | Rayos X. |
| 8:34 | Lápida art déco con «1932» | seco | **interfaz** · `campana_lejana` (campana lejana) | silencio | Lápida. |
| 8:39 | Periódico que gira y se para en la portada | giro de periódico (único) | **objetos/foley** · `rotativa` (rotativa de imprenta) | swing | Titular. |
| 8:47 | Jager se tapa la boca con las dos manos; en los rayos X la mandíbula p… | seco | **interfaz** · `geiger_dispara` (Geiger que se dispara y corta) | silencio | Sin gore. |
| 8:52 | Sello rojo «PROHIBIDO» sobre el cartel de Radithor | seco | **impactos** · `impactMetal_heavy_003` (sello PROHIBIDO metálico) | swing final | Consecuencia. |
| 9:00-9:10 | TARJETA N.º 3: un «3» de humo que se forma y se deshace | TARJETA | **aire** · `riser_3` (subida)<br>**impactos** · `impactPunch_heavy_002` (golpe)<br>**impactos** · `boom_3` (boom (único boom del vídeo))<br>**aire** · `whoosh_humo` (whoosh de humo) | silencio 0,8 s → FLAUTA y tambor de feria | El n.º 3. |
| 9:10 | Mismo encuadre que en 0:02, pero desde el otro lado del río (espejo) | seco | **aire** · `soplo_eco` (eco del fuelle de 0:00) | flauta | Callback. |
| 9:14 | Fachada georgiana con un cartel dorado: «SOCIEDAD PARA LA RECUPERACIÓN… | seco | **objetos/foley** · `cascos_1..10` (cascos sobre adoquín (síntesis, distintos))<br>**objetos/foley** · `creak2` (rueda de carruaje) | flauta | Londres. |
| 9:20 | Una corona dorada cae sobre el cartel | seco | **cómicos/voces/animales** · `silbido_caida` (silbido de la corona)<br>**impactos** · `impactMetal_heavy_001` (corona)<br>**cómicos/voces/animales** · `fanfarria_2notas` (fanfarria)<br>**objetos/foley** · `handleCoins` (tintineo) | flauta | REAL. |
| 9:25 | Casetas de madera a lo largo del río; en cada una, un maletín | seco | **cómicos/voces/animales** · `gaviota_a/b` (dos gaviotas)<br>**agua** · `olas_tamesis` (olas) | flauta | Orilla. |
| 9:31 | Maletín de madera abierto: fuelle, tubo de latón, pipa | seco | **objetos/foley** · `metalLatch + beltHandle1 + creak1` (cierres y tapa)<br>**interfaz** · `select_002 / pluck_001 / select_005` (etiquetas) | flauta | Kit. |
| 9:37 | Jager, chorreando, mira el kit con pánico | seco | **agua** · `gotas_ropa_B` (8 gotas nuevas)<br>**objetos/foley** · `cloth3` (susto) | flauta | Pánico. |
| 9:41 | El médico con peluca enciende la pipa y la bombea | seco | **objetos/foley** · `scratch_001` (fósforo)<br>**objetos/foley** · `tabaco_crepita_B` (tabaco)<br>**aire** · `soplo_fuelle_C..F` (4 bombeos MUY distintos: cuero, silbido, ronco, rápido) | flauta | Estimular. |
| 9:47 | Plano general lejano: nube de humo detrás de un barril; gaviotas que h… | seco | **aire** · `puf_nube` (nube)<br>**cómicos/voces/animales** · `pedorreta_fuelle` (pedorreta)<br>**cómicos/voces/animales** · `gaviota_3..7` (bandada que huye) | SILENCIO 0,5 s antes | Elipsis. |
| 9:52 | Primer plano de Jager tras el barril, con los ojos como platos | seco | **cómicos/voces/animales** · `tetera` (silbido de tetera)<br>**objetos/foley** · `cloth4` (susto) | flauta | Reacción. |
| 9:56 | Panfleto de 1795 con un sello: «EFICACÍSIMO» | seco | **objetos/foley** · `cloth2 + bookPlace1` (panfleto) | flauta | Documento. |
| 10:03 | Tachón rojo sobre el panfleto | seco | **objetos/foley** · `rotulador` (rotulador chirriando)<br>**impactos** · `sello_eficacisimo` (sello (antes)) | flauta | Tachón. |
| 10:08 | Jager con traje del s. XXI soplando un fuelle hacia un jefe que sonríe… | seco | **interfaz** · `teclas_oficina` (teclas (síntesis))<br>**aire** · `soplo_oficina` (1 solo soplido largo (no 5)) | flauta en clave moderna | Callback. |
| 10:15-10:25 | TARJETA N.º 2: una corona sobre una calavera de porcelana (simpática, … | TARJETA | **impactos** · `impactBell_heavy_002` (corona sobre porcelana)<br>**objetos/foley** · `porcelana` (tintineo) | silencio 0,5 s → CLAVECÍN barroco solemne | Regio. |
| 10:25 | Salón de palacio de 1685; Carlos II, con peluca enorme, remueve un cho… | seco | **objetos/foley** · `cucharilla` (cucharilla en porcelana) | clavecín | Palacio. |
| 10:31 | Saco de monedas que cae sobre la mesa | seco | **objetos/foley** · `chips-collide-1..4` (lluvia de monedas) | clavecín | Fortuna. |
| 10:36 | Frasco con etiqueta caligráfica: «GOTAS DEL REY» | seco | **interfaz** · `glass_005` (campanilla de cristal) | clavecín | Frasco. |
| 10:40 | Jager, de lacayo, huele el frasco y se le ponen los ojos en espiral | seco | **cómicos/voces/animales** · `boing_espiral` (espiral (síntesis distinta del boing de 0:05)) | clavecín | Gag. |
| 10:44 | Redoble barroco; la cámara se acerca al frasco | seco | **impactos** · `timbal` (timbal (síntesis)) | clavecín se para | Tensión. |
| 10:47 | Alambique de cobre con una calavera de porcelana dentro (estilizada) | seco | **agua** · `gota_alambique` (gota única) | SILENCIO 0,6 s | Revelación. |
| 10:52 | El rey echa gotas en el chocolate y lo sorbe con el meñique levantado | seco | **cómicos/voces/animales** · `sorbo` (sorbo ruidoso) | clavecín | Modales. |
| 10:58 | Cama real; médicos que se acercan con cuencos, fuelle y tarros (callba… | seco | **objetos/foley** · `pluma_tic_1..3` (tres tics de pluma) | clavecín | Checklist. |
| 11:06 | La corona rueda por el suelo y se para | seco | **objetos/foley** · `corona_rueda` (moneda que gira hasta parar (síntesis)) | silencio | Muerte. |
| 11:12 | Mapa de Europa con decenas de boticas que se encienden | seco | **interfaz** · `maximize_005..008` (encendidos en cadena) | clavecín | Escala. |
| 11:20 | Una flecha cruza el mapa hasta Egipto; asoma un sarcófago | seco | **aire** · `riser_grave` (riser de 3 s) | clavecín sube | Reenganche final. |
| 11:28-11:40 | TARJETA N.º 1: un sarcófago que se abre y deja ver un «1» dorado | TARJETA | **objetos/foley** · `piedra_desliza` (tapa de sarcófago (síntesis))<br>**impactos** · `impactWood_heavy_004` (golpe final) | silencio 0,8 s → CORO grave | Clímax. |
| 11:40 | Botica del s. XVII: estantes de tarros; uno se ilumina: «MUMIA» | seco | **objetos/foley** · `creak3_suelo` (suelo de madera) | coro | Botica. |
| 11:46 | Momia sentada en una caja, con cara de pocos amigos; el boticario la r… | seco | **objetos/foley** · `rallador` (rallador (síntesis)) | coro | Molida. |
| 11:52 | Primer plano de la momia, ofendida; se le levanta una ceja vendada | seco | **cómicos/voces/animales** · `tos_polvo` («ejem» de momia) | coro | Personaje. |
| 11:56 | Diccionario antiguo: «mumia = betún» → tachado → «momia» | seco | **objetos/foley** · `goma_borrar` (goma) | coro | Error. |
| 12:04 | Un tarro de betún negro al lado de la momia; signo «=» con interrogaci… | seco | **objetos/foley** · `balanza` («clinc» de balanza (impactMetal_light_001)) | coro | Duda. |
| 12:10 | Clientes en fila: uno con un chichón, otro sangrando por la nariz y ot… | seco | **interfaz** · `campanilla_botica_1..3` (tres campanillas distintas) | coro | Para todo. |
| 12:17 | Una sombra en un callejón envuelve un bulto en vendas; un cartel: «MOM… | seco | **objetos/foley** · `papel_arruga` (papel)<br>**objetos/foley** · `footstep_snow_000..002` (pasos furtivos) | coro tenso | Escándalo. |
| 12:24 | Jager con una cuchara frente al tarro; medidor «¿TE LO HARÍAS?» al máx… | seco | **cómicos/voces/animales** · `spoing` (aguja que revienta) | coro | Medidor. |
| 12:30 | Pantalla negra; solo la voz | negro (único) | **cómicos/voces/animales** · `latido` (un latido) | SILENCIO | Antes del giro. |
| 12:34 | Lista de precios antigua que se despliega; una línea iluminada: «Mumia… | seco | **objetos/foley** · `maquina_escribir` (máquina de escribir) | coro bajo | Merck. |
| 12:41 | Congelado de «1924» enorme; alrededor, coches, radio y jazz | seco | **impactos** · `golpe_1924` (golpe (impactPunch_heavy_004))<br>**cómicos/voces/animales** · `trompeta_jazz` (trompeta de jazz) | SILENCIO 0,5 s → jazz de 2 s | Giro final. |
| 12:47 | Foto sepia de una familia de los años 20 en la que Jager se cuela | seco | **interfaz** · `obturador` (obturador antiguo) | coro suave | Personal. |
| 12:53 | La momia le quita la cuchara a Jager y se va, indignada | seco | **objetos/foley** · `arrastre_momia` (pasos que se arrastran) | coro | Gag final. |
| 13:00 | Jager en un hospital moderno, sonriendo con una tirita | seco | **interfaz** · `monitor_amable` (pitido amable) | PIZZICATO vuelve (callback) | Hoy. |
| 13:05 | Un Jager futurista con holograma ve este mismo vídeo y se ríe | seco | **cómicos/voces/animales** · `risa_futura` (risa enlatada filtrada) | pizzicato | Reflexión. |
| 13:12 | Pantalla dividida: el fuelle frente a la cuchara de momia | seco | **interfaz** · `confirmation_002` (votación) | pizzicato | CTA. |
| 13:20 | Jager pasea junto al Támesis; el médico con peluca sale: «¿Se ha caído… | seco | **aire** · `soplo_fuelle_A` (EL MISMO de 0:00 (callback intencionado, a 13 min)) | pizzicato | Loop. |
| 13:30 | Encadena con el plano de 0:00 (la boquilla del fuelle) | seco | — seco: sin efecto | pizzicato enlaza con 0:00 | Loop perfecto. |

## Auditoría
- Planos: 144 · cortes en seco: 130 (**90 %**, mínimo 50 %)
- Sonidos distintos: **254** (mínimo 40), en **6 familias** (mínimo 6)
- Repeticiones que incumplen la regla: **0** 
- Callback intencionado: `soplo_fuelle_A` en 0:00 y 13:20 (2 usos, separados 13 min).
- Sustituciones respecto a la escena de prueba: boom solo 1 vez (n.º 3); campana en lugar de boom en el adelanto; 0 congelados repetidos (3 en todo el vídeo).

- **aire** (18 id): antorcha, olla_silba, puf_nube, riser_10, riser_3, riser_giro1, riser_grave, soplo_eco, soplo_fuelle_A, soplo_fuelle_B, soplo_fuelle_C..F, soplo_oficina, vapor_caja, vela_soplo, viento_nieve, whoosh_huida, whoosh_humo, whoosh_zoom_atras
- **objetos/foley** (52 id): arrastre_momia, balanza, bookOpen + bookFlip1/2/3, card-slide-1..8, cards-pack-open-1, cascos_1..10, chips-collide-1..4, chips-stack-1..3, chop, cloth1, cloth2 + bookPlace1, cloth3, cloth4, cloth_pelo, corona_rueda, creak2, creak3, creak3_suelo, crema, cucharilla, dice-throw-1, doorOpen_1, drawKnife1, drawKnife3, esposas, footstep00..04, footstep_carpet_000..002, footstep_snow_000..002, goma_borrar, guantes_goma, handleCoins, hoja_calendario_1..8, jarras_brindis, lacre_salpica, maquina_escribir, metalClick, metalLatch + beltHandle1 + creak1, metalPot1, papel_arruga, papiro_cruje, piedra_desliza, pluma_rasga, pluma_tic_1..3, porcelana, rallador, rotativa, rotulador, scratch_001, scratch_003, tabaco_crepita_A, tabaco_crepita_B, tictac_acelera
- **agua** (17 id): botella_llena, burbujas_quimica, burbujeo_jarras, chapoteo_rio, cubo_desborda, gargaras, gloop_metal, gota_alambique, gotas_ropa_A, gotas_ropa_B, mercurio_rueda, olas_mapa, olas_tamesis, plic_1/2/3, splat_sanguijuela, squelch_sanguijuelas, tuberia
- **impactos** (30 id): boom_3, chispa_neon, golpe_1924, impactBell_heavy_000, impactBell_heavy_002, impactGlass_heavy_001, impactGlass_light_001, impactGlass_light_004, impactGlass_medium_000..004, impactMetal_heavy_001, impactMetal_heavy_003, impactMetal_medium_003, impactMining_002, impactMining_004, impactPlank_medium_002, impactPlate_heavy_000, impactPlate_light_000/001/002, impactPunch_heavy_002, impactPunch_medium_003, impactSoft_heavy_000, impactSoft_medium_001, impactTin_medium_000, impactTin_medium_002, impactWood_heavy_004, impactWood_light_002, impactWood_medium_001, redoble, sello_censura, sello_eficacisimo, timbal
- **cómicos/voces/animales** (45 id): bocina_antigua, boing_espiral, boing_grave, brote_pop, caballo_relincha, coro_celestial_corte, coro_solemne, fanfarria_2notas, fanfarria_penicilina, fantasma_feria, gaita_breve, gallo, gaviota_3..7, gaviota_a/b, gaviotas_foro, glup, glup_2, grillo_egipcio, grillos, gulp_jager, hmm_contrabajo, hmm_medico, latido, megafono, murmullo_escandalo, murmullo_sala, pedorreta_fuelle, pedorreta_suave, psst, radio_anuncio, rana_triste, risa_futura, rugido_cocodrilo, silbido_caida, sorbo, spoing, taberna, tetera, tobogan_wiii, tos_polvo, tos_ronca, trombon_marchita, trompeta_desafinada, trompeta_jazz, trompeta_wahwah
- **interfaz** (28 id): arpa, bong_001, campana_lejana, campanilla_botica_1..3, campanilla_tienda, confirmation_002, error_003, geiger, geiger_dispara, glass_001, glass_003, glass_005, glitch_001, maximize_002, maximize_005..008, monitor_amable, monitor_pitido, obturador, pluck_002, select_001, select_002 / pluck_001 / select_005, sistro, sting_logo, switch_003, teclas_oficina, toggle_001, zumbido_electrico, zzzt
