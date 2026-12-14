// ============================================================
//  CONFIGURACIÓN DEL REGALO
//  Aquí se cambian todos los textos, fotos, fechas y preguntas.
//  (Ahora mismo tiene contenido de PRUEBA)
// ============================================================

export const CONFIG = {
  // Nombre o apodo de ella
  herName: "Ainara",

  // Música de fondo (pon el archivo en /media y escribe la ruta, p.ej. "media/cancion.mp3")
  music: null,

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
      img: "media/fotos/fiesta-neon.jpg",
      date: "Capítulo 3",
      title: "Til death do us party",
      text: "Diez años de fiestas, risas y Jägers 🦌. Y fíjate en el cartel de detrás... igual era una señal 😉",
    },
    {
      img: "media/fotos/beso-playa.jpg",
      date: "Capítulo 4",
      title: "Lo que somos hoy",
      text: "Esa sonrisa es mi cosa favorita del mundo. Diez años después sigo queriendo ser el que te la saque cada día.",
    },
  ],

  // Fotos para la galaxia de recuerdos
  galaxy: [
    "media/fotos/marbella.jpg",
    "media/fotos/banera-mar.jpg",
    "media/fotos/fiesta-neon.jpg",
    "media/fotos/banera-espuma.jpg",
    "media/fotos/pareja-blanco.jpg",
    "media/fotos/beso-playa.jpg",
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
    "No sé muy bien cómo empezar esto, así que lo diré sin rodeos:",
    "eres lo mejor que me ha pasado.",
    "Gracias por cada risa, cada abrazo y cada día a tu lado.",
    "Y esto... esto es solo el principio.",
  ],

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

  // ---------- Búsqueda del tesoro (regalos físicos escondidos) ----------
  // Cada pista lleva a un regalo. Junto a cada regalo puedes dejar una notita con una palabra clave:
  //   code: "palabra"  -> tendrá que escribirla para desbloquear la siguiente pista (más misterioso)
  //   code: null       -> le sale un botón "¡Lo encontré!"
  hunt: {
    intro: "He escondido algo para ti en casa. Sigue las pistas... si te atreves 🕵️‍♀️",
    clues: [
      {
        clue: "PISTA DE PRUEBA 1: Donde duermen tus sueños y descansan tus pies, busca debajo y lo verás después 👀",
        code: null,
        found: "¡Bien! Has encontrado el primer regalo 👗",
      },
      {
        clue: "PISTA DE PRUEBA 2: Me miras cada mañana y nunca te digo nada, aunque sé que eres la más guapa 🪞",
        code: null,
        found: "¡Segundo regalo encontrado! Huele que alimenta... 💐",
      },
      {
        clue: "PISTA DE PRUEBA 3: Donde el frío guarda lo que más te gusta beber... 🦌",
        code: null,
        found: "¡Lo tienes todo! 🎉",
      },
    ],
    end: "Misión cumplida, detective 🕵️‍♀️❤️ Pero esto no acaba aquí... sigue bajando.",
  },
};
