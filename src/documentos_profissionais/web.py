"""Página web do ARA 162: documento de vidro azul-cinza, neon azul."""

PAGINA = """<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ARA 162 — Documentos Profissionais</title>
<style>
:root{--fundo:#0a101d;--vidro:rgba(148,184,255,.08);--borda:rgba(125,211,252,.22);
--neon:#38bdf8;--texto:#e8f1fc;--suave:#93a7c4}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,Segoe UI,sans-serif;color:var(--texto);
background:radial-gradient(900px 500px at 85% -10%,#123a6b 0,transparent 60%),
radial-gradient(700px 500px at -10% 110%,#0e2a4a 0,transparent 55%),var(--fundo);min-height:100vh}
header{display:flex;align-items:center;gap:16px;padding:22px 34px;flex-wrap:wrap}
.logo{width:46px;height:46px;border-radius:14px;background:linear-gradient(145deg,#38bdf8,#1d4ed8);
display:grid;place-items:center;font-weight:800;color:#04121f;box-shadow:0 0 24px rgba(56,189,248,.45)}
h1{font-size:22px;margin:0}header p{margin:2px 0 0;color:var(--suave);font-size:13px}
nav{margin-left:auto;display:flex;gap:8px}
.pilula{border:1px solid var(--borda);background:var(--vidro);color:var(--texto);
padding:8px 16px;border-radius:999px;cursor:pointer;font-size:14px}
.pilula.ativa{background:linear-gradient(90deg,#0ea5e9,#2563eb);border-color:transparent;
box-shadow:0 0 18px rgba(56,189,248,.5)}
main{display:grid;grid-template-columns:minmax(340px,1.25fr) minmax(300px,1fr);gap:22px;
padding:6px 34px 34px;max-width:1240px;margin:auto}
@media(max-width:820px){main{grid-template-columns:1fr}}
.documento{position:relative;border:1px solid var(--borda);border-radius:26px;padding:28px;
background:linear-gradient(160deg,rgba(191,219,254,.14),rgba(148,184,255,.04) 55%);
backdrop-filter:blur(14px);box-shadow:0 24px 60px rgba(0,0,0,.45),inset 0 1px 0 rgba(255,255,255,.14)}
.documento:before{content:"";position:absolute;top:0;right:0;border-style:solid;
border-width:0 44px 44px 0;border-color:transparent var(--fundo) transparent transparent;
filter:drop-shadow(-4px 4px 6px rgba(0,0,0,.35))}
label{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--suave)}
input,textarea{width:100%;margin:8px 0 18px;background:rgba(4,12,24,.55);border:1px solid var(--borda);
border-radius:14px;color:var(--texto);padding:13px 15px;font:inherit;line-height:1.55}
textarea{min-height:250px;resize:vertical}
button.acao{background:linear-gradient(90deg,#0ea5e9,#2563eb);border:0;color:white;font-weight:700;
padding:13px 26px;border-radius:999px;cursor:pointer;box-shadow:0 0 22px rgba(56,189,248,.45)}
.painel{display:flex;flex-direction:column;gap:18px}
.cartao{border:1px solid var(--borda);border-radius:22px;padding:20px 22px;background:var(--vidro);
backdrop-filter:blur(12px)}
.nota{font-size:74px;font-weight:800;line-height:1;background:linear-gradient(90deg,#7dd3fc,#38bdf8,#2563eb);
-webkit-background-clip:text;background-clip:text;color:transparent}
.metricas{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:14px}
.metricas div{background:rgba(4,12,24,.5);border-radius:14px;padding:10px;text-align:center}
.metricas b{display:block;font-size:20px}.metricas span{font-size:11px;color:var(--suave)}
ul{list-style:none;margin:0;padding:0}li{padding:9px 0;border-bottom:1px solid rgba(125,211,252,.12);
display:flex;gap:10px;align-items:flex-start}
li .marca{flex:none;width:22px;height:22px;border-radius:50%;display:grid;place-items:center;font-size:13px}
li.ok .marca{background:rgba(56,189,248,.2);color:#7dd3fc;box-shadow:0 0 10px rgba(56,189,248,.5)}
li.falta .marca{background:rgba(248,113,113,.15);color:#fca5a5}
li small{display:block;color:var(--suave)}
footer{padding:0 34px 26px;color:var(--suave);font-size:12px;max-width:1240px;margin:auto}
</style></head><body>
<header><div class="logo">162</div>
<div><h1>Documentos Profissionais</h1><p>currículo, e-mails e apresentações claras — análise 100% local</p></div>
<nav id="tipos">
<button class="pilula ativa" data-tipo="email">E-mail</button>
<button class="pilula" data-tipo="curriculo">Currículo</button>
<button class="pilula" data-tipo="apresentacao">Apresentação</button></nav></header>
<main>
<section class="documento">
<label for="titulo">Assunto / título</label>
<input id="titulo" value="Proposta de piloto — decisão até sexta">
<label for="texto">Texto do documento</label>
<textarea id="texto">Olá, Marina. Escrevo para propor um piloto de duas semanas da nova rotina de relatórios. Hoje a equipe gasta seis horas por semana montando planilhas à mão, e os números chegam atrasados para a reunião de segunda. Com o piloto, automatizamos a coleta e você recebe o resumo pronto toda sexta às 17h. Você pode aprovar o início na próxima semana, por favor? Se preferir, começo por uma única área e mostro o resultado antes de expandir. Obrigado pela atenção.</textarea>
<button class="acao" id="analisar">Analisar documento</button>
</section>
<section class="painel">
<div class="cartao"><label>Nota geral</label><div class="nota" id="nota">–</div>
<div id="resumo" style="color:var(--suave)">Clique em analisar para ver o checklist.</div>
<div class="metricas" id="metricas"></div></div>
<div class="cartao"><label>Checklist</label><ul id="checklist"></ul></div>
</section></main>
<footer>ARA 162 · 127.0.0.1:1620 · nenhum texto sai da sua máquina · legibilidade é uma estimativa, não um veredito</footer>
<script>
let tipo="email";
document.querySelectorAll("#tipos .pilula").forEach(b=>b.onclick=()=>{
 document.querySelectorAll("#tipos .pilula").forEach(x=>x.classList.remove("ativa"));
 b.classList.add("ativa");tipo=b.dataset.tipo;});
async function analisar(){
 const r=await fetch("/api/analisar",{method:"POST",headers:{"Content-Type":"application/json"},
  body:JSON.stringify({tipo,titulo:document.getElementById("titulo").value,
   texto:document.getElementById("texto").value})});
 const d=await r.json();
 if(!r.ok){document.getElementById("resumo").textContent=d.erro;return;}
 document.getElementById("nota").textContent=d.nota;
 document.getElementById("resumo").textContent=
  `Checklist ${d.checklist_cumpridos}/${d.checklist_total} · legibilidade ${d.metricas.legibilidade} (${d.metricas.legibilidade_rotulo})`;
 const m=d.metricas;
 document.getElementById("metricas").innerHTML=
  [[m.palavras,"palavras"],[m.media_palavras_por_frase,"palavras/frase"],[m.tempo_leitura_seg+"s","de leitura"]]
  .map(([v,r])=>`<div><b>${v}</b><span>${r}</span></div>`).join("");
 document.getElementById("checklist").innerHTML=d.checklist.map(i=>
  `<li class="${i.ok?"ok":"falta"}"><span class="marca">${i.ok?"✓":"!"}</span>
   <span>${i.item}${i.ok?"":`<small>${i.dica}</small>`}</span></li>`).join("");
}
document.getElementById("analisar").onclick=analisar;analisar();
</script></body></html>
"""
