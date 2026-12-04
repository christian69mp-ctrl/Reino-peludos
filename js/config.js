// ============================================================
//  CONFIGURACIÓN DEL REGALO
//  Aquí se cambian todos los textos, fotos, fechas y preguntas.
//  (Ahora mismo tiene contenido de PRUEBA)
// ============================================================

export const CONFIG = {
  // Nombre o apodo de ella
  herName: "Ainara",

  // Fecha en la que empezasteis (para el contador). Formato: AAAA-MM-DDTHH:MM
  startDate: "2022-06-15T21:00",

  // Música de fondo (pon el archivo en /media y escribe la ruta, p.ej. "media/cancion.mp3")
  music: null,

  // ---------- Capítulos de vuestra historia (túnel de recuerdos 3D) ----------
  // img: ruta de la foto (p.ej. "media/fotos/primera-cita.jpg"). Si es null se usa una de prueba.
  memories: [
    {
      img: null,
      date: "Capítulo 1",
      title: "Cómo empezó todo",
      text: "Aquí irá la historia de cómo nos conocimos. Ese momento en el que todo cambió sin que nos diéramos cuenta.",
    },
    {
      img: null,
      date: "Capítulo 2",
      title: "Nuestra primera cita",
      text: "Los nervios, las risas y esa sensación de que podía quedarme hablando contigo para siempre.",
    },
    {
      img: null,
      date: "Capítulo 3",
      title: "Nuestras aventuras",
      text: "Viajes, planes improvisados y mil momentos que guardo como un tesoro.",
    },
    {
      img: null,
      date: "Capítulo 4",
      title: "Lo que somos hoy",
      text: "Un equipo. Mi casa. Mi lugar favorito del mundo eres tú.",
    },
  ],

  // Fotos extra para la galaxia de recuerdos (pueden repetirse las de arriba)
  galaxy: [], // ["media/fotos/1.jpg", "media/fotos/2.jpg", ...]

  // ---------- Mini juego de parejas (memory) ----------
  // Si pones fotos, se usan en las cartas; si no, emojis.
  memoryCards: ["❤️", "🐶", "🍕", "✈️", "🌙", "💍"],
  memoryPrize: {
    title: "¡Has ganado! 🎉",
    text: "Vale por una cena sorpresa elegida por mí 🍝🕯️",
  },

  // ---------- Test: ¿Cuánto me conoces? ----------
  // correct: índice de la respuesta correcta (empezando en 0)
  // wrong: mensaje en broma si falla
  quiz: [
    {
      q: "¿Cuál es mi comida favorita?",
      options: ["Pizza", "Sushi", "Lo que me hagas tú", "Ensalada (jajaja)"],
      correct: 0,
      wrong: "¿¿En serio?? Después de todo este tiempo... 😤🍕",
    },
    {
      q: "¿Qué es lo primero que me fijé de ti?",
      options: ["Tu sonrisa", "Tus ojos", "Tu forma de reír", "Todo a la vez"],
      correct: 3,
      wrong: "Error. Era TODO. Pregunta trampa, lo sé 😏",
    },
    {
      q: "¿Quién se enfada antes?",
      options: ["Yo", "Tú", "Los dos a la vez", "Nadie, somos perfectos"],
      correct: 1,
      wrong: "Mmm... yo no diría eso delante de testigos 👀",
    },
    {
      q: "¿Qué haría yo un domingo perfecto?",
      options: ["Sofá, peli y manta contigo", "Correr una maratón", "Limpiar la casa", "Madrugar"],
      correct: 0,
      wrong: "¿¿Madrugar?? ¿Tú me conoces o no? 😴",
    },
    {
      q: "¿Cuánto te quiero?",
      options: ["Mucho", "Muchísimo", "Hasta el infinito", "Más que a la pizza"],
      correct: 3,
      wrong: "Casi... pero no. Es MÁS que a la pizza, que ya es decir 🍕❤️",
    },
  ],
  quizPerfect: {
    title: "¡10 de 10! 😱",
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
      title: "¡HA DICHO QUE SÍ!",
      emoji: "💍❤️👶",
      text: "10 años a tu lado y lo mejor todavía está por llegar.<br>Te quiero, Ainara. ❤️",
    },
  },
};
