// ============================================================
//  CONFIGURACIÓN DEL REGALO
//  Aquí se cambian todos los textos, fotos, fechas y preguntas.
//  (Ahora mismo tiene contenido de PRUEBA)
// ============================================================

export const CONFIG = {
  // Nombre o apodo de ella
  herName: "Ainara",

  // Música de fondo (pon el archivo en /media y escribe la ruta, p.ej. "media/cancion.mp3")
  // Baja de volumen sola cuando suena tu mensaje de voz
  music: {
    romantica: "media/musica/romantica.mp3", // intro, historia, contador y galaxia
    juegos: "media/musica/juegos.mp3",       // juego de parejas y test
    misterio: "media/musica/misterio.mp3",   // búsqueda del tesoro
    aventura: "media/musica/aventura.mp3",   // el templo del anillo
    emotiva: "media/musica/emotiva.mp3",     // carta, mensaje de voz y propuesta
  },

  // ---------- Capítulos de vuestra historia (túnel de recuerdos 3D) ----------
  // img: ruta de la foto (p.ej. "media/fotos/primera-cita.jpg"). Si es null se usa una de prueba.
  memories: [
    {
      img: "media/fotos/marbella.jpg",
      date: "Capítulo 1",
      title: "Contigo, a cualquier parte",
      text: "Da igual el sitio: Marbella, la playa de al lado o el sofá de casa. Si estás tú, ese es mi lugar favorito del mundo.",
    },
    {
      img: "media/fotos/pareja-blanco.jpg",
      date: "Capítulo 2",
      title: "Sol, mar y tú",
      text: "Tú y yo somos de playa (aunque tú lo sabes mejor que nadie 😏). Cada verano a tu lado es mejor que el anterior.",
    },
    {
      img: "media/fotos/atardecer.jpg",
      date: "Capítulo 3",
      title: "Mi atardecer favorito",
      text: "Puedo ver mil atardeceres, pero el mejor siempre es el que tengo al lado. Y ese brazo por encima... es mi sitio.",
    },
    {
      img: "media/fotos/fiesta-neon.jpg",
      date: "Capítulo 4",
      title: "Til death do us party",
      text: "Diez años de fiestas, risas y Jägers 🦌. Y fíjate en el cartel de detrás... igual era una señal 😉",
    },
    {
      img: "media/fotos/elegantes.jpg",
      date: "Capítulo 5",
      title: "Tú y yo contra el mundo",
      text: "El mejor equipo, la mejor pareja, la mejor socia del crimen. Contigo me siento capaz de todo.",
    },
    {
      img: "media/fotos/beso-playa.jpg",
      date: "Capítulo 6",
      title: "Lo que somos hoy",
      text: "Esa sonrisa es mi cosa favorita del mundo. Diez años después sigo queriendo ser el que te la saque cada día.",
    },
  ],

  // Fotos para la galaxia de recuerdos
  galaxy: [
    "media/fotos/marbella.jpg",
    "media/fotos/coche.jpg",
    "media/fotos/banera-mar.jpg",
    "media/fotos/tunel.jpg",
    "media/fotos/fiesta-neon.jpg",
    "media/fotos/puerto-noche.jpg",
    "media/fotos/banera-espuma.jpg",
    "media/fotos/selfie-rojo.jpg",
    "media/fotos/pareja-blanco.jpg",
    "media/fotos/atardecer.jpg",
    "media/fotos/beso-playa.jpg",
    "media/fotos/elegantes.jpg",
  ],

  // ---------- Mini juego de parejas (memory) ----------
  // Si pones fotos, se usan en las cartas; si no, emojis.
  memoryCards: [
    "media/mini/marbella.jpg",
    "media/mini/fiesta-neon.jpg",
    "media/mini/pareja-blanco.jpg",
    "media/mini/banera-espuma.jpg",
    "media/mini/banera-mar.jpg",
    "media/mini/beso-playa.jpg",
  ],
  memoryPrize: {
    title: "¡Has ganado! 🎉",
    text: "Vale por una cena sorpresa elegida por mí 🍝🕯️",
  },

  // ---------- Test: ¿Cuánto me conoces? ----------
  // correct: índice de la respuesta correcta (empezando en 0)
  // wrong: mensaje en broma si falla
  quiz: [
    {
      q: "¿Qué parte de tu cuerpo me gusta más?",
      options: ["Culo 🍑", "Tetas 🍒", "Cara 😇", "Dedos 🖐️"],
      correct: 0,
      wrong: "¿¿Cómo que no?? Con lo que te lo miro... 🍑👀",
    },
    {
      q: "¿Soy más de playa o de montaña?",
      options: ["Playa 🏖️", "Montaña ⛰️", "Sofá 🛋️"],
      correct: 0,
      wrong: "¡Playa! Sol, arena y tú en bikini. No hay más que hablar 🏖️☀️",
    },
    {
      q: "¿Cuál es mi bebida favorita?",
      options: ["Jäger 🦌", "Cerveza 🍺", "Ron 🥃"],
      correct: 0,
      wrong: "¡JÄGER! Me ofendes. El ciervo y yo estamos muy decepcionados 🦌💔",
    },
    {
      q: "¿Cuánto te quiero?",
      options: ["Mucho", "Muchísimo", "Hasta el infinito", "Más que al Jäger"],
      correct: 3,
      wrong: "Casi... pero no. Es MÁS que al Jäger, que ya es decir 🦌❤️",
    },
  ],
  quizPerfect: {
    title: "¡Pleno! 😱",
    text: "Lo has acertado TODO... así que ya sabes lo que toca: nos casamos 💍<br><br><b>Pero antes... hazme papá</b> 👶😂",
  },
  quizNotPerfect: "Has acertado {score} de {total}. Nada de boda hasta que saques un 10 😌 ¡Inténtalo otra vez!",

  // ---------- Carta final ----------
  letter: [
    "Ainara:",
    "Diez años. Se dice rápido, pero han sido miles de días contigo y no cambiaría ni uno solo.",
    "Gracias por aguantar mis tonterías, por reírte de mis chistes malos y por estar siempre, en lo bueno y en lo no tan bueno.",
    "Contigo he aprendido que el mejor plan no depende del sitio: una playa, una fiesta o una bañera llena de espuma... si estás tú, es perfecto.",
    "Eres mi compañera, mi mejor amiga y mi casa.",
    "Y todo lo que está por venir, quiero vivirlo contigo.",
    "Te quiero. Hoy, mañana y siempre.",
    "— Tu chico ❤️",
  ],

  // ---------- Tu mensaje de voz ----------
  // Sube el audio a la carpeta media/ y pon aquí la ruta, p.ej. "media/audio-te-quiero.m4a"
  voice: {
    src: "media/voz/mensaje.mp3",
    after: "Te quiero, Ainara ❤️",
  },

  // ---------- La propuesta (sorpresa definitiva) ----------
  proposal: {
    steps: [
      {
        pre: "Ainara,",
        question: "¿Quieres casarte conmigo?",
        emoji: "💍",
        yes: "¡SÍ! ❤️",
        no: "No",
      },
      {
        pre: "¡Lo sabía! 😏",
        question: "Pero frena, frena...",
        emoji: "🛑",
        text: "Esto era solo para saber tu respuesta 🤭<br>El anillo de verdad... ya llegará.<br><b>O no. No te emociones</b> 😂",
        yes: "¿¿Cómo que «o no»?? 😤",
        confetti: false,
      },
      {
        pre: "Vaaale...",
        question: "Si lo quieres... ¡gánatelo!",
        emoji: "🗺️",
        text: "El anillo ha huido a lo más profundo de un templo antiguo lleno de trampas.<br>Solo las más valientes salen con él... 🔥",
        yes: "¡Voy a por él! 🔥",
        ring: false,          // el anillo 3D se escapa
        action: "temple",     // abre el mini juego del templo
        confetti: false,
      },
      {
        pre: "¡Lo has conseguido!",
        question: "¡Te lo has ganado!",
        emoji: "💍",
        text: "<b>Pronto sucederá...</b> 😏",
        yes: "¡Más te vale! 😤❤️",
        ring: true,           // el anillo vuelve brillando
      },
      {
        pre: "Y ya que estamos...",
        question: "¿Formamos una familia?",
        emoji: "👶",
        yes: "¡Sí! 👶",
        no: "Primero la boda",
      },
    ],
    // Mensajes del botón "No" cuando intenta pulsarlo (se escapa)
    noMessages: ["¿Segura? 🤨", "Piénsalo bien...", "¡Ese botón no funciona! 😏", "Error 404 💔", "Que no, que no 😂", "Venga ya 🙈"],
    final: {
      title: "Ahora en serio...",
      emoji: "💍❤️👶",
      text: "Claro que quiero. Quiero casarme contigo, formar una familia y seguir 10, 20 y 50 años más a tu lado.<br><br>El anillo llegará, te lo prometo. Pero la respuesta ya la tengo, y era la que quería oír.<br><br><b>Te quiero, Ainara.</b> ❤️",
    },
  },

  // ---------- Búsqueda del tesoro (la caja roja con el lazo) ----------
  // code: palabra escrita en la notita de ese sitio (da igual mayúsculas, tildes o espacios)
  // code: null -> botón "¡La encontré!"
  hunt: {
    intro: "He escondido algo para ti en casa 🏠\nCada pista te lleva a una notita con una palabra secreta. Escríbela aquí para desbloquear la siguiente... 🕵️‍♀️",
    clues: [
      {
        // 🧊 Notita 1: dentro del minibar
        clue: "Tengo frío por dentro y botellas chiquititas,\nguardo lo que te gusta para las noches bonitas 🍾\nSi me abres con cuidado, algo encontrarás:\nuna notita secreta... ¡y la palabra tendrás! 🧊",
        code: "jager",
        found: "¡Bien, detective! 🕵️‍♀️<br>Primera pista resuelta... y sin beberte nada, ¿verdad? 🦌",
      },
      {
        // 😴 Notita 2: debajo de la almohada
        clue: "Cada noche me abrazas, me aplastas y me babeas 😂\nescucho tus sueños aunque tú no lo creas.\nLevanta de donde tu cabecita sueles posar,\nla siguiente palabra ahí la vas a encontrar 😴",
        code: "cucharita",
        found: "¡Eso es! 😴❤️<br>Ya casi lo tienes...",
      },
      {
        // 🎁 Final: dentro del armario está la caja roja
        clue: "Guardo tus vestidos, tus bolsos y tacones,\ny siempre me quedo pequeño para tantos montones 👗\nÁbreme despacito, que hoy guardo algo especial:\nuna caja roja con lazo... ¡tu regalo final! 🎁",
        code: null,
        found: "🎁 ¡LA ENCONTRASTE!<br><br>Ábrela... todo lo que hay dentro es para ti ❤️",
      },
    ],
    end: "Misión cumplida, detective 🕵️‍♀️❤️<br>Disfruta de tu regalo... y luego sigue bajando, que esto no ha acabado 😏",
  },
};
