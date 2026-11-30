# Jager · biblia del personaje

Jager es el narrador del canal: un stickman animado 100 % por código (cairo + ffmpeg), sin generación de imágenes ni clips. Siempre se dibuja con el mismo rig, así que es idéntico en todos los vídeos.

![Hoja de personaje](salida/jager_hoja_personaje.png)

## Identidad fija (no cambiar)
| Rasgo | Valor |
|---|---|
| Cabeza | círculo blanco, contorno negro, radio 40 |
| Pelo | castaño `#3D291A` peinado hacia atrás con mechas rubias `#FAD161`, sin moño |
| Camiseta | de fútbol negra, cuello en pico y ribetes blancos, escudo genérico y 69 pequeño delante |
| Espalda | «NATOS Y WAOR» en arco y dorsal **69** |
| Pantalón | corto negro a juego con la camiseta (equipación), perneras separadas, bajo y franja lateral blancos, cinturilla verde-roja-verde |
| Calcetines | blancos altos con canalé gris |
| Zapatillas | bota alta blanca, roja y negra |
| Cuerpo | trazo negro redondeado de 9 px (escala 1); los brazos llevan un borde gris donde cruzan la camiseta |
| Vistas | de frente, perfil izquierdo/derecho y de espaldas (`facing` 0, -1, 1, 2) |
| Fondo estándar | papel cálido `#F5F0E6` con viñeta suave |

Las marcas solo se evocan por estilo (cinturilla tipo Gucci, zapatillas tipo Jordan 1, calcetines tipo Nike) **sin logotipos**, para evitar reclamaciones de marca y la desmonetización del canal.

## Estructura
- `jager/rig.py`: esqueleto, expresiones y dibujo.
- `jager/poses.py`: 41 poses (ver `salida/jager_poses.png`), cinemática inversa `ik()` para llevar la mano a cualquier punto, y acciones animadas: `walk`/`run` con pie de apoyo plantado (usar con `walk_offset()`: el pie no patina), `jump`, `clap`, `dance`, `laugh`, `gesticulate` (alterna gestos mientras narra), parpadeo y respiración.
- `jager/fisica.py`: `Animador`, la física secundaria que se aplica a cada fotograma: muelles por articulación (el antebrazo y la cabeza llegan tarde y se asientan), moño y camiseta que reaccionan a la aceleración, estirar/aplastar en saltos, micro-movimiento, parpadeo irregular y miradas sacádicas.
- `jager/fondos.py`: decorados animados por código (Boston 1659 nevado, Islandia con aurora y el Gato de Navidad, escenario con telón, mapa Myra→Bari con barco, cripta con velas, móvil con «filtro» y su versión real, plató con focos y turbiómetro, calendario).
- `jager/extras.py`: personajes secundarios con el mismo esqueleto y poses (puritano, marineros, Papá Noel, esqueleto).
- `jager/fx.py`: cámara (zoom, paneo, temblor), partículas (nieve, estrellas, polvo), rótulos animados (sellos, etiquetas, textos con rebote), monedas, grietas, focos y transiciones (barrido con desenfoque, zoom, destello, glitch).
- `jager/audio.py`: efectos de sonido y música sintetizados por código (sin derechos de autor) y mezcla con la voz, con atenuación automática de la música mientras habla.
- `jager/voz.py`: sincronía labial a partir del audio de ElevenLabs.
- `jager/props.py`: objetos con los que interactúa (hueso, rotulador, mando, monedas, palanca, muñeco de nieve, columna, zarpa, chispas, ondas de toque).
- Interacción (en `jager/poses.py`): `reach()` lleva la mano de cualquier personaje a un punto exacto de la escena (también con un objeto en la mano), y `Trayecto` lo hace caminar entre posiciones con los pies plantados. El `Animador` acepta articulaciones exactas para los contactos.
- `tools/gancho_v3.py`: gancho del vídeo 1 con interacción total (Jager paga la multa en mano, se esconde del gato, choca la mano con Papá Noel, empuja el barco, pilla a los marineros, toca y golpea el móvil, baja la palanca, empuja el turbiómetro y rodea el 25 con rotulador).
- `tools/gancho_v2.py`: el gancho del vídeo 1 montado con escenas, cámara, transiciones y sonido.
- `jager/anim.py`: interpolación con suavizado, `Timeline`, `VideoWriter` (a MP4 H.264, con audio opcional), fondo y texto.
- `tools/hoja_personaje.py`: genera las hojas de personaje, expresiones y poses.
- `tools/prueba_animacion.py`: clip de prueba de 26 s.

## Expresiones y manos
23 expresiones (ver `salida/jager_expresiones.png`) más `hablando`, cuya boca se sincroniza con la voz de ElevenLabs. Manos: `bola`, `abierta`, `dedo`, `pulgar`, `paz`, `puno`. Las manos que tocan la cara se dibujan delante de la cabeza.

## Uso rápido
```python
from jager import Animador, Pose, pose, draw_jager, walk
p = pose("saludo", Pose(x=960, ground=880, scale=1.8))
draw_jager(ctx, p)   # ctx = cairo.Context

# En vídeo, pasa siempre la pose por el Animador para que no sea robótico:
anim = Animador()
p = anim.step(pose_objetivo, dt=1/30)
```

Requisitos: `pip install pycairo` y `ffmpeg`.
