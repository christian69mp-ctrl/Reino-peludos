// Huecos para cubrir hasta el 10/01: E2 (mar 22/12, Lotería) y R19 (dom 10/01)
var N = '<span class="no">NO</span>';
Object.assign(window.SPECS, {
 'e2': { ep:'🎟️', noserie:true, beats: [
  { type:'hook', d:2.6, icon:'🎟️🍀', text:`La lotería ${N} es<br>lo único que toca hoy`, sub:'en la ruleta te toca alguien nuevo' },
  { type:'text', d:2.4, text:'¿El Gordo?', size:150, sub:'ojalá… 🤞' },
  { type:'connect', d:3.8, title:'Mientras tanto… gira', title2:'¡Te ha tocado <span class="grad">Perú</span>! 🇵🇪', flag:'🇵🇪 Perú' },
  { type:'list', d:3.4, title:'Aquí siempre <span class="grad">toca</span>', items:['✅ Gratis','✅ Sin registro','✅ Juegos en la llamada'] },
  { type:'end', d:5.0, q:'¿Te ha tocado algo<br>hoy? <span class="grad">SÍ</span> o <span class="grad">NO</span> 👇', next:'', foot:'Solo +18', nourl:true, burst:.3 },
 ]},
 '19': { ep: 19, beats: [
  { type:'hook', d:2.6, icon:'💸❌', text:`La cuesta de enero<br>${N} va contigo`, sub:'esto es gratis' },
  { type:'list', d:3.4, title:'Lo que <span class="grad">no</span> pagas', items:['✅ Entrar','✅ Videochat 1 a 1','✅ Juegos y chat traducido'] },
  { type:'connect', d:3.8, title:'Domingo de manta…', title2:'…y alguien de <span class="grad">Uruguay</span> 🇺🇾', flag:'🇺🇾 Uruguay' },
  { type:'text', d:2.4, text:'0 € y sin registro', size:110, sub:'solo un clic' },
  { type:'end', d:5.2, q:'¿Ya estás en la<br>cuesta de enero? <span class="grad">SÍ</span> o <span class="grad">NO</span> 👇', next:'Mañana: un capítulo nuevo', burst:.3 },
 ]},
});
