import re, os, subprocess
G='/home/user/Reino-peludos/jager-stickman/guiones'; S='/home/user/Reino-peludos/jager-stickman/salida'
OUT='/home/user/Reino-peludos/jager-stickman/guiones/fichas_largos'
W='https://en.wikipedia.org/wiki/'
ESTADO02='ESTADO: APROBADO por Christian (20-12-2026, «Apruébalo», vía Operaciones Muse). Jager lo programa en la fecha indicada con las miniaturas A/B de esta carpeta.\n'
ESTADO='ESTADO: APROBADO por Christian (18-12-2026, 20:47 · buzón: APROBADO_2026-12-18_christian-delega-plan-viral.txt, vía Operaciones Muse). Jager lo programa en la fecha indicada con las miniaturas A/B de esta carpeta.\n'
SURV='«¿Sobrevivirías…? · Un día en la historia»'
V={
 '02':dict(n=0,corto='Tradiciones terroríficas',fecha='Miércoles 23-12-2026, 19:00 (Europe/Madrid)',carp='mié 23-12 19h',
  lista='«Navidad oscura» (junto al vídeo del 9-12 y al de Regalos peligrosos)',
  final='Vídeo: «En 1950 regalaban URANIO a los niños por Navidad (y otros 9 regalos peligrosísimos)» (público desde el 18-12) + botón Suscribirse',
  short='Shorts ya publicados de este vídeo: Perchta (13-12), Mari Lwyd (15-12) y Krampus. Ese mismo día a las 13:00 sale V1 «Espumillón», que anuncia Regalos peligrosos.',
  fijado='¿Qué visita es PEOR en Nochebuena: Perchta 🔪 o la calavera de la Mari Lwyd 💀? Elige una 👇',
  fuentes=['Perchta','Mari_Lwyd','Befana','Kallikantzaros','Belsnickel','Christmas_pickle','Christmas_in_Japan']),
 '03':dict(n=1,corto='Regalos peligrosos',fecha='Viernes 18-12-2026, 19:00 (Europe/Madrid) · PROGRAMADO por Jager · https://youtu.be/8wdpeM_ZQbI',carp='vie 18-12 19h',
  lista='«Navidad oscura» (ya creada por Jager con este vídeo y el del 9-12)',
  final='Vídeo: «La Navidad que te vendieron es MENTIRA: 10 secretos oscuros» (público desde el 9-12) + botón Suscribirse',
  short='Short 06 «Uranio» (lun 21-12, 13:00 YouTube / 20:00 Instagram) y vertical V1 «Espumillón» (mié 23-12).',
  fijado='¿Qué regalo es PEOR: el laboratorio con uranio ☢️ o la nieve de amianto ❄️? Elige uno 👇',
  fuentes=['Gilbert_U-238_Atomic_Energy_Laboratory','Lawn_darts','Aqua_Dots','Tinsel','Tickle_Me_Elmo','Cabbage_Patch_Kids']),
 '06':dict(n=2,corto='Vikingos',fecha='Martes 22-12-2026, 19:00 (Europe/Madrid)',carp='mar 22-12 19h',lista=SURV,
  final='El vídeo de la Antigua Roma de la serie «¿Sobrevivirías…?» (ya público; buscarlo por tema, el título puede variar) + botón Suscribirse',
  short='Short 07 «Vikingos» (mar 22-12, 13:00 YouTube / 20:00 Instagram), el mismo día, 6 h antes del largo.',
  fijado='¿Vikingo o romano? ⚔️ ¿En cuál de los dos durarías más un día? 👇',
  fuentes=['Horned_helmet','Hákarl','Holmgang','Thing_(assembly)',"L'Anse_aux_Meadows"],
  cambio='CAMBIO 20-12 (decisión de Muse + PUERTA DE CALIDAD de Christian): título A NUEVO con la fórmula de amenaza; el título anterior pasa a B. Miniaturas rehechas con la puerta de calidad (máx. 3 palabras, A y B con escena distinta, el texto completa al título sin repetirlo): A = «¿TE LO COMES?», B = «INVENTO DE ÓPERA». Usa SOLO v6_miniatura_A_20-12b.jpg y v6_miniatura_B_20-12b.jpg (cualquier otro JPG de esta carpeta es antiguo).',
  suf='_20-12b'),
 '07':dict(n=3,corto='Piratas',fecha='Sábado 26-12-2026, 19:00 (Europe/Madrid)',carp='sáb 26-12 19h',lista=SURV,
  final='El vídeo largo de los vikingos (público desde el 22-12; su título será «Con los vikingos NO durarías ni un día (¿o sí?) ⚔️» o «El casco con cuernos NUNCA EXISTIÓ…», según gane la prueba) + botón Suscribirse',
  short='Short 08 «Piratas» (jue 24-12, 13:00 YouTube / 20:00 Instagram). Vertical V4 «Tesoros piratas» (dom 27-12), el día después del largo.',
  fijado='¿Pirata o vikingo? 🏴‍☠️⚔️ ¿En qué barco te subirías? 👇',
  fuentes=['Pirate_code','Blackbeard','Anne_Bonny','Mary_Read','Buried_treasure','Walking_the_plank'],
  cambio='CAMBIO 20-12 (decisión de Muse + PUERTA DE CALIDAD de Christian): título A NUEVO con la fórmula de amenaza; el título anterior pasa a B. Miniaturas rehechas con la puerta de calidad (máx. 3 palabras, A y B con escena distinta, el texto completa al título sin repetirlo): A = «¿JUBILACIÓN?», B = «¿Y EL ORO?». Usa SOLO v7_miniatura_A_20-12b.jpg y v7_miniatura_B_20-12b.jpg (cualquier otro JPG de esta carpeta es antiguo).',
  suf='_20-12b'),
 '08':dict(n=4,corto='Prehistoria',fecha='Lunes 28-12-2026, 19:00 (Europe/Madrid)',carp='lun 28-12 19h',lista=SURV,
  final='El vídeo largo de los piratas (público desde el 26-12; su título será «Si fueras pirata, NO llegarías a viejo 🏴‍☠️» o «Los piratas NO enterraban tesoros…», según gane la prueba) + botón Suscribirse',
  short='Short 09 «Dinosaurios» (lun 28-12, 13:00 YouTube / 20:00 Instagram), el mismo día. Vertical V5 «Cavernícolas» (mar 29-12), el día después del largo.',
  fijado='¿Cazar un mamut 🦣 o comerte el tuétano crudo? Solo puedes elegir uno 👇',
  fuentes=['Cave_of_Altamira','Spear-thrower','Neanderthal','Origin_of_the_domestic_dog','Last_Glacial_Maximum'],
  cambio='CAMBIO 20-12 (decisión de Muse + PUERTA DE CALIDAD de Christian): título A NUEVO con la fórmula de amenaza; el título anterior pasa a B. Miniaturas rehechas con la puerta de calidad (máx. 3 palabras, A y B con escena distinta, el texto completa al título sin repetirlo): A = «SIN CALEFACCIÓN», B = «¿ENTONCES DÓNDE?». Usa SOLO v8_miniatura_A_20-12b.jpg y v8_miniatura_B_20-12b.jpg (cualquier otro JPG de esta carpeta es antiguo).',
  suf='_20-12b'),
 '09':dict(n=5,corto='7 días sin dormir',fecha='Miércoles 30-12-2026, 19:00 (Europe/Madrid)',carp='mié 30-12 19h',
  lista='«Retos de Jager» (nueva; créala con este vídeo)',
  final='El vídeo largo de la Prehistoria (público desde el 28-12; su título será «En la Prehistoria NO aguantarías ni un invierno (¿o sí?) 🦣» o «Los cavernícolas NO vivían en cuevas…», según gane la prueba) + botón Suscribirse',
  short='Vertical V7 «Peter Tripp sin dormir» (jue 31-12), el día después del largo. Short 10 «Sin dormir» (vie 01-01) lo vuelve a anunciar.',
  fijado='¿Qué aguantarías más: 3 días sin dormir 😵 o 3 días sin móvil 📵? 👇',
  fuentes=['Peter_Tripp','Sleep_deprivation','Microsleep'],
  cambio='CAMBIO 20-12 (decisión de Muse + PUERTA DE CALIDAD de Christian): título A NUEVO con la fórmula de amenaza; el título anterior pasa a B. Miniaturas rehechas con la puerta de calidad (máx. 3 palabras, A y B con escena distinta, el texto completa al título sin repetirlo): A = «72 HORAS», B = «VEÍA COSAS». Usa SOLO v9_miniatura_A_20-12b.jpg y v9_miniatura_B_20-12b.jpg (cualquier otro JPG de esta carpeta es antiguo).',
  suf='_20-12b'),
 '10':dict(n=6,corto='Trabajos asquerosos',fecha='Sábado 02-01-2027, 19:00 (Europe/Madrid)',carp='sáb 02-01 19h',
  lista='«Los 10 más… de la historia» (nueva; créala con este vídeo)',
  final='El vídeo de la Edad Media de la serie «¿Sobrevivirías…?» (ya público; buscarlo por tema, el título puede variar) + botón Suscribirse',
  short='Vertical V6 «Roma lavaba con pis» (mié 30-12), como avance con la fecha de estreno.',
  fijado='¿Qué trabajo harías por 1.000 € al día: limpiar el retrete del rey 🚽 o pisar pis en Roma 🧺? 👇',
  fuentes=['Gong_farmer','Groom_of_the_Stool','Tosher','Burke_and_Hare_murders','Fulling'],
  cambio='CAMBIO 20-12 (decisión de Muse + PUERTA DE CALIDAD de Christian): título A NUEVO con la fórmula de amenaza; el título anterior pasa a B. Miniaturas rehechas con la puerta de calidad (máx. 3 palabras, A y B con escena distinta, el texto completa al título sin repetirlo): A = «POZO NEGRO», B = «CON PIS». Usa SOLO v10_miniatura_A_20-12b.jpg y v10_miniatura_B_20-12b.jpg (cualquier otro JPG de esta carpeta es antiguo).',
  suf='_20-12b'),
 '11':dict(n=7,corto='Titanic',fecha='Martes 05-01-2027, 19:00 (Europe/Madrid)',carp='mar 05-01 19h',lista=SURV,
  final='El vídeo largo de los piratas (público desde el 26-12; su título será «Si fueras pirata, NO llegarías a viejo 🏴‍☠️» o «Los piratas NO enterraban tesoros…», según gane la prueba) + botón Suscribirse',
  short='Vertical V2 «Titanic: 2 bañeras» (vie 25-12), como avance con la fecha de estreno.',
  fijado='¿Primera clase en el Titanic 🛳️ o tercera en el Carpathia? Elige billete 👇',
  fuentes=['RMS_Titanic','Lifeboats_of_the_Titanic','SS_Californian','RMS_Carpathia','Violet_Jessop'],
  cambio='CAMBIO 20-12 (decisión de Muse + PUERTA DE CALIDAD de Christian): título A NUEVO con la fórmula de amenaza; el título anterior pasa a B. Miniaturas rehechas con la puerta de calidad (máx. 3 palabras, A y B con escena distinta, el texto completa al título sin repetirlo): A = «TERCERA CLASE», B = «¿SOBREVIVES?». Usa SOLO v11_miniatura_A_20-12b.jpg y v11_miniatura_B_20-12b.jpg (cualquier otro JPG de esta carpeta es antiguo).',
  suf='_20-12b'),
 '12':dict(n=8,corto='Modas peligrosas',fecha='Viernes 08-01-2027, 19:00 (Europe/Madrid)',carp='vie 08-01 19h',
  lista='«Los 10 más… de la historia»',
  final='El vídeo largo de los trabajos asquerosos (público desde el 02-01; su título será «NO aguantarías ni 1 hora en estos 10 trabajos ASQUEROSOS de la historia» o «Los 10 trabajos más ASQUEROSOS de la historia…», según gane la prueba) + botón Suscribirse',
  short='Vertical V3 «Cremas con radio» (sáb 26-12), como avance con la fecha de estreno.',
  fijado='¿Qué llevarías un día entero: corsé 🩱 o peinado con barco ⛵? 👇',
  fuentes=['Radium_Girls','Shoe-fitting_fluoroscope',"Scheele's_green",'Crinoline','Poulaine','Erethism'],
  cambio='CAMBIO 20-12 (decisión de Muse + PUERTA DE CALIDAD de Christian): título A NUEVO con la fórmula de amenaza; el título anterior pasa a B. Miniaturas rehechas con la puerta de calidad (máx. 3 palabras, A y B con escena distinta, el texto completa al título sin repetirlo): A = «CREMA DE RADIO», B = «UN BARCO». Usa SOLO v12_miniatura_A_20-12b.jpg y v12_miniatura_B_20-12b.jpg (cualquier otro JPG de esta carpeta es antiguo).',
  suf='_20-12b'),
}
CANAL='Jager Stickman · @JagerStickman (YouTube)'
for k,d in V.items():
    md=open(f'{G}/video{k}_youtube.md').read()
    tA=re.search(r'\*\*Título:\*\* (.+)',md).group(1).strip()
    tB=re.findall(r'\*\*Título:\*\* (.+)',md)[1].strip()
    desc=md.split('## Descripción')[1].split('\n## ')[0].strip()
    lines=desc.split('\n'); tags_line=[l for l in lines if l.startswith('#')]
    body='\n'.join(l for l in lines if not l.startswith('#')).strip()
    src='Fuentes:\n'+'\n'.join(W+f for f in d['fuentes'])
    hashtags=tags_line[-1] if tags_line else '#curiosidades #historia #jagerstickman'
    if '#jagerstickman' not in hashtags: hashtags+=' #jagerstickman'
    descripcion=f"{body}\n\n🔔 Suscríbete para el siguiente capítulo.\n\n{src}\n\n{hashtags}"
    et=md.split('## Etiquetas')[1].split('\n## ')[0].strip()
    if 'jager stickman' not in et: et=et.replace(', jager',', jager stickman') if et.endswith('jager') else et+', jager stickman'
    dur=re.search(r'Duración: ([0-9:]+)',md); dur=dur.group(1) if dur else ''
    num=int(k)
    name=f"{d['n']} · {d['corto']} · {d['carp']}"
    txt=f"""FICHA DE PUBLICACIÓN · YOUTUBE (VÍDEO LARGO)
Carpeta: {name}
{ESTADO02 if k=='02' else (ESTADO if k!='03' else '')}
CANAL: {CANAL}
FECHA Y HORA: {d['fecha']}. Programado, nunca público al momento.
ARCHIVO DE VÍDEO: ya subido como BORRADOR en YouTube Studio («video{k}»). No se vuelve a subir.{(' Duración: '+dur+'.') if dur else ''}
MINIATURAS (Probar y comparar): v{num}_miniatura_A{d.get('suf','')}.jpg y v{num}_miniatura_B{d.get('suf','')}.jpg (en esta carpeta). Asignadas expresamente a este vídeo (aprobadas).
{('*** '+d['cambio']+' ***'+chr(10)) if d.get('cambio') else ''}
TÍTULO (exacto):
{tA}

TÍTULO B (solo si Studio deja probar títulos en «Probar y comparar»; si no, ignorar):
{tB}

DESCRIPCIÓN (exacta, copiar entera):
{descripcion}

ETIQUETAS (exactas):
{et}

LISTA DE REPRODUCCIÓN: {d['lista']}
CONTENIDO ALTERADO O SINTÉTICO / USO DE IA: Sí (voz generada con IA; animación hecha por ordenador)
AUDIENCIA: No, no es contenido creado para niños
IDIOMA DEL VÍDEO Y DEL TÍTULO: Español (España)
CATEGORÍA: Educación
PANTALLA FINAL: {d['final']}
TARJETA en el 50 %: mismo vídeo que la pantalla final.

COMENTARIO FIJADO (publicar y fijar a los 10 minutos de hacerse público):
{d['fijado']}

SHORT QUE LO ANUNCIA: {d['short']}

ENGANCHE (PROTOCOLO_ENGANCHE):
- Gancho en los primeros 30 s: ya está en el montaje (cifra/dato imposible desde el segundo 0, sin bienvenida).
- Mejora aplicada respecto a la anterior: título con negación o cifra en los primeros 55 caracteres, miniatura de 2-5 palabras y comentario fijado de dos bandos (según métricas del Short «Gato»).
- Pendiente para los próximos largos (este ya está montado): la petición de suscripción va al final; en los siguientes irá después del 1:30, unida a un bucle abierto.
"""
    open(f"{OUT}/video{k}_ficha.txt",'w').write(txt)
    for ab in 'AB':
        subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f'{S}/v{num}_miniatura_{ab}.png','-q:v','3',f'{OUT}/v{num}_miniatura_{ab}.jpg'],check=True)
    print(k, name, len(tA))
