# ESTILO de miniaturas · Jager Stickman (D-ESTUDIO-044, 23-12-2026)

Origen: top 10 de la YouTube Data API (castellano, últimos 12 meses, animación explicativa, 4-20 min) y BÚHO SABIO en Navidad (6-22 M). Las miniaturas las vio y describió Muse; aquí no se pueden abrir.
Normas de Christian (23-12):
- «No convierten; hay que hacer miniaturas que conviertan junto al título».
- Jager solo si ayuda, porque el público aún no lo conoce.
- Clickbait permitido si es VERDAD y se paga antes de 0:30 (D-045).

## Lo que tienen en común las que ganan
1. **Protagonista CONOCIDO o reconocible** (dinosaurios, Zootopia, Bluey, el Krampus, el Grinch). Ocupa el 70-100 % del cuadro, con la cara y una emoción clara (sorpresa, miedo).
2. **Un elemento SEÑALADO**: círculo rojo, verde o amarillo, o una flecha gruesa, sobre un detalle pequeño. Eso crea la intriga de «¿qué es eso?».
3. **Texto, como mucho 2-3 palabras**: una pregunta corta («¿QUIÉN ES ÉL?», «¿QUIÉN LA MATÓ?») o una cifra grande («30»). Blanco o amarillo con contorno negro grueso. A veces sin texto.
4. **Mucho contraste**: fondo oscuro con figura iluminada, o colores saturados. Un marco amarillo funciona en el nicho de miedo y Navidad (BÚHO SABIO).
5. **Estilo**: 2D plano y saturado, 3D con brillo, o foto oscura «captada por cámara» con grano.
6. Los títulos que ganan siguen el molde **CIFRA + tema reconocible + gancho** («que no sabías», «ocultos», «explicado»). La miniatura NO repite el título: lo completa.

## Plantillas que usamos
- **A · CARA**: la criatura o el objeto del vídeo a toda pantalla, con ojos que brillan, más 2-3 palabras de choque.
  Ejemplo: v2_miniatura_A2 (Perchta, «TE ABRE LA TRIPA»). Script: tools/miniatura2_A_perchta.py
- **C · CÁMARA** (BÚHO SABIO): escena 3D real (three.js) de noche, con la figura PEQUEÑA, círculo rojo, marco amarillo, grano y tono frío; sin texto o con «¿QUÉ ES ESO?».
  Ejemplo: v2_miniatura_C / _C_texto. Script: tools/miniatura2_C_camara.py + tools/miniatura2_C_escena.html
- **B · 3D ROTULADA**: escena 3D con el rótulo extruido (alternativa).
  Ejemplo: v2_miniatura_B3D. Script: tools/miniatura2_3d.py

## Reglas de trabajo
- Cada largo lleva 3 miniaturas; 2 van al A/B, siempre juzgadas JUNTO al título en una maqueta del feed.
- Sin Jager, salvo que su reacción sea el gancho.
- Todo lo que se ve o se pregunta sale en el vídeo y es verdad. La promesa se paga antes de 0:30.
- Todo es animación o render propio; nada de banco de imágenes (D-046).
