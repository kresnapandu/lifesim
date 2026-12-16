"""Ringkasan akhir run + grafik kekayaan HARIAN (HTML mandiri, tanpa CDN)."""
import csv
import json
import os

from . import params as P


def write(run_dir):
    with open(os.path.join(run_dir, "state.json"), encoding="utf-8") as fh:
        st = json.load(fh)
    people = st["people"]
    # ---- markdown
    L = [f"# Ringkasan LifeSim — seed {st['seed']}, sampai {P.START_YEAR + st['turn']}", ""]
    L.append("## Ekonomi per tahun")
    L.append("| Tahun | Rezim | Inflasi | BI-Rate | IHSG | Emas | BTC | Rumah |")
    L.append("|---|---|---|---|---|---|---|---|")
    for h in st["eco"]["history"]:
        r = h["returns"]
        L.append(f"| {h['year']} | {P.REGIME_LABEL[h['regime']]} | {h['inflation'] * 100:.1f}% | {h['bi_rate'] * 100:.2f}% | "
                 f"{r['saham'] * 100:+.0f}% | {r['emas'] * 100:+.0f}% | {r['btc'] * 100:+.0f}% | {r['rumah'] * 100:+.0f}% |")
    L.append("")
    L.append("## Hasil akhir (rupiah harga 2027)")
    L.append("| Nama | Jurusan | Kekayaan riil | Pekerjaan terakhir | Keluarga | Bahagia | Sehat | Thn menganggur | Biaya kuliah dari ortu |")
    L.append("|---|---|---|---|---|---|---|---|---|")
    rows = sorted(people.values(), key=lambda p: -(p["history"][-1]["kekayaan_riil_2027"] if p["history"] else 0))
    for p in rows:
        if not p["history"]:
            continue
        h = p["history"][-1]
        fam = "menikah" if h["keluarga"]["menikah"] else "lajang"
        fam += f", {h['keluarga']['anak']} anak" if h["keluarga"]["anak"] else ""
        L.append(f"| {p['name']} | {P.MAJOR_LABEL[p['major']]} | Rp{h['kekayaan_riil_2027'] / 1e6:,.0f} jt | {h['pekerjaan']} | "
                 f"{fam} | {h['atribut']['kebahagiaan']:.0f} | {h['atribut']['kesehatan']:.0f} | {p['unemployed_years']} | "
                 f"Rp{p['family_paid_education'] / 1e6:,.0f} jt |")
    L.append("")
    for p in people.values():
        L.append(f"## {p['name']} — {P.MAJOR_LABEL[p['major']]}")
        for h in p["history"]:
            ev = [e for e in h["peristiwa"] if any(w in e for w in ("DITERIMA", "NAIK", "PHK", "LULUS", "MENIKAH", "lahir",
                                                                      "GAGAL", "Membeli rumah", "BURNOUT", "BERCERAI",
                                                                      "Sakit", "ADVOKAT", "warisan", "usaha", "PPDS",
                                                                      "PPPK", "CPA", "Tertipu", "NOTARIS"))]
            L.append(f"- **{h['year']} (umur {h['age']})** Rp{h['kekayaan_riil_2027'] / 1e6:,.0f} jt riil — {h['pekerjaan']}"
                     + (": " + " · ".join(ev) if ev else ""))
        if p["journal"]:
            L.append("")
            L.append("Kutipan jurnal:")
            for j in p["journal"][-3:]:
                L.append(f"> ({j['year']}) {j['text'][:400]}")
        L.append("")
    L.append("> Satu run = satu cerita. Bandingkan dengan `python -m engine montecarlo` untuk memisahkan efek jurusan dari hoki.")
    with open(os.path.join(run_dir, "summary.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(L))
    # ---- grafik harian
    path = os.path.join(run_dir, "daily_wealth.csv")
    if not os.path.exists(path):
        return
    series, dates = {}, []
    with open(path, encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            pid = r["pid"]
            if pid == "andi":
                dates.append(r["date"])
            s = series.setdefault(pid, {"real": [], "nom": []})
            s["real"].append(round(int(r["net_worth_real"]) / 1e6, 2))
            s["nom"].append(round(int(r["net_worth"]) / 1e6, 2))
    meta = {pid: {"name": p["name"], "major": P.MAJOR_LABEL[p["major"]], "mkey": p["major"],
                  "happy": p["history"][-1]["atribut"]["kebahagiaan"] if p["history"] else None}
            for pid, p in people.items()}
    regimes = [{"year": h["year"], "regime": h["regime"]} for h in st["eco"]["history"]]
    cmp = None
    cpath = os.path.join(run_dir, "bot_compare.json")
    if os.path.exists(cpath):
        with open(cpath, encoding="utf-8") as fh:
            cmp = json.load(fh)
    data = {"dates": dates, "series": series, "meta": meta, "regimes": regimes, "cmp": cmp,
            "seed": st["seed"], "regime_label": P.REGIME_LABEL}
    html = HTML.replace("__DATA__", json.dumps(data, ensure_ascii=False))
    with open(os.path.join(run_dir, "kekayaan_harian.html"), "w", encoding="utf-8") as fh:
        fh.write(html)


HTML = r"""<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"><title>LifeSim — kekayaan harian</title>
<style>
:root{--fg:#1f2328;--mut:#57606a;--line:#d0d7de;--grid:#eaeef2;--bg:#fff;--card:#f6f8fa}
@media (prefers-color-scheme:dark){:root{--fg:#e6edf3;--mut:#8d96a0;--line:#30363d;--grid:#21262d;--bg:#0d1117;--card:#161b22}}
*{box-sizing:border-box}
body{font-family:system-ui,-apple-system,"Segoe UI",sans-serif;margin:0;color:var(--fg);background:var(--bg)}
main{max-width:1180px;margin:0 auto;padding:24px}
h1{font-size:21px;margin:0 0 4px} h2{font-size:16px;margin:28px 0 8px}
p.sub{color:var(--mut);margin:0 0 16px;font-size:13px;line-height:1.5}
.bar{display:flex;flex-wrap:wrap;gap:10px 22px;align-items:center;font-size:13px;margin-bottom:10px}
.bar .grp{display:flex;gap:10px;align-items:center}
.bar .lbl{color:var(--mut)}
select{font:inherit;padding:3px 6px;border:1px solid var(--line);border-radius:6px;background:var(--bg);color:var(--fg)}
label{cursor:pointer}
.dis{opacity:.45;pointer-events:none}
#wrap{position:relative;border:1px solid var(--line);border-radius:8px;padding:6px 4px 0}
canvas{width:100%;height:540px;display:block}
#tip{position:absolute;pointer-events:none;background:var(--bg);border:1px solid var(--line);border-radius:6px;padding:8px 10px;font-size:12px;box-shadow:0 4px 12px rgba(0,0,0,.12);display:none;min-width:230px;line-height:1.55}
#tip .r{display:flex;justify-content:space-between;gap:12px}
#legend{display:flex;flex-wrap:wrap;gap:6px 16px;margin:10px 0;font-size:13px}
#legend label{display:flex;align-items:center;gap:6px}
.sw{width:14px;height:3px;border-radius:2px;display:inline-block;flex:none}
.key{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:12px;color:var(--mut);margin:8px 2px}
.key span{display:inline-flex;align-items:center;gap:6px}
.kl{width:22px;height:0;border-top:2px solid var(--fg);display:inline-block}
.kb{width:14px;height:10px;display:inline-block;border-radius:2px}
table{border-collapse:collapse;width:100%;font-size:13px}
th,td{padding:7px 10px;border-bottom:1px solid var(--line);text-align:right;white-space:nowrap}
th{color:var(--mut);font-weight:600;background:var(--card)}
td:first-child,th:first-child,td:nth-child(2),th:nth-child(2){text-align:left}
tr.click{cursor:pointer} tr.click:hover td{background:var(--card)} tr.sel td{background:var(--card);font-weight:600}
.pos{color:#1a7f37}.neg{color:#cf222e}
@media (prefers-color-scheme:dark){.pos{color:#3fb950}.neg{color:#f85149}}
.note{font-size:12px;color:var(--mut);margin-top:8px;line-height:1.5}
</style></head><body><main>
<h1>Kekayaan bersih harian: agent vs bot</h1>
<p class="sub" id="sub"></p>
<div class="bar">
  <div class="grp"><span class="lbl">Satuan</span>
    <label><input type="radio" name="m" value="real" checked> Riil (Rp 2027)</label>
    <label><input type="radio" name="m" value="nom"> Nominal</label></div>
  <div class="grp"><span class="lbl">Tampilkan</span><select id="focus"></select></div>
  <div class="grp" id="cmpgrp"><span class="lbl">Pembanding</span>
    <label><input type="checkbox" id="cBot"> Bot, seed sama</label>
    <label><input type="checkbox" id="cMc"> Bot 60 seed</label></div>
</div>
<div id="legend"></div>
<div id="wrap"><canvas id="c"></canvas><div id="tip"></div></div>
<div class="key" id="key"></div>
<h2>Umur 40: agent dibanding bot</h2>
<table id="tbl"></table>
<p class="note" id="note"></p>
</main>
<script>
const D=__DATA__;
const COLORS=["#2f6feb","#d1242f","#1a7f37","#bf8700","#8250df","#bf3989","#0a7d8c","#6e7781"];
const REG={tekanan:"rgba(212,167,44,.13)",resesi:"rgba(207,34,46,.12)",krisis:"rgba(207,34,46,.24)"};
const ids=Object.keys(D.series),n=D.dates.length,C=D.cmp;
let mode="real",focus="all";const on={};ids.forEach(i=>on[i]=true);
const col=id=>COLORS[ids.indexOf(id)%8];
const css=v=>getComputedStyle(document.documentElement).getPropertyValue(v).trim();
function fmt(v){return v==null?"—":(Math.abs(v)>=1000?(v/1000).toLocaleString("id-ID",{minimumFractionDigits:2,maximumFractionDigits:2})+" M":v.toLocaleString("id-ID",{maximumFractionDigits:0})+" jt")}
// Monte Carlo series per orang (titik tahunan, diawali modal awal)
const mcIdx={};
if(C&&C.mc){ids.forEach(id=>{const m=C.mc[D.meta[id].mkey];if(!m)return;
  const pts=[[0,D.series[id].real[0],D.series[id].real[0],D.series[id].real[0]]];
  m.dates.forEach((d,k)=>{const i=D.dates.indexOf(d);if(i>=0)pts.push([i,m.p10[k],m.p50[k],m.p90[k]])});mcIdx[id]=pts})}
function mcAt(id,i){const p=mcIdx[id];if(!p)return null;for(let k=1;k<p.length;k++){if(p[k][0]>=i){const a=p[k-1],b=p[k],t=(i-a[0])/Math.max(1,b[0]-a[0]);
  return [0,1,2].map(j=>a[j+1]+(b[j+1]-a[j+1])*t)}}return p[p.length-1].slice(1)}
const hasBot=!!(C&&C.bot_daily),hasMc=Object.keys(mcIdx).length>0;
const cBot=document.getElementById("cBot"),cMc=document.getElementById("cMc");
const showBot=()=>hasBot&&mode==="real"&&cBot.checked, showMc=()=>hasMc&&mode==="real"&&cMc.checked;
document.getElementById("sub").textContent=`Run seed ${D.seed}. Aset − utang, dihitung setiap hari, Agustus 2027 (umur 18) sampai Juli 2049 (umur 40). `+
 (C?`Pembanding: bot "orang rata-rata yang hati-hati" di seed yang sama, dan sebaran bot di ${C.mc_seeds} seed ekonomi berbeda per jurusan. `:"Belum ada data pembanding: jalankan  python -m engine compare RUN_DIR. ")+
 `Latar berwarna = tahun tekanan/resesi/krisis.`;
// kontrol
const fs=document.getElementById("focus");fs.innerHTML=`<option value="all">Semua orang</option>`+ids.map(id=>`<option value="${id}">${D.meta[id].name} (${D.meta[id].major})</option>`).join("");
fs.onchange=e=>setFocus(e.target.value);
function setFocus(f){focus=f;fs.value=f;cBot.checked=cMc.checked=f!=="all";render()}
document.querySelectorAll("input[name=m]").forEach(r=>r.onchange=e=>{mode=e.target.value;render()});
cBot.onchange=cMc.onchange=()=>render();
if(!hasBot)cBot.parentElement.classList.add("dis");if(!hasMc)cMc.parentElement.classList.add("dis");
const leg=document.getElementById("legend");
ids.forEach(id=>{const l=document.createElement("label");l.innerHTML=`<input type=checkbox checked><span class=sw style="background:${col(id)}"></span>${D.meta[id].name} <span style="color:var(--mut)">${D.meta[id].major}</span>`;
 l.querySelector("input").onchange=e=>{on[id]=e.target.checked;draw()};leg.appendChild(l)});
const cv=document.getElementById("c"),ctx=cv.getContext("2d"),tip=document.getElementById("tip");
const PAD={l:74,r:16,t:12,b:30};let X,Y,W,H;
const vis=()=>focus==="all"?ids.filter(id=>on[id]):[focus];
function line(arr,idx,color,w,dash,alpha){ctx.save();ctx.globalAlpha=alpha||1;ctx.strokeStyle=color;ctx.lineWidth=w;ctx.setLineDash(dash||[]);ctx.beginPath();
 const step=Math.max(1,Math.floor(n/(W*1.5)));let first=true;
 if(idx){arr.forEach((v,k)=>{const x=X(idx[k]),y=Y(v);first?ctx.moveTo(x,y):ctx.lineTo(x,y);first=false})}
 else{for(let i=0;i<n;i+=step){first?ctx.moveTo(X(i),Y(arr[i])):ctx.lineTo(X(i),Y(arr[i]));first=false}ctx.lineTo(X(n-1),Y(arr[n-1]))}
 ctx.stroke();ctx.restore()}
function draw(){const dpr=window.devicePixelRatio||1;W=cv.clientWidth;H=cv.clientHeight;cv.width=W*dpr;cv.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);ctx.clearRect(0,0,W,H);
 const V=vis();let lo=0,hi=1;
 const ext=a=>{for(const v of a){if(v<lo)lo=v;if(v>hi)hi=v}};
 V.forEach(id=>{ext(D.series[id][mode]);if(showBot())ext(C.bot_daily[id]);if(showMc()&&mcIdx[id])mcIdx[id].forEach(p=>ext(focus==="all"?[p[2]]:[p[1],p[3]]))});
 hi*=1.05;if(lo<0)lo*=1.05;X=i=>PAD.l+(W-PAD.l-PAD.r)*i/(n-1);Y=v=>PAD.t+(H-PAD.t-PAD.b)*(1-(v-lo)/(hi-lo));
 D.regimes.forEach(r=>{if(!REG[r.regime])return;const a=D.dates.findIndex(d=>d>=r.year+"-08-01"),b=D.dates.findIndex(d=>d>=(r.year+1)+"-08-01");
  ctx.fillStyle=REG[r.regime];ctx.fillRect(X(Math.max(a,0)),PAD.t,X(b<0?n-1:b)-X(Math.max(a,0)),H-PAD.t-PAD.b)});
 ctx.strokeStyle=css("--grid");ctx.fillStyle=css("--mut");ctx.font="11px system-ui";ctx.lineWidth=1;
 for(let k=0;k<=5;k++){const v=lo+(hi-lo)*k/5;ctx.beginPath();ctx.moveTo(PAD.l,Y(v));ctx.lineTo(W-PAD.r,Y(v));ctx.stroke();ctx.fillText("Rp"+fmt(v),4,Y(v)+4)}
 ctx.strokeStyle=css("--mut");ctx.beginPath();ctx.moveTo(PAD.l,Y(0));ctx.lineTo(W-PAD.r,Y(0));ctx.stroke();
 for(let y=0;y<n;y+=365*2){const yr=+D.dates[y].slice(0,4),s=yr+" · "+(yr-2009),w=ctx.measureText(s).width;ctx.fillText(s,Math.min(X(y)-w/2,W-PAD.r-w),H-10)}
 const single=focus!=="all";
 V.forEach(id=>{const c=col(id);
  if(showMc()&&mcIdx[id]){const p=mcIdx[id],ix=p.map(q=>q[0]);
   if(single){ctx.save();ctx.fillStyle=c;ctx.globalAlpha=.12;ctx.beginPath();p.forEach((q,k)=>{k?ctx.lineTo(X(q[0]),Y(q[3])):ctx.moveTo(X(q[0]),Y(q[3]))});
    for(let k=p.length-1;k>=0;k--)ctx.lineTo(X(p[k][0]),Y(p[k][1]));ctx.closePath();ctx.fill();ctx.restore()}
   line(p.map(q=>q[2]),ix,c,single?1.6:1.2,[2,3],single?1:.8)}
  if(showBot())line(C.bot_daily[id],null,c,single?1.6:1.1,[7,5],single?.9:.7);
  line(D.series[id][mode],null,c,single?2.4:1.7)})}
function render(){document.getElementById("cmpgrp").classList.toggle("dis",mode!=="real");
 leg.style.display=focus==="all"?"flex":"none";
 const k=document.getElementById("key");
 k.innerHTML=`<span><i class="kl"></i>Agent (keputusan subagent)</span>`+
  (showBot()?`<span><i class="kl" style="border-top-style:dashed"></i>Bot di seed ${D.seed} (nasib ekonomi sama)</span>`:"")+
  (showMc()?`<span><i class="kl" style="border-top-style:dotted"></i>Median bot ${C.mc_seeds} seed, jurusan sama</span>`+(focus!=="all"?`<span><i class="kb" style="background:${col(focus)};opacity:.2"></i>Rentang p10–p90 bot</span>`:""):"")+
  `<span><i class="kb" style="background:rgba(212,167,44,.35)"></i>Tekanan</span><span><i class="kb" style="background:rgba(207,34,46,.3)"></i>Resesi</span><span><i class="kb" style="background:rgba(207,34,46,.55)"></i>Krisis</span>`;
 [...document.querySelectorAll("#tbl tr.click")].forEach(tr=>tr.classList.toggle("sel",tr.dataset.id===focus));
 draw()}
cv.onmousemove=e=>{const r=cv.getBoundingClientRect(),x=e.clientX-r.left;let i=Math.round((x-PAD.l)/(W-PAD.l-PAD.r)*(n-1));
 if(i<0||i>=n){tip.style.display="none";return}draw();ctx.strokeStyle=css("--mut");ctx.setLineDash([]);ctx.beginPath();ctx.moveTo(X(i),PAD.t);ctx.lineTo(X(i),H-PAD.b);ctx.stroke();
 const age=Math.floor((new Date(D.dates[i])-new Date("2009-08-01"))/31557600000);
 let h=`<b>${D.dates[i]}</b> <span style="color:var(--mut)">· umur ${age}</span>`;
 if(focus==="all"){const rows=vis().map(id=>[id,D.series[id][mode][i]]).sort((a,b)=>b[1]-a[1]);
  h+=rows.map(([id,v])=>`<div class=r><span><span class=sw style="background:${col(id)}"></span> ${D.meta[id].name}</span><b>Rp${fmt(v)}</b></div>`).join("")}
 else{const id=focus,a=D.series[id][mode][i];h+=`<div class=r><span>Agent ${D.meta[id].name}</span><b>Rp${fmt(a)}</b></div>`;
  if(showBot()){const b=C.bot_daily[id][i];h+=`<div class=r><span>Bot seed sama</span><span>Rp${fmt(b)}</span></div>`}
  if(showMc()){const m=mcAt(id,i);if(m)h+=`<div class=r><span>Median ${C.mc_seeds} seed</span><span>Rp${fmt(m[1])}</span></div><div class=r><span style="color:var(--mut)">p10–p90</span><span style="color:var(--mut)">${fmt(m[0])} – ${fmt(m[2])}</span></div>`}}
 tip.innerHTML=h;tip.style.display="block";tip.style.left=Math.min(x+14,W-250)+"px";tip.style.top="16px"};
cv.onmouseleave=()=>{tip.style.display="none";draw()};window.onresize=draw;
// tabel umur 40
(function(){const t=document.getElementById("tbl");
 let h=`<tr><th>Nama</th><th>Jurusan</th><th>Agent</th>`+(hasBot?`<th>Bot seed sama</th><th>Agent vs bot</th>`:"")+(hasMc?`<th>Median bot ${C.mc_seeds} seed</th><th>p10 – p90</th><th>Persentil agent</th>`:"")+`<th>Bahagia</th></tr>`;
 const rows=ids.map(id=>{const a=D.series[id].real[n-1],b=hasBot?C.bot_daily[id][C.bot_daily[id].length-1]:null,m=hasMc?C.mc[D.meta[id].mkey]:null;
  const pct=m?Math.round(100*m.final.filter(v=>v<a).length/m.final.length):null;return {id,a,b,m,pct}}).sort((x,y)=>y.a-x.a);
 rows.forEach(r=>{const d=r.b?(r.a/r.b-1)*100:null;
  h+=`<tr class=click data-id="${r.id}"><td><span class=sw style="background:${col(r.id)}"></span> ${D.meta[r.id].name}</td><td>${D.meta[r.id].major}</td><td><b>Rp${fmt(r.a)}</b></td>`+
  (hasBot?`<td>Rp${fmt(r.b)}</td><td class="${d>=0?"pos":"neg"}">${d>=0?"+":""}${d.toFixed(0)}%</td>`:"")+
  (hasMc?`<td>Rp${fmt(r.m.p50[r.m.p50.length-1])}</td><td>${fmt(r.m.p10[r.m.p10.length-1])} – ${fmt(r.m.p90[r.m.p90.length-1])}</td><td>p${r.pct}</td>`:"")+
  `<td>${D.meta[r.id].happy==null?"—":Math.round(D.meta[r.id].happy)}</td></tr>`});
 t.innerHTML=h;t.querySelectorAll("tr.click").forEach(tr=>tr.onclick=()=>{setFocus(focus===tr.dataset.id?"all":tr.dataset.id);cv.scrollIntoView({behavior:"smooth",block:"center"})});
 document.getElementById("note").textContent=C?`Semua angka riil (rupiah 2027), kekayaan bersih di akhir Juli 2049. "Persentil agent" = posisi kekayaan agent di antara ${C.mc_seeds} bot sejurusan (p50 = sama dengan median). Klik baris (atau pilih di "Tampilkan") untuk melihat satu orang beserta pembandingnya. Bot di seed sama memakai aturan engine yang sama dengan run ini.`:"";})();
render();
</script></body></html>"""
