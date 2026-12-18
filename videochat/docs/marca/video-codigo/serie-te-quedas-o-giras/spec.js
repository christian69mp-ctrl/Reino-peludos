// Serie «¿Te quedas o giras?» · Instagram @laruletacaliente · 23–31/12/2026
// Cada beat: d = duración (s). Primer beat = gancho de negación + promesa amarilla (también es la portada).
const N = '<span class="no">NO</span>';
window.SPECS = {
 '1': { ep: 1, beats: [
  { type:'hook', d:2.6, text:`${N} hace falta<br>registrarte`, sub:'y entras en 5 segundos' },
  { type:'text', d:2.4, text:'Sin email.<br>Sin contraseña.', size:120, sub:'Sin descargar nada' },
  { type:'count', d:3.0, title:'Cuenta conmigo…', from:5 },
  { type:'connect', d:3.8, title:'Pulsas <span class="grad">Empezar</span>…', title2:'…y ya hablas con<br><span class="grad">alguien nuevo</span>', flag:'🇨🇴 Colombia' },
  { type:'list', d:3.2, title:'Así de fácil', items:['1️⃣ Entras en la web','2️⃣ Confirmas que tienes +18','3️⃣ Pulsas Empezar'] },
  { type:'end', d:4.2, q:'¿Te quedas<br>o <span class="grad">giras</span>? 👇', next:'Mañana: el chat que habla todos los idiomas', burst:.3 },
 ]},
 '2': { ep: 2, beats: [
  { type:'hook', d:2.6, text:`${N} necesitas<br>hablar inglés`, sub:'el chat se traduce solo' },
  { type:'chat', d:4.4, title:'Te escriben en <span class="grad">italiano</span>…', flag:'🇮🇹 Italia', gap:1.3,
    msgs:[{text:'Ciao! Di dove sei? 😄', tr:'¡Hola! ¿De dónde eres? 😄', from:'del italiano'},{me:true,text:'¡De Valencia! ¿Y tú? 🌶️'},{text:'Roma! Mi piace 🇪🇸', tr:'¡Roma! Me gusta 🇪🇸', from:'del italiano'}] },
  { type:'chat', d:4.0, title:'…o en <span class="grad">francés</span>', flag:'🇫🇷 Francia', gap:1.2, bg:'radial-gradient(circle at 30% 30%,#2a4a6e,#101a28 70%)', c1:'radial-gradient(circle at 40% 35%,#9ad0ff,#4c8fc7)', c2:'radial-gradient(circle at 50% 30%,#c9a7ff,#7b4cc7)',
    msgs:[{text:'Salut ! Tu joues ? 🎲', tr:'¡Hola! ¿Juegas? 🎲', from:'del francés'},{me:true,text:'¡Claro! ¿Verdad o reto? 😏'}] },
  { type:'text', d:2.6, text:'Tú escribes en<br><span class="grad">español</span>', size:110, sub:'y cada uno lo lee en su idioma 🌍' },
  { type:'end', d:4.2, q:'¿Con quién te<br>quedarías? 🇮🇹 o 🇫🇷', next:'Mañana: lo que nadie ve de ti', burst:.3 },
 ]},
 '3': { ep: 3, beats: [
  { type:'hook', d:2.6, text:`Quien te ve<br>${N} sabe tu IP`, sub:'la llamada pasa por nuestro servidor' },
  { type:'shield', d:4.6, title:'Lo que te <span class="grad">protege</span>', items:['🔒 Tu IP, oculta para el otro','🚩 Denunciar con 1 toque','👀 Denuncias revisadas por personas'] },
  { type:'text', d:2.6, text:'¿Algo no te gusta?', size:110, sub:'Pulsas «Siguiente» y fuera 👋' },
  { type:'list', d:3.2, title:'Y solo <span class="grad">+18</span>', items:['✅ Confirmas tu edad al entrar','✅ Normas claras para todos'] },
  { type:'end', d:4.2, q:'¿Cámara desde el<br>principio o <span class="grad">después</span>? 👇', next:'Mañana: por qué aquí no se desliza', burst:.3 },
 ]},
 '4': { ep: 4, beats: [
  { type:'hook', d:2.6, text:`Esto ${N} es otra<br>app de deslizar`, sub:'aquí hablas cara a cara al momento' },
  { type:'text', d:2.2, text:'Sin perfiles.', size:140 },
  { type:'text', d:2.2, text:'Sin deslizar.', size:140 },
  { type:'text', d:2.2, text:'Sin esperar<br>un «match».', size:130 },
  { type:'connect', d:3.8, title:'Un toque…', title2:'…y estáis <span class="grad">cara a cara</span>', flag:'🇲🇽 México' },
  { type:'end', d:4.2, q:'¿Deslizar o<br><span class="grad">cara a cara</span>? 👇', next:'Mañana: adiós al silencio incómodo', burst:.3 },
 ]},
 '5': { ep: 5, beats: [
  { type:'hook', d:2.6, text:`El silencio<br>incómodo ${N}<br>existe aquí`, sub:'hay juegos en plena llamada' },
  { type:'card', d:3.4, title:'Si no sabes qué decir…', kind:'🎲 Verdad o reto', q:'Reto: habla 10 segundos<br>con acento argentino 🇦🇷' },
  { type:'card', d:3.4, title:'…o prefieres pensar', kind:'🤔 ¿Qué prefieres?', q:'¿Viajar al pasado<br>o al futuro? ⏳' },
  { type:'card', d:3.2, title:'…o algo rápido', kind:'✊ Piedra, papel o tijera', q:'Al mejor de tres 🏆' },
  { type:'end', d:4.2, q:'¿<span class="grad">Verdad</span> o <span class="grad">reto</span>? 👇', next:'Mañana: esto parece broma… y no lo es', burst:.3 },
 ]},
 '6': { ep: 6, beats: [
  { type:'hook', d:2.6, text:`Esto ${N} es<br>una inocentada`, sub:'aunque lo parezca 😅' },
  { type:'list', d:4.4, title:'Videochat 1 a 1 que es…', items:['✅ Gratis','✅ Sin registro','✅ Sin descargar nada','✅ En 6 idiomas'], gap:.55, step:150 },
  { type:'text', d:2.6, text:'Y con <span class="grad">juegos</span><br>en la llamada', size:110, sub:'verdad o reto, ¿qué prefieres? y más' },
  { type:'connect', d:3.8, title:'¿No te lo crees?', title2:'Pruébalo y <span class="grad">verás</span>', flag:'🇵🇪 Perú' },
  { type:'end', d:4.2, q:'¿Te lo creías?<br><span class="grad">Sí</span> o <span class="grad">no</span> 👇', next:'Mañana: 3 frases para romper el hielo', burst:.3 },
 ]},
 '7': { ep: 7, beats: [
  { type:'hook', d:2.6, text:`${N} digas solo<br>«hola»`, sub:'3 frases que rompen el hielo' },
  { type:'card', d:3.3, title:'Frase <span class="grad">1</span>', kind:'🌍', q:'«¿Desde dónde me hablas?<br>Te adivino la hora»' },
  { type:'card', d:3.3, title:'Frase <span class="grad">2</span>', kind:'✈️', q:'«Si mañana pudieras viajar<br>gratis, ¿a dónde irías?»' },
  { type:'card', d:3.3, title:'Frase <span class="grad">3</span>', kind:'😏', q:'«Te reto: dime tu canción<br>más vergonzosa»' },
  { type:'text', d:2.4, text:'Guárdalo 📌', size:120, sub:'y mándaselo a quien nunca sabe qué decir' },
  { type:'end', d:4.2, q:'¿Con cuál<br>empiezas? <span class="grad">1, 2 o 3</span> 👇', next:'Mañana: ¿girar rápido es de maleducados?', burst:.3 },
 ]},
 '8': { ep: 8, beats: [
  { type:'hook', d:2.6, text:`Pulsar «Siguiente»<br>${N} es de<br>maleducados`, sub:'es la regla del juego' },
  { type:'text', d:2.6, text:'Al azar', size:150, sub:'unas veces conectas, otras no' },
  { type:'connect', d:3.8, title:'¿No hay feeling?', title2:'Siguiente… y <span class="grad">otra persona</span>', flag:'🇨🇱 Chile' },
  { type:'list', d:3.6, title:'Lo que sí cuenta', items:['🙂 Saluda con una sonrisa','🙏 Respeto siempre','👋 Si no encaja, «Siguiente»'] },
  { type:'end', d:4.2, q:'¿Tú giras rápido o das<br>una <span class="grad">oportunidad</span>? 👇', next:'Mañana: el último capítulo del año', burst:.3 },
 ]},
 '9': { ep: 9, beats: [
  { type:'hook', d:2.6, text:`2026 ${N} se acaba<br>sin conocer<br>a alguien nuevo`, sub:'última noche del año 🎉' },
  { type:'count', d:3.4, title:'Cuenta atrás…', from:3 },
  { type:'text', d:2.6, text:'¡Feliz <span class="grad">2027</span>! 🥂', size:140, burst:.1 },
  { type:'connect', d:3.8, title:'¿Primera persona del año?', title2:'¡Feliz año desde <span class="grad">Ecuador</span>! 🎆', flag:'🇪🇨 Ecuador' },
  { type:'end', d:4.4, q:'¿A quién conocerás<br>en <span class="grad">2027</span>? 👇', next:'La serie sigue en 2027', burst:.3 },
 ]},
};
