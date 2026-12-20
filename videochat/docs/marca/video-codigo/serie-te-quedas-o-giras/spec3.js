// Pieza de entretenimiento · solo Instagram · «¿Qué prefieres? Edición Navidad» (20/12/2026)
var N = '<span class="no">NO</span>';
Object.assign(window.SPECS, {
 'nav': { ep:'🎄', noserie:true, beats: [
  { type:'hook', d:2.6, icon:'🎄🤔', text:`${N} puedes<br>elegir las dos`, sub:'¿qué prefieres? · edición Navidad' },
  { type:'ab', d:3.3, a:['🍫','Turrón blando'], b:['🥜','Turrón duro'] },
  { type:'ab', d:3.3, a:['🎁','Regalo sorpresa'], b:['📝','Elegirlo tú'] },
  { type:'ab', d:3.3, a:['🏠','Nochevieja en casa'], b:['🎉','Nochevieja de fiesta'] },
  { type:'ab', d:3.3, a:['🔔','Villancicos todo diciembre'], b:['🔇','Cero villancicos'] },
  { type:'end', d:4.6, q:'Comenta tus 4:<br>A o B 👇', next:'Ej.: A, B, B, A', foot:'Solo +18', nourl:true, burst:.3 },
 ]},
});
