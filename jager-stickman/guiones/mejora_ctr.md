# Mejora de CTR (clics en la miniatura)

## Diagnóstico del vídeo 4 (2–4 dic)
- 4,4 K impresiones (87,5 % desde «Vídeos sugeridos»): YouTube SÍ lo está enseñando.
- CTR 0,8 % → muy bajo (objetivo canal pequeño: 3–6 %). Falla la miniatura + título.
- Duración media 1:54 de 8:58 (21 %).

## Por qué falló la miniatura «TU CAMA»
En «Sugeridos» la miniatura mide ~168 px de ancho: escena marrón y oscura, Jager pequeño y verde, demasiados detalles (paja, cacas, moscas, flecha). A ese tamaño no se lee nada.

## Reglas nuevas (todas las miniaturas a partir de ahora)
1. Cara de Jager ENORME (≥ 40 % de la imagen) con emoción exagerada: ojos como platos, boca abierta.
2. UN solo objeto protagonista, grande y reconocible.
3. Fondo de color vivo y liso (amarillo, naranja, azul, verde, rosa) con rayos: contrasta con el resto de miniaturas.
4. Máximo 3–4 palabras, enormes, que NO repiten el título y crean una pregunta.
5. Comprobar siempre a 168 px de ancho antes de subir.
6. Subir 2–3 versiones a «Probar y comparar».

## Títulos: cortos, con la curiosidad al principio
| Vídeo | Título nuevo | Miniatura A | Miniatura B |
|---|---|---|---|
| 5 · Roma (HOY 18:00) | Los romanos se limpiaban con ESTO (y era de todos) | `v5_mini_A.png` (¿TE LIMPIABAS CON ESTO?) | `v5_mini_B.png` (COMPARTIDA) |
| 4 · Edad Media (cambiar ya) | En la Edad Media DORMÍAS con la vaca (y era lo normal) | `v4_mini_A.png` (DORMÍAS CON ELLA) | `v4_mini_B.png` (LO JUZGARON) |

Se pueden cambiar título y miniatura en cualquier momento sin perder visitas: YouTube vuelve a probar el vídeo con la nueva.

## Retención (los primeros 30 s)
- Los vídeos 6+ ya empiezan con el dato más fuerte; desde el 15 con humor cada 8–10 s (ver guia_humor_retencion.md).
- Añadir a la descripción y a la pantalla final el siguiente capítulo para encadenar visitas.

## Actualización 5 dic: el vídeo 5 también se queda en 0,4 % (819 impresiones)
Dos vídeos seguidos < 1 % → no es una miniatura concreta, es el formato (muñeco sonriente + fondo plano parece infantil/meme
al lado de los canales grandes de historia). Probamos 3 formatos distintos a la vez con «Probar y comparar»:
- F1 `v5_F1_peligro.png` — escena de peligro congelada (llamarada en la letrina), casi sin texto.
- F2 `v5_F2_comparacion.png` — HOY vs ROMA en pantalla partida verde/rojo.
- F3 `v5_F3_primerplano.png` — primerísimo plano de la cara + objeto + flecha roja, fondo oscuro.
Dejar la prueba ~3-4 días (o ~2.000 impresiones) sin tocar nada. El formato ganador se aplica a todos los vídeos siguientes.

## Actualización 9 dic: nuevo estilo con fondo ilustrado por IA
Fondo detallado (ElevenLabs, gpt-image-2.5-sunburst, ~186 créditos/imagen) + Jager enorme con contorno blanco + 2 líneas de texto.
Script: `tools/miniatura_ia.py fondo.png salida.png "LÍNEA 1" "LÍNEA 2" [pose] [expr] [lado] [x,y,r círculo]`.
- v4 `v4_mini_IA.png` (TU CAMA / CON LA VACA) · v5 `v5_mini_IA.png` (LA ESPONJA / ERA DE TODOS)
- v1 `v1_mini_IA.png` (NO NACIÓ / EL 25) · v6 `v6_mini_IA.png` (NUNCA / EXISTIÓ)
