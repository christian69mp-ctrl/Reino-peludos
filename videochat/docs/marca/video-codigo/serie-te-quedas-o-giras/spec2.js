// Serie «¿Te quedas o giras?» · tanda de enero (capítulos 10-18, 01-09/01/2027, 19:00)
var N = '<span class="no">NO</span>';
Object.assign(window.SPECS, {
 '10': { ep: 10, beats: [
  { type:'hook', icon:'🏋️❌', d:2.6, text:`Tu propósito de 2027<br>${N} es el gimnasio`, sub:'es conocer a alguien nuevo' },
  { type:'text', d:2.4, text:'Un clic al día', size:130, sub:'y cada día, alguien distinto' },
  { type:'connect', d:3.8, title:'Día 1…', title2:'…propósito <span class="grad">cumplido</span> 🎯', flag:'🇦🇷 Argentina' },
  { type:'list', d:3.4, title:'Propósitos <span class="grad">fáciles</span>', items:['✅ Hablar con alguien de otro país','✅ Practicar otro idioma','✅ Reírte cada noche'] },
  { type:'end', d:5.2, q:'¿Cuál es tu<br><span class="grad">propósito</span> para 2027? 👇', next:'Mañana: lo que NO tienes que descargar', burst:.3 },
 ]},
 '11': { ep: 11, beats: [
  { type:'hook', icon:'📥❌', d:2.6, text:`${N} tienes que<br>descargar nada`, sub:'funciona en el navegador' },
  { type:'list', d:3.4, title:'Funciona en…', items:['📱 Android','🍏 iPhone','💻 Ordenador'] },
  { type:'text', d:2.6, text:'Abres la web<br>y <span class="grad">listo</span>', size:120, sub:'sin tienda de apps' },
  { type:'text', d:2.6, text:'¿La quieres<br>como <span class="grad">app</span>?', size:120, sub:'se instala desde el navegador 📲' },
  { type:'end', d:5.2, q:'¿Móvil u<br><span class="grad">ordenador</span>? 👇', next:'Mañana: las guindillas no se compran', burst:.3 },
 ]},
 '12': { ep: 12, beats: [
  { type:'hook', icon:'💸❌', d:2.6, text:`Las guindillas ${N}<br>se compran`, sub:'se ganan jugando 🌶️' },
  { type:'list', d:3.6, title:'Cómo se <span class="grad">ganan</span>', items:['🔥 Entrando cada día (racha)','🎲 Jugando en la llamada','🏆 Con los retos semanales'] },
  { type:'text', d:2.6, text:'¿Y para qué sirven?', size:110, sub:'para superpoderes divertidos ⚡' },
  { type:'text', d:2.4, text:'Cuanto más juegas,<br><span class="grad">más ganas</span>', size:110 },
  { type:'end', d:5.2, q:'¿Cuántos días de<br><span class="grad">racha</span> llevas? 👇', next:'Mañana: la mejor hora para entrar', burst:.3 },
 ]},
 '13': { ep: 13, beats: [
  { type:'hook', icon:'☀️❌', d:2.6, text:`La mejor hora<br>${N} es por la mañana`, sub:'es de 22:00 a 23:00 🔥' },
  { type:'count', d:3.0, title:'Cuenta atrás para las 22:00', from:3 },
  { type:'text', d:2.6, text:'Hora <span class="grad">caliente</span>', size:140, sub:'guindillas dobles durante una hora 🌶️🌶️' },
  { type:'text', d:2.4, text:'Cada noche', size:140, sub:'de 22:00 a 23:00 (hora de España)' },
  { type:'end', d:5.2, q:'¿Eres de noche<br>o de <span class="grad">mañana</span>? 👇', next:'Mañana: grabar a alguien no es gracioso', burst:.3 },
 ]},
 '14': { ep: 14, beats: [
  { type:'hook', icon:'📹❌', d:2.6, text:`Grabar a alguien<br>${N} es gracioso`, sub:'y aquí no compensa' },
  { type:'shield', d:4.6, title:'Lo que <span class="grad">protege</span> la llamada', items:['💧 Marca de agua invisible','🚩 Denunciar con 1 toque','👀 Denuncias revisadas por personas'] },
  { type:'text', d:2.6, text:'Respeto', size:150, sub:'es la regla que más importa' },
  { type:'end', d:5.2, q:'¿Qué norma<br><span class="grad">añadirías</span> tú? 👇', next:'Mañana: lo que los Reyes no te traen', burst:.3 },
 ]},
 '15': { ep: 15, beats: [
  { type:'hook', icon:'👑❌', d:2.6, text:`Los Reyes ${N} te<br>traen a nadie`, sub:'pero un clic, sí 👑' },
  { type:'text', d:2.4, text:'Ni carbón', size:140, sub:'ni calcetines 🧦' },
  { type:'connect', d:3.8, title:'Tu regalo de Reyes…', title2:'…alguien <span class="grad">nuevo</span> 🎁', flag:'🇲🇽 México' },
  { type:'text', d:2.6, text:'Y gratis', size:140, sub:'sin registro y sin descargar nada' },
  { type:'end', d:5.2, q:'¿Qué les has<br><span class="grad">pedido</span>? 👇', next:'Mañana: no puedes elegir las dos', burst:.3 },
 ]},
 '16': { ep: 16, beats: [
  { type:'hook', icon:'🅰️🆚🅱️', d:2.6, text:`${N} puedes<br>elegir las dos`, sub:'¿qué prefieres? 🤔' },
  { type:'ab', d:3.4, a:['🏖️','Playa todo el año'], b:['🏔️','Montaña todo el año'] },
  { type:'ab', d:3.4, a:['🍕','Pizza para siempre'], b:['🍔','Hamburguesa para siempre'] },
  { type:'text', d:2.6, text:'Ahora pregúntaselo<br>a alguien <span class="grad">nuevo</span>', size:100, sub:'en plena videollamada 😏' },
  { type:'end', d:5.2, q:'Comenta tus<br>respuestas: <span class="grad">A o B</span> 👇', next:'Mañana: el rompehielos más infravalorado', burst:.3 },
 ]},
 '17': { ep: 17, beats: [
  { type:'hook', icon:'✊✋✌️', d:2.6, text:`Piedra, papel o tijera<br>${N} es de niños`, sub:'es el mejor rompehielos ✊✋✌️' },
  { type:'card', d:3.2, title:'Ronda <span class="grad">1</span>', kind:'✊ vs ✌️', q:'Gana piedra 🪨' },
  { type:'card', d:3.2, title:'Ronda <span class="grad">2</span>', kind:'✋ vs ✊', q:'Gana papel 📄' },
  { type:'card', d:3.2, title:'Final', kind:'✌️ vs ✋', q:'¡Gana tijera! 🏆<br>Y ya os estáis riendo' },
  { type:'end', d:5.2, q:'¿Piedra, papel<br>o <span class="grad">tijera</span>? 👇', next:'Mañana: un sábado en casa no es aburrido', burst:.3 },
 ]},
 '18': { ep: 18, beats: [
  { type:'hook', icon:'🛋️😴', d:2.6, text:`Un sábado en casa<br>${N} es aburrido`, sub:'si sabes dónde girar' },
  { type:'text', d:2.4, text:'Sofá ✅<br>Manta ✅', size:120, sub:'y ahora…' },
  { type:'connect', d:3.8, title:'…una vuelta', title2:'…y alguien de <span class="grad">Chile</span> 🇨🇱', flag:'🇨🇱 Chile' },
  { type:'list', d:3.2, title:'Plan de sábado', items:['🎲 Verdad o reto','🌍 Chat traducido','🌶️ Guindillas'] },
  { type:'end', d:5.2, q:'¿Sábado de <span class="grad">salir</span><br>o de <span class="grad">girar</span>? 👇', next:'La serie sigue: el próximo capítulo, pronto', burst:.3 },
 ]},
});
