"""Trilingual (EN/PT/ES) dark-premium buoy-course dashboard, no external assets."""
import json

from .core import demo_course

I18N = {
    "en": {
        "title": "Open Water Swim Planner",
        "subtitle": "Buoy course, current correction and sighting plan — before you get wet.",
        "distance": "Course distance", "est_time": "Estimated time",
        "safety": "Safety score", "sighting": "Sight every",
        "strokes": "strokes", "seconds": "s", "energy": "Energy",
        "total_sights": "Total sights", "course_map": "Buoy course map",
        "controls": "Conditions", "pace": "Pace (min / 100 m)",
        "current": "Current (km/h)", "current_dir": "Current flows toward (°)",
        "wind": "Wind (km/h)", "temp": "Water temperature (°C)",
        "visibility": "Visibility (m)", "wetsuit": "Wetsuit",
        "support": "Support boat / kayak", "recalc": "Recalculate plan",
        "legs": "Leg by leg", "leg": "Leg", "dist": "Distance",
        "bearing": "Bearing", "heading": "Swim heading", "crab": "Crab angle",
        "drift": "Drift if uncorrected", "time": "Time",
        "flags": "Safety flags", "no_flags": "No flags — conditions look friendly. Stay alert anyway.",
        "checklist": "Before you enter the water",
        "grade_good": "Good to go", "grade_caution": "Caution",
        "grade_risky": "Risky — reconsider", "grade_no_go": "No-go",
        "cannot_hold": "cannot hold line",
        "flag_very_cold_water": "Very cold water — cold shock and rapid heat loss risk.",
        "flag_cold_water": "Cold water — limit time, plan rewarming.",
        "flag_cool_water": "Cool water — dress for immersion, not air temperature.",
        "flag_very_warm_water": "Very warm water — overheating and dehydration risk.",
        "flag_wetsuit_advised": "Wetsuit strongly advised at this temperature.",
        "flag_strong_current": "Current is strong relative to your swim speed.",
        "flag_moderate_current": "Moderate current — heading correction matters.",
        "flag_noticeable_current": "Noticeable current — expect sideways drift.",
        "flag_cannot_hold_line": "On at least one leg the cross-current beats your swim speed: you cannot hold the line.",
        "flag_high_wind": "High wind — chop, spray and hard sighting.",
        "flag_fresh_wind": "Fresh wind — expect chop on exposed legs.",
        "flag_breeze_chop": "Breeze — some chop likely.",
        "flag_very_low_visibility": "Very low visibility — buoys disappear; use landmarks and a buddy.",
        "flag_low_visibility": "Low visibility — sight more often.",
        "flag_no_support_long_course": "Long course without support boat/kayak.",
        "flag_long_course": "Long course — feed and exit plan required.",
        "check_swim_with_buddy": "Swim with a buddy, never alone",
        "check_bright_cap": "Bright cap so boats can see you",
        "check_tow_float": "Tow float / dry bag for visibility and rest",
        "check_tides_weather": "Check tides, wind and weather forecast",
        "check_know_exit_points": "Know your exit points along the course",
        "check_tell_someone_plan": "Tell someone your plan and return time",
        "check_feed_plan": "Feed/drink plan for a swim over 45 minutes",
        "check_warm_up_and_rewarm": "Warm up on land; dry clothes and hot drink after",
        "disclaimer": "Planning aid only — it does not replace lifeguards, local rules, tide tables or your own judgement. Conditions change; abort if in doubt.",
        "local_note": "Local & private: runs only on 127.0.0.1, nothing leaves your machine.",
        "current_label": "current", "north": "N",
    },
    "pt": {
        "title": "Planejador de Natação em Águas Abertas",
        "subtitle": "Percurso de boias, correção pela correnteza e plano de orientação — antes de entrar na água.",
        "distance": "Distância do percurso", "est_time": "Tempo estimado",
        "safety": "Índice de segurança", "sighting": "Olhar a cada",
        "strokes": "braçadas", "seconds": "s", "energy": "Energia",
        "total_sights": "Olhadas no total", "course_map": "Mapa do percurso de boias",
        "controls": "Condições", "pace": "Ritmo (min / 100 m)",
        "current": "Correnteza (km/h)", "current_dir": "Correnteza vai para (°)",
        "wind": "Vento (km/h)", "temp": "Temperatura da água (°C)",
        "visibility": "Visibilidade (m)", "wetsuit": "Roupa de neoprene",
        "support": "Barco/caiaque de apoio", "recalc": "Recalcular plano",
        "legs": "Trecho a trecho", "leg": "Trecho", "dist": "Distância",
        "bearing": "Rumo do trecho", "heading": "Direção a nadar", "crab": "Ângulo de correção",
        "drift": "Deriva sem correção", "time": "Tempo",
        "flags": "Alertas de segurança", "no_flags": "Sem alertas — condições amigáveis. Mesmo assim, fique atento.",
        "checklist": "Antes de entrar na água",
        "grade_good": "Pode ir", "grade_caution": "Cautela",
        "grade_risky": "Arriscado — reconsidere", "grade_no_go": "Não vá",
        "cannot_hold": "não segura a linha",
        "flag_very_cold_water": "Água muito fria — risco de choque térmico e perda rápida de calor.",
        "flag_cold_water": "Água fria — limite o tempo e planeje o reaquecimento.",
        "flag_cool_water": "Água fresca — vista-se para a imersão, não para o ar.",
        "flag_very_warm_water": "Água muito quente — risco de superaquecimento e desidratação.",
        "flag_wetsuit_advised": "Roupa de neoprene fortemente recomendada nesta temperatura.",
        "flag_strong_current": "Correnteza forte em relação à sua velocidade de nado.",
        "flag_moderate_current": "Correnteza moderada — a correção de direção importa.",
        "flag_noticeable_current": "Correnteza perceptível — espere deriva lateral.",
        "flag_cannot_hold_line": "Em pelo menos um trecho a correnteza lateral vence seu nado: não dá para segurar a linha.",
        "flag_high_wind": "Vento forte — marola, spray e orientação difícil.",
        "flag_fresh_wind": "Vento fresco — espere marola nos trechos expostos.",
        "flag_breeze_chop": "Brisa — alguma marola é provável.",
        "flag_very_low_visibility": "Visibilidade muito baixa — as boias somem; use referências e um parceiro.",
        "flag_low_visibility": "Visibilidade baixa — olhe com mais frequência.",
        "flag_no_support_long_course": "Percurso longo sem barco/caiaque de apoio.",
        "flag_long_course": "Percurso longo — exige plano de alimentação e saída.",
        "check_swim_with_buddy": "Nade acompanhado, nunca sozinho",
        "check_bright_cap": "Touca chamativa para os barcos te verem",
        "check_tow_float": "Boia de sinalização para visibilidade e descanso",
        "check_tides_weather": "Confira marés, vento e previsão do tempo",
        "check_know_exit_points": "Conheça os pontos de saída do percurso",
        "check_tell_someone_plan": "Avise alguém do plano e do horário de volta",
        "check_feed_plan": "Plano de alimentação/hidratação para mais de 45 minutos",
        "check_warm_up_and_rewarm": "Aqueça em terra; roupa seca e bebida quente depois",
        "disclaimer": "Apenas ajuda de planejamento — não substitui salva-vidas, regras locais, tábuas de maré nem seu julgamento. As condições mudam; aborte se houver dúvida.",
        "local_note": "Local e privado: roda só em 127.0.0.1, nada sai da sua máquina.",
        "current_label": "correnteza", "north": "N",
    },
    "es": {
        "title": "Planificador de Natación en Aguas Abiertas",
        "subtitle": "Recorrido de boyas, corrección por la corriente y plan de orientación — antes de mojarte.",
        "distance": "Distancia del recorrido", "est_time": "Tiempo estimado",
        "safety": "Índice de seguridad", "sighting": "Mirar cada",
        "strokes": "brazadas", "seconds": "s", "energy": "Energía",
        "total_sights": "Miradas en total", "course_map": "Mapa del recorrido de boyas",
        "controls": "Condiciones", "pace": "Ritmo (min / 100 m)",
        "current": "Corriente (km/h)", "current_dir": "La corriente va hacia (°)",
        "wind": "Viento (km/h)", "temp": "Temperatura del agua (°C)",
        "visibility": "Visibilidad (m)", "wetsuit": "Traje de neopreno",
        "support": "Barco/kayak de apoyo", "recalc": "Recalcular plan",
        "legs": "Tramo a tramo", "leg": "Tramo", "dist": "Distancia",
        "bearing": "Rumbo del tramo", "heading": "Dirección a nadar", "crab": "Ángulo de corrección",
        "drift": "Deriva sin corrección", "time": "Tiempo",
        "flags": "Alertas de seguridad", "no_flags": "Sin alertas — condiciones amigables. Aun así, mantente alerta.",
        "checklist": "Antes de entrar al agua",
        "grade_good": "Adelante", "grade_caution": "Precaución",
        "grade_risky": "Arriesgado — reconsidera", "grade_no_go": "No vayas",
        "cannot_hold": "no mantiene la línea",
        "flag_very_cold_water": "Agua muy fría — riesgo de choque térmico y pérdida rápida de calor.",
        "flag_cold_water": "Agua fría — limita el tiempo y planifica el recalentamiento.",
        "flag_cool_water": "Agua fresca — vístete para la inmersión, no para el aire.",
        "flag_very_warm_water": "Agua muy caliente — riesgo de sobrecalentamiento y deshidratación.",
        "flag_wetsuit_advised": "Traje de neopreno muy recomendado a esta temperatura.",
        "flag_strong_current": "Corriente fuerte en relación con tu velocidad de nado.",
        "flag_moderate_current": "Corriente moderada — la corrección de dirección importa.",
        "flag_noticeable_current": "Corriente perceptible — espera deriva lateral.",
        "flag_cannot_hold_line": "En al menos un tramo la corriente lateral supera tu nado: no puedes mantener la línea.",
        "flag_high_wind": "Viento fuerte — oleaje, salpicaduras y orientación difícil.",
        "flag_fresh_wind": "Viento fresco — espera oleaje en tramos expuestos.",
        "flag_breeze_chop": "Brisa — algo de oleaje es probable.",
        "flag_very_low_visibility": "Visibilidad muy baja — las boyas desaparecen; usa referencias y un compañero.",
        "flag_low_visibility": "Visibilidad baja — mira con más frecuencia.",
        "flag_no_support_long_course": "Recorrido largo sin barco/kayak de apoyo.",
        "flag_long_course": "Recorrido largo — requiere plan de alimentación y salida.",
        "check_swim_with_buddy": "Nada acompañado, nunca solo",
        "check_bright_cap": "Gorro llamativo para que los barcos te vean",
        "check_tow_float": "Boya de señalización para visibilidad y descanso",
        "check_tides_weather": "Revisa mareas, viento y pronóstico del tiempo",
        "check_know_exit_points": "Conoce los puntos de salida del recorrido",
        "check_tell_someone_plan": "Avisa a alguien tu plan y hora de regreso",
        "check_feed_plan": "Plan de alimentación/hidratación para más de 45 minutos",
        "check_warm_up_and_rewarm": "Calienta en tierra; ropa seca y bebida caliente después",
        "disclaimer": "Solo ayuda de planificación — no sustituye socorristas, normas locales, tablas de mareas ni tu juicio. Las condiciones cambian; aborta ante la duda.",
        "local_note": "Local y privado: funciona solo en 127.0.0.1, nada sale de tu máquina.",
        "current_label": "corriente", "north": "N",
    },
}

PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ARA 1710 — Open Water Swim Planner</title>
<style>
:root{--accent:#4ade80;--ink:#eafff2;--muted:#9fd8b8;--card:rgba(10,42,52,.72);--line:rgba(74,222,128,.25)}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;color:var(--ink);
background:radial-gradient(1000px 520px at 85% -10%,rgba(74,222,128,.28),transparent 60%),
radial-gradient(800px 500px at -10% 110%,rgba(56,189,248,.22),transparent 60%),
linear-gradient(160deg,#06202b,#04141d 70%);min-height:100vh}
.wrap{max-width:1180px;margin:0 auto;padding:26px 18px 44px}
header{display:flex;flex-wrap:wrap;gap:16px;align-items:flex-start;justify-content:space-between}
h1{font-size:clamp(28px,4.4vw,44px);margin:0;line-height:1.05}
h1 .num{color:var(--accent)} .sub{color:var(--muted);max-width:620px;margin:8px 0 0;line-height:1.45}
.langs{display:flex;gap:6px;background:rgba(4,20,29,.7);border:1px solid var(--line);border-radius:999px;padding:5px}
.langs button{border:0;background:transparent;color:var(--muted);padding:7px 16px;border-radius:999px;cursor:pointer;font-weight:700}
.langs button.on{background:var(--accent);color:#04141d}
.grid{display:grid;grid-template-columns:1.65fr 1fr;gap:16px;margin-top:20px}
@media(max-width:860px){.grid{grid-template-columns:1fr}}
.card{background:var(--card);border:1px solid var(--line);border-radius:22px;padding:18px;
backdrop-filter:blur(10px);box-shadow:0 18px 40px rgba(0,0,0,.35)}
.card h2{margin:0 0 12px;font-size:15px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
#map{width:100%;height:auto;display:block;border-radius:16px}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin-top:16px}
.stat{background:var(--card);border:1px solid var(--line);border-radius:20px;padding:16px}
.stat .v{font-size:34px;font-weight:800;color:var(--accent);line-height:1}
.stat .k{color:var(--muted);font-size:13px;margin-top:6px}
.stat.warn .v{color:#fbbf24}.stat.bad .v{color:#f87171}
label{display:block;color:var(--muted);font-size:13px;margin:14px 0 4px}
label b{color:var(--ink);float:right}
input[type=range]{width:100%;accent-color:var(--accent)}
.toggles{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}
.toggles button{flex:1;min-width:130px;padding:10px;border-radius:999px;border:1px solid var(--line);
background:transparent;color:var(--muted);cursor:pointer;font-weight:600}
.toggles button.on{background:rgba(74,222,128,.18);color:var(--accent);border-color:var(--accent)}
#recalc{width:100%;margin-top:16px;padding:13px;border:0;border-radius:999px;background:var(--accent);
color:#04141d;font-weight:800;font-size:15px;cursor:pointer}
table{width:100%;border-collapse:collapse;font-size:14px}
th,td{padding:9px 8px;text-align:right;border-bottom:1px solid rgba(159,216,184,.14);white-space:nowrap}
th{color:var(--muted);font-size:12px;text-transform:uppercase;letter-spacing:.06em}
td:first-child,th:first-child{text-align:left;white-space:normal}
.scroll{overflow-x:auto}
.flag{border-left:4px solid #fbbf24;background:rgba(251,191,36,.08);border-radius:10px;padding:10px 12px;margin:8px 0}
.flag.high{border-color:#f87171;background:rgba(248,113,113,.1)}
.flag.low{border-color:var(--accent);background:rgba(74,222,128,.08)}
ul.check{list-style:none;padding:0;margin:0}
ul.check li{padding:8px 0 8px 30px;position:relative;border-bottom:1px solid rgba(159,216,184,.12)}
ul.check li::before{content:"✓";position:absolute;left:4px;color:var(--accent);font-weight:800}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:16px}
@media(max-width:860px){.cols{grid-template-columns:1fr}}
footer{color:var(--muted);font-size:13px;line-height:1.55;margin-top:20px}
.pill{display:inline-block;background:rgba(74,222,128,.15);color:var(--accent);border-radius:999px;padding:3px 12px;font-weight:700}
</style></head><body><div class="wrap">
<header><div><h1><span class="num">ARA 1710</span> · <span data-i="title"></span></h1>
<p class="sub" data-i="subtitle"></p></div>
<nav class="langs" aria-label="Language">
<button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>

<div class="grid">
<section class="card"><h2 data-i="course_map"></h2><div id="mapbox"></div></section>
<section class="card"><h2 data-i="controls"></h2>
<label><span data-i="pace"></span><b id="v-pace"></b></label>
<input type="range" id="pace" min="1.2" max="3.2" step="0.05" value="1.9">
<label><span data-i="current"></span><b id="v-current"></b></label>
<input type="range" id="current" min="0" max="3" step="0.1" value="0.6">
<label><span data-i="current_dir"></span><b id="v-dir"></b></label>
<input type="range" id="dir" min="0" max="359" step="5" value="95">
<label><span data-i="wind"></span><b id="v-wind"></b></label>
<input type="range" id="wind" min="0" max="45" step="1" value="14">
<label><span data-i="temp"></span><b id="v-temp"></b></label>
<input type="range" id="temp" min="8" max="32" step="0.5" value="19">
<label><span data-i="visibility"></span><b id="v-vis"></b></label>
<input type="range" id="vis" min="50" max="3000" step="50" value="800">
<div class="toggles">
<button id="wetsuit" class="on" data-i="wetsuit"></button>
<button id="support" class="on" data-i="support"></button></div>
<button id="recalc" data-i="recalc"></button>
</section></div>

<div class="stats" id="stats"></div>

<section class="card" style="margin-top:16px"><h2 data-i="legs"></h2>
<div class="scroll"><table><thead><tr id="thead"></tr></thead><tbody id="tbody"></tbody></table></div></section>

<div class="cols">
<section class="card"><h2 data-i="flags"></h2><div id="flags"></div></section>
<section class="card"><h2 data-i="checklist"></h2><ul class="check" id="check"></ul></section>
</div>
<footer><p data-i="disclaimer"></p><p data-i="local_note"></p></footer>
</div>
<script>
const I18N = __I18N__;
const BUOYS = __BUOYS__;
let lang = localStorage.getItem("ara1710-lang") || "en";
if(!I18N[lang]) lang = "en";
let last = null;
const $ = id => document.getElementById(id);
const t = k => (I18N[lang][k] || I18N.en[k] || k);
function applyLang(){
  document.documentElement.lang = lang === "pt" ? "pt-BR" : lang;
  document.querySelectorAll("[data-i]").forEach(el => el.textContent = t(el.dataset.i));
  document.querySelectorAll(".langs button").forEach(b =>
    b.classList.toggle("on", b.dataset.lang === lang));
  if(last) render(last);
}
document.querySelectorAll(".langs button").forEach(b => b.onclick = () => {
  lang = b.dataset.lang; localStorage.setItem("ara1710-lang", lang); applyLang();
});
function payload(){
  return {name:"Green Buoy Loop", buoys:BUOYS,
    pace_min_per_100m:+$("pace").value, current_kmh:+$("current").value,
    current_direction_deg:+$("dir").value, wind_kmh:+$("wind").value,
    water_temp_c:+$("temp").value, visibility_m:+$("vis").value,
    wetsuit:$("wetsuit").classList.contains("on"),
    support_boat:$("support").classList.contains("on")};
}
function labels(){
  $("v-pace").textContent = (+$("pace").value).toFixed(2);
  $("v-current").textContent = (+$("current").value).toFixed(1);
  $("v-dir").textContent = $("dir").value + "°";
  $("v-wind").textContent = $("wind").value;
  $("v-temp").textContent = $("temp").value;
  $("v-vis").textContent = $("vis").value;
}
function mapSvg(r){
  const W=760,H=470,pad=64,pts=r.buoys;
  const xs=pts.map(p=>p.x),ys=pts.map(p=>p.y);
  const sx=Math.max(...xs)-Math.min(...xs)||1, sy=Math.max(...ys)-Math.min(...ys)||1;
  const s=Math.min((W-2*pad)/sx,(H-2*pad)/sy);
  const px=p=>[pad+(p.x-Math.min(...xs))*s, H-pad-(p.y-Math.min(...ys))*s];
  const coords=pts.map(px);
  let g="";
  for(let x=0;x<=W;x+=64)g+=`<line x1="${x}" y1="0" x2="${x}" y2="${H}" stroke="#123544"/>`;
  for(let y=0;y<=H;y+=64)g+=`<line x1="0" y1="${y}" x2="${W}" y2="${y}" stroke="#123544"/>`;
  const ang=r.current_direction_deg*Math.PI/180, cx=W-92, cy=70;
  const ex=cx+44*Math.sin(ang), ey=cy-44*Math.cos(ang);
  let legs="";
  r.legs.forEach((leg,i)=>{
    const [x1,y1]=coords[i],[x2,y2]=coords[i+1],mx=(x1+x2)/2,my=(y1+y2)/2;
    legs+=`<rect x="${mx-42}" y="${my-12}" width="84" height="23" rx="11" fill="#052e22" opacity=".9"/>
      <text x="${mx}" y="${my+4}" text-anchor="middle" font-size="12" fill="#bbf7d0">${Math.round(leg.distance_m)} m · ${Math.round(leg.heading_deg)}°</text>`;
  });
  let buoys="";
  pts.forEach((p,i)=>{
    const [x,y]=coords[i], fill=(i===0||i===pts.length-1)?"#4ade80":"#fb923c";
    buoys+=`<circle cx="${x}" cy="${y}" r="16" fill="${fill}" stroke="#04141d" stroke-width="4"/>
      <text x="${x}" y="${y+5}" text-anchor="middle" font-size="13" font-weight="bold" fill="#04141d">${i}</text>
      <text x="${x}" y="${y-24}" text-anchor="middle" font-size="13" fill="#eafff2">${p.name}</text>`;
  });
  return `<svg id="map" viewBox="0 0 ${W} ${H}" role="img">
    <rect width="${W}" height="${H}" fill="#06202b" rx="16"/>${g}
    <polyline points="${coords.map(c=>c.join(",")).join(" ")}" fill="none" stroke="#4ade80" stroke-width="4" stroke-linejoin="round"/>
    ${legs}${buoys}
    <line x1="${cx}" y1="${cy}" x2="${ex}" y2="${ey}" stroke="#38bdf8" stroke-width="4" stroke-linecap="round"/>
    <circle cx="${ex}" cy="${ey}" r="6" fill="#38bdf8"/>
    <text x="${cx-30}" y="${cy+34}" font-size="12" fill="#7dd3fc">${t("current_label")} ${r.current_kmh.toFixed(1)} km/h</text>
    <text x="${W-40}" y="34" font-size="15" font-weight="bold" fill="#eafff2">${t("north")} ↑</text></svg>`;
}
function render(r){
  last=r; labels();
  $("mapbox").innerHTML=mapSvg(r);
  const gradeCls=r.safety_score>=80?"":r.safety_score>=60?"warn":"bad";
  $("stats").innerHTML=`
   <div class="stat"><div class="v">${r.total_distance_km.toFixed(2)} km</div><div class="k">${t("distance")}</div></div>
   <div class="stat"><div class="v">${Math.round(r.estimated_time_min)} min</div><div class="k">${t("est_time")}</div></div>
   <div class="stat ${gradeCls}"><div class="v">${r.safety_score}/100</div><div class="k">${t("safety")} · <span class="pill">${t("grade_"+r.safety_grade)}</span></div></div>
   <div class="stat"><div class="v">${r.sighting_interval_s}${t("seconds")}</div><div class="k">${t("sighting")} · ≈${r.sight_every_strokes} ${t("strokes")} · ${r.total_sights} ${t("total_sights").toLowerCase()}</div></div>
   <div class="stat"><div class="v">${r.energy_kcal}</div><div class="k">${t("energy")} (kcal)</div></div>`;
  $("thead").innerHTML=["leg","dist","bearing","heading","crab","drift","time"]
    .map(k=>`<th>${t(k)}</th>`).join("");
  $("tbody").innerHTML=r.legs.map(l=>`<tr>
    <td>${l.from} → ${l.to}${l.can_hold_line?"":` <span class="pill">${t("cannot_hold")}</span>`}</td>
    <td>${Math.round(l.distance_m)} m</td><td>${Math.round(l.bearing_deg)}°</td>
    <td><b>${Math.round(l.heading_deg)}°</b></td>
    <td>${l.crab_angle_deg>0?"+":""}${l.crab_angle_deg.toFixed(0)}°</td>
    <td>${l.drift_if_uncorrected_m>0?"+":""}${Math.round(l.drift_if_uncorrected_m)} m</td>
    <td>${l.time_min.toFixed(1)} min</td></tr>`).join("");
  $("flags").innerHTML=r.flags.length
    ? r.flags.map(f=>`<div class="flag ${f.severity}">${t("flag_"+f.code)}</div>`).join("")
    : `<div class="flag low">${t("no_flags")}</div>`;
  $("check").innerHTML=r.checklist.map(c=>`<li>${t("check_"+c)}</li>`).join("");
}
async function recalc(){
  labels();
  const res=await fetch("/api/plan",{method:"POST",headers:{"Content-Type":"application/json"},
    body:JSON.stringify(payload())});
  render(await res.json());
}
let timer;
document.querySelectorAll("input[type=range]").forEach(el=>
  el.addEventListener("input",()=>{labels();clearTimeout(timer);timer=setTimeout(recalc,220);}));
["wetsuit","support"].forEach(id=>$(id).onclick=()=>{$(id).classList.toggle("on");recalc();});
$("recalc").onclick=recalc;
applyLang(); recalc();
</script></body></html>
""".replace("__I18N__", json.dumps(I18N, ensure_ascii=False)) \
   .replace("__BUOYS__", json.dumps(demo_course()["buoys"], ensure_ascii=False))
