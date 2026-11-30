# Jager · biblia del personaje

Jager es el narrador del canal: un stickman animado 100 % por código (cairo + ffmpeg), sin generación de imágenes ni clips. Siempre se dibuja con el mismo rig, así que es idéntico en todos los vídeos.

![Hoja de personaje](salida/jager_hoja_personaje.png)

## Identidad fija (no cambiar)
| Rasgo | Valor |
|---|---|
| Cabeza | círculo blanco, contorno negro, radio 40 |
| Cuerpo | trazo negro redondeado de 9 px (escala 1), manos en bola |
| Sombrero | tirolés verde `#2E6B3D`, cinta marrón, ala con puntas levantadas |
| Pluma | roja `#D9352B`, siempre en el lado derecho del sombrero |
| Ojos | óvalos negros con brillo blanco; arcos `^ ^` cuando está feliz |
| Fondo estándar | papel cálido `#F5F0E6` con viñeta suave |
| Altura | ~340 unidades (escala 1.8 ≈ 610 px en 1080p) |

Los accesorios de temporada (gorro navideño, bufanda, etc.) se añaden encima del rig, pero el sombrero verde con pluma es la seña de identidad.

## Estructura
- `jager/rig.py`: esqueleto, expresiones y dibujo.
- `jager/poses.py`: poses (`saludo`, `senalar`, `senalar_arriba`, `pensando`, `sorpresa`, `encogerse`, `presentar`, `jarras`, `miedo`, `triste`, `celebrar`), ciclo de andar, parpadeo, respiración y boca para hablar.
- `jager/anim.py`: interpolación con suavizado, `Timeline`, `VideoWriter` (a MP4 H.264, con audio opcional), fondo y texto.
- `tools/hoja_personaje.py`: genera la hoja de personaje.
- `tools/prueba_animacion.py`: clip de prueba de 13 s.

## Expresiones
`neutral`, `feliz`, `sorprendido`, `enfadado`, `triste`, `pensativo`, `asustado`, `picaro`, `hablando` (boca controlada por `mouth_open`, que luego se sincroniza con la voz de ElevenLabs).

## Uso rápido
```python
from jager import Pose, pose, draw_jager, walk
p = pose("saludo", Pose(x=960, ground=880, scale=1.8))
draw_jager(ctx, p)   # ctx = cairo.Context
```

Requisitos: `pip install pycairo` y `ffmpeg`.
