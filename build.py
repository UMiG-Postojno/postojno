#!/usr/bin/env python3
"""Buduje statyczną stronę Urzędu Miasta i Gminy Postojno do katalogu docs/."""
import calendar
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs")
os.makedirs(OUT, exist_ok=True)

CSS = """
/* VOICE  urzędowy deadpan: zwyczajna strona gminy, w której nic nie działa jak trzeba
   IDEA   typowa strona urzędu gminy z BIP-em, licznikiem odwiedzin i ramkami w kolumnie bocznej
   PICTURE herb gminy i aktualności; dziwność tylko w treści
   COLOUR biel, granat urzędowy, szare ramki, czerwień do komunikatów
   TYPE   Verdana/Tahoma, jak na prawdziwej stronie gminy
   LAYOUT nagłówek z herbem, poziome menu, treść + kolumna boczna; na telefonie jedna kolumna */
:root{color-scheme:light;--bg:#e9ecef;--paper:#fff;--ink:#1d1d1d;--muted:#555;--navy:#1f4a7c;--navy2:#163a62;--line:#c9ced4;--soft:#f3f5f7;--red:#b3261e}
*{box-sizing:border-box;min-width:0}
html{font-size:15px}
body{margin:0;background:var(--bg);color:var(--ink);font:1rem/1.6 Verdana,Tahoma,Geneva,sans-serif;overflow-x:clip}
a{color:var(--navy)}a:hover{color:var(--red)}
.wrap{max-width:1080px;margin:0 auto;background:var(--paper);box-shadow:0 0 0 1px var(--line)}
.topbar{display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px;align-items:center;padding:6px 16px;background:var(--soft);border-bottom:1px solid var(--line);font-size:.8rem;color:var(--muted)}
.topbar .tools{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.topbar button{font:inherit;font-size:.8rem;min-height:30px;padding:2px 10px;border:1px solid var(--line);background:#fff;color:var(--ink);cursor:pointer;border-radius:3px}
.topbar button:focus-visible,.nav a:focus-visible{outline:2px solid var(--red);outline-offset:2px}
header.head{display:flex;flex-wrap:wrap;align-items:center;gap:18px;padding:18px 16px;background:linear-gradient(#fff,#f2f5f9);border-bottom:4px solid var(--navy)}
header.head svg{flex:none}
.name small{display:block;font-size:.85rem;color:var(--muted)}
.name b{display:block;font:700 clamp(1.5rem,3.5vw,2.1rem)/1.1 Georgia,'Times New Roman',serif;color:var(--navy2)}
.search{margin-left:auto;display:flex;gap:6px}
.search input{font:inherit;font-size:16px;padding:6px 8px;border:1px solid var(--line);width:12em}
.search button{font:inherit;padding:6px 12px;border:1px solid var(--navy);background:var(--navy);color:#fff;cursor:pointer}
.nav{display:flex;flex-wrap:wrap;background:var(--navy)}
.nav a{color:#fff;text-decoration:none;padding:11px 16px;font-size:.9rem;border-right:1px solid var(--navy2)}
.nav a:hover,.nav a.on{background:var(--navy2);color:#fff}
.crumbs{padding:8px 16px;font-size:.8rem;color:var(--muted);border-bottom:1px solid var(--line)}
.grid{display:grid;grid-template-columns:minmax(0,1fr) 270px;gap:24px;padding:20px 16px 28px}
main h1{font:700 1.6rem/1.2 Georgia,'Times New Roman',serif;color:var(--navy2);margin:0 0 14px;padding-bottom:8px;border-bottom:1px solid var(--line)}
main h2{font-size:1.1rem;color:var(--navy2);margin:22px 0 8px}
.news{border-bottom:1px dotted var(--line);padding:14px 0}
.news h2{margin:0 0 4px;font-size:1.15rem}
.meta{font-size:.8rem;color:var(--muted);margin-bottom:6px}
.more{font-size:.85rem}
.lead{font-weight:700}
.sign{text-align:right;font-style:italic;margin-top:14px}
aside .box{border:1px solid var(--line);margin-bottom:16px;font-size:.88rem}
aside .box h3{margin:0;padding:7px 10px;background:var(--navy);color:#fff;font-size:.85rem;font-weight:700}
aside .box div{padding:10px}
aside .alert h3{background:var(--red)}
.cal{width:100%;border-collapse:collapse;text-align:center;font-size:.8rem}
.cal th,.cal td{padding:3px 0}
.cal th{color:var(--muted);font-weight:400}
.cal .thu{color:#999;text-decoration:line-through}
.cal .today{background:var(--navy);color:#fff;font-weight:700}
.counter{font:700 1.3rem/1 'Courier New',monospace;letter-spacing:3px;background:#111;color:#7CFC00;padding:6px 8px;display:inline-block}
table.t{border-collapse:collapse;width:100%;font-size:.9rem}
table.t th,table.t td{border:1px solid var(--line);padding:7px 9px;text-align:left;vertical-align:top}
table.t th{background:var(--soft)}
.scroll{overflow-x:auto}
.red{background:#111;color:#111;user-select:none;padding:0 2px}
.note{background:#fff8e1;border:1px solid #e6d38a;padding:10px 12px;font-size:.9rem;margin:14px 0}
.doc{border:1px solid var(--line);padding:18px 20px;font-family:'Courier New',monospace;font-size:.9rem;background:#fcfbf7}
footer{border-top:4px solid var(--navy);background:var(--soft);padding:16px;font-size:.8rem;color:var(--muted);display:grid;grid-template-columns:repeat(auto-fit,minmax(14em,1fr));gap:12px}
footer details summary{cursor:pointer;color:var(--navy)}
.err{text-align:center;padding:30px 10px}
.poster{margin:18px 0;text-align:center}.poster img{max-width:100%;width:420px;height:auto;border:1px solid var(--line);box-shadow:0 2px 6px rgba(0,0,0,.15)}.poster figcaption{font-size:.8rem;color:var(--muted);margin-top:6px}
.pager{display:flex;flex-wrap:wrap;justify-content:space-between;gap:10px;margin-top:22px;padding-top:12px;border-top:1px solid var(--line);font-size:.88rem}
.arch li{margin:6px 0}.num{color:var(--muted);font-size:.8rem}
.doc p{margin:0 0 10px}.status{display:inline-block;font-size:.8rem;padding:1px 8px;border:1px solid var(--line);background:var(--soft)}
ol.steps li{margin:4px 0}
.err .code{font:700 clamp(3.5rem,10vw,6rem)/1 Georgia,serif;color:var(--line)}
body.fog .wrap{filter:blur(1.4px) contrast(.75) brightness(1.08)}
#fogmsg{display:none;position:fixed;left:50%;top:16px;transform:translateX(-50%);z-index:20;background:#fff;border:1px solid var(--line);padding:10px 14px;font-size:.85rem;max-width:calc(100% - 32px);box-shadow:0 2px 8px rgba(0,0,0,.2)}
body.fog #fogmsg{display:block}
#closed{position:fixed;inset:0;z-index:30;background:rgba(233,236,239,.97);display:none;align-items:center;justify-content:center;padding:16px;text-align:center}
#closed.show{display:flex}
#closed div{background:#fff;border:1px solid var(--line);padding:28px;max-width:30em}
#closed a{font-size:.8rem;color:var(--muted)}

/* --- mild 2000s --- */
body{background:#c9d6e3 repeating-linear-gradient(45deg,rgba(255,255,255,.18) 0 2px,transparent 2px 6px);font-size:13px}
html{font-size:13px}
.wrap{max-width:900px;margin:14px auto;border:1px solid #7f9db9;box-shadow:0 0 12px rgba(0,0,0,.25)}
header.head{background:linear-gradient(#ffffff,#dbe6f3 70%,#c5d6ea);border-bottom:3px solid #2b5797}
.name b{color:#1c3f75;text-shadow:1px 1px 0 #fff}
.nav{background:linear-gradient(#4a7cc0,#2b5797 55%,#1f4a85);border-top:1px solid #7ea4d9;padding:0 6px}
.nav a{border-right:1px solid #1c3f75;box-shadow:inset 1px 0 0 rgba(255,255,255,.25);font-weight:700;font-size:12px;padding:8px 14px}
.nav a:hover,.nav a.on{background:linear-gradient(#f7c766,#e8a317);color:#1d1d1d}
.topbar{background:linear-gradient(#f4f7fb,#e3eaf3);font-size:11px}
.topbar button{background:linear-gradient(#ffffff,#dfe7f1);border:1px solid #7f9db9;border-radius:2px;min-height:22px;font-size:11px}
.search input{border:1px solid #7f9db9;font-size:12px;padding:3px 5px}
.search button{background:linear-gradient(#5b8cd0,#2b5797);border:1px solid #1c3f75;border-radius:2px;padding:3px 10px;font-size:12px}
aside .box{border:1px solid #9db3cf;background:#f6f9fc;border-radius:4px;overflow:hidden}
aside .box h3{background:linear-gradient(#5f8fcf,#2f5d9e);font-size:12px;padding:5px 8px}
aside .box h3::before{content:"» ";color:#f7c766}
aside .alert h3{background:linear-gradient(#e0533f,#b3261e)}
main h1{font-family:Verdana,Tahoma,sans-serif;font-size:18px;color:#1c3f75;border-bottom:2px solid #f0b43c}
.news h2{font-size:14px}
.news h2 a{color:#1c3f75}
a{color:#0645ad}a:visited{color:#5a3696}
.news{border-bottom:1px dashed #b8c7da}

footer{background:linear-gradient(#e3eaf3,#cfdbea);border-top:3px solid #2b5797;font-size:11px}
.badges{display:flex;gap:6px;flex-wrap:wrap;margin-top:6px}
.badges span,.badges button{display:inline-block;width:88px;height:31px;border:1px solid #555;font:bold 9px/1.1 Verdana,sans-serif;padding:3px;box-sizing:border-box;text-align:center}
.counter{background:#000;color:#ff3b3b;font-size:15px}

@media(max-width:760px){.grid{grid-template-columns:minmax(0,1fr)}.search{margin-left:0;width:100%}.search input{flex:1}}
@media(max-width:600px){html{font-size:14px}.nav a{padding:10px 12px}}
/* --- ukryta wersja z 31.12.1999 (klik w przycisk ROK 2000 READY) --- */
html.y2k body{background:repeating-linear-gradient(0deg,rgba(204,170,90,.18) 0 1px,transparent 1px 22px),repeating-linear-gradient(90deg,rgba(204,170,90,.18) 0 1px,transparent 1px 22px) #fffbe0;font:14px/1.45 'Times New Roman',Times,serif;color:#000}
html.y2k{font-size:14px}
html.y2k .wrap{max-width:800px;margin:12px auto;border:4px ridge #c0c0c0;box-shadow:none;background:#fff;display:grid;grid-template-columns:170px minmax(0,1fr)}
html.y2k .topbar{grid-column:1/-1;background:#000080;color:#ffff00;font:11px Arial,sans-serif;border-bottom:2px solid #ffcc00}
html.y2k .topbar a{color:#ffff00}
html.y2k .topbar button{background:#d4d0c8;border:2px outset #ffffff;border-radius:0;color:#000;font:11px Arial,sans-serif;min-height:20px}
html.y2k header.head{grid-column:1/-1;background:linear-gradient(90deg,#002a80,#0057c8 60%,#2a8cff);border-bottom:4px double #ffcc00;padding:12px}
html.y2k .name small{color:#cfe0ff;font:11px Arial,sans-serif}
html.y2k .name b{font:italic 900 30px/1.1 'Arial Black',Arial,sans-serif;letter-spacing:-.5px;background:linear-gradient(#fff6a0,#ffd400 45%,#ff7a00 55%,#ff2400);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(2px 2px 0 #001a4d);transform:skewX(-6deg);display:inline-block;padding-right:6px;text-shadow:none}
html.y2k .search input{border:2px inset #d4d0c8;border-radius:0;font:12px Arial,sans-serif}
html.y2k .search button{background:#d4d0c8;color:#000;border:2px outset #fff;border-radius:0;font:bold 12px Arial,sans-serif}
html.y2k .crumbs{grid-column:1/-1;background:#ffffcc;border-bottom:1px solid #999;font:11px Arial,sans-serif}
html.y2k #sres{grid-column:1/-1}
html.y2k .nav{grid-column:1;grid-row:5;display:flex;flex-direction:column;align-self:stretch;background:#c0c0c0;padding:8px 6px;gap:5px;border-right:2px groove #fff}
html.y2k .nav a{background:linear-gradient(#f2f2f2,#b5b5b5);border:3px outset #e0e0e0;color:#000080;font:bold 12px Arial,sans-serif;padding:5px 7px;box-shadow:none}
html.y2k .nav a::before{content:"► ";color:#cc0000}
html.y2k .nav a.on,html.y2k .nav a:hover{border-style:inset;background:#ffff99;color:#cc0000}
html.y2k .grid{grid-column:2;grid-row:5;grid-template-columns:minmax(0,1fr) 190px;gap:12px;padding:12px}
html.y2k main h1{font:bold 22px 'Times New Roman',serif;color:#cc0000;border-bottom:3px groove #c0c0c0;padding-bottom:4px}
html.y2k .news{border-bottom:2px groove #e0e0e0}
html.y2k .news h2{font:bold 16px Arial,sans-serif}
html.y2k .news h2 a{color:#0000ee;text-decoration:underline !important}
html.y2k .meta{font:italic 11px Arial,sans-serif;color:#666}
html.y2k a{color:#0000ee}
html.y2k a:visited{color:#551a8b}
html.y2k a:hover{color:#ff0000}
html.y2k aside .box{border:2px outset #d4d0c8;border-radius:0;background:#fffff0;font:12px Arial,sans-serif}
html.y2k aside .box h3{background:#000080;font:bold 11px Arial,sans-serif;padding:4px 6px}
html.y2k aside .box h3::before{content:"■ ";color:#ffcc00}
html.y2k aside .alert h3{background:#cc0000}
html.y2k .cal .today{background:#cc0000}
html.y2k .counter{background:#000;color:#00ff00;font:bold 16px 'Courier New',monospace;border:2px inset #888}
html.y2k footer{grid-column:1/-1;grid-row:6;background:#000080;color:#e0e8ff;border-top:4px double #ffcc00;font:11px Arial,sans-serif}
html.y2k footer a{color:#ffff66}
html.y2k footer a:visited{color:#ffcc66}
html.y2k footer details summary{color:#ffff66}
html.y2k .oldnote{font:11px Arial,sans-serif;margin:0 0 6px}
html.y2k .badges span{color:#000}
html.y2k footer .badges span:nth-child(2){color:#fff}
@media(max-width:760px){html.y2k .wrap{display:block}
html.y2k footer{display:grid}
html.y2k .nav{flex-direction:row;flex-wrap:wrap}
html.y2k .nav a::before{content:""}
html.y2k .grid{grid-template-columns:minmax(0,1fr)}}
.oldnote{display:none}
html.y2k .oldnote{display:block}
.y2kbtn{cursor:pointer;font:inherit}

"""

HERB = """<svg width="72" height="86" viewBox="0 0 72 86" role="img" aria-label="Herb Gminy Postojno">
<path d="M4 4h64v40c0 22-16 34-32 40C20 78 4 66 4 44z" fill="#2b5fa3" stroke="#163a62" stroke-width="2"/>
<g fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" opacity=".92">
<path d="M12 16q6-5 12 0t12 0t12 0t12 0"/><path d="M12 25q6-5 12 0t12 0t12 0t12 0"/></g>
<rect x="22" y="36" width="28" height="30" fill="#fff"/><rect x="22" y="36" width="28" height="8" fill="#b3261e"/>
<text x="36" y="61" text-anchor="middle" font-family="Georgia,serif" font-size="15" font-weight="700" fill="#1d1d1d">31</text>
</svg>"""

NAV = [
    ("index.html", "Aktualności"),
    ("urzad.html", "Urząd"),
    ("rada.html", "Rada Miejska"),
    ("mieszkancy.html", "Dla mieszkańca"),
    ("bip.html", "BIP"),
    ("403.html#wybory", "Wybory"),
    ("kontakt.html", "Kontakt"),
]


def calendar_html():
    cal = calendar.Calendar(firstweekday=0)
    rows = []
    for week in cal.monthdayscalendar(1999, 12):
        cells = []
        for i, d in enumerate(week):
            if d == 0:
                cells.append("<td></td>")
            elif d == 31:
                cells.append(f'<td class="today">{d}</td>')
            elif i == 3:
                cells.append(f'<td class="thu">{d}</td>')
            else:
                cells.append(f"<td>{d}</td>")
        rows.append("<tr>" + "".join(cells) + "</tr>")
    head = "".join(f"<th>{d}</th>" for d in ["Pn", "Wt", "Śr", "Cz", "Pt", "So", "Nd"])
    return f'<table class="cal" aria-label="Grudzień 1999"><tr>{head}</tr>{"".join(rows)}</table>'


SIDEBAR = f"""<aside>
<div class="box alert"><h3>Komunikat</h3><div id="kom">W związku z awarią czwartku czwartek zostanie odpracowany w niedzielę w godz. 6.00–22.00.</div></div>
<div class="box"><h3>Kalendarz</h3><div><p style="margin:0 0 6px;text-align:center"><b>Grudzień 1999</b></p>{calendar_html()}</div></div>
<div class="box"><h3>Pogoda</h3><div>Mgła. Widoczność: według potrzeb Urzędu.</div></div>
<div class="box"><h3>Liczba mieszkańców</h3><div><b>2 417</b><br><span style="font-size:.8rem;color:#555">Stan ewidencyjny: 2 418. Różnicę prosimy zgłaszać w pokoju 13.</span></div></div>
<div class="box"><h3>Licznik odwiedzin</h3><div>Jesteś naszym gościem nr<br><span class="counter" id="cnt">001999</span></div></div>
</aside>"""

FOOTER = """<footer>
<div><b>Urząd Miasta i Gminy Postojno</b><br>ul. Urzędowa 1, 05-999 Postojno<br>Tel. (0-22) 000-00-00 (nieczynny w czwartki)<br>E-mail: w trakcie nadawania</div>
<div><a href="404.html">Deklaracja dostępności</a><br><a href="nota-prawna.html">Nota prawna</a><br><a href="404.html">Mapa strony</a><br><a href="403.html#rodo">Klauzula informacyjna RODO</a></div>
<div><details><summary>Polityka cookies</summary>Gmina nie używa ciasteczek. Ciasteczka używają gminy.</details><p class="oldnote">Najlepiej oglądać w Internet Explorer 5.0 w rozdzielczości 800×600.<br><a href="404.html">Dodaj do Ulubionych</a> | <a href="404.html">Ustaw jako stronę startową</a> | <a href="404.html">Księga gości</a></p><div class="badges"><button type="button" class="y2kbtn" id="y2k" aria-label="ROK 2000 READY" style="width:88px;height:31px;border:1px solid #555;background:#ffcc00;color:#000;font:bold 9px/1.1 Verdana,sans-serif;padding:3px">ROK 2000<br>READY ✓</button><span style="background:#2b5797;color:#fff">IE 5.0<br>800×600</span><span style="background:#e8e8e8">STRONA<br>W BUDOWIE</span></div>© Urząd Miasta i Gminy Postojno 1999. Ostatnia aktualizacja strony: <span id="upd">31.12.1999</span></div>
<div style="grid-column:1/-1;border-top:1px solid var(--line);padding-top:10px">Serwis ma charakter satyryczny. Gmina Postojno, jej mieszkańcy, urzędnicy i mgła są fikcyjni. Wszelka zbieżność z rzeczywistością jest przypadkowa i podlega zgłoszeniu w pokoju 13.</div>
</footer>"""

SCRIPT_COMMON = """
{
const $=s=>document.querySelector(s);
const store={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
const n=(parseInt(store.get('zb-visits')||'0',10)||0)+1;store.set('zb-visits',String(n));
const cnt=$('#cnt');if(cnt)cnt.textContent=String(1998+n).padStart(6,'0');
const upd=$('#upd');if(upd){const d=new Date();upd.textContent='31.12.1999 ('+d.toLocaleDateString('pl-PL')+')';}
let size=15;document.querySelectorAll('[data-fs]').forEach(b=>b.addEventListener('click',()=>{size=+b.dataset.fs;document.documentElement.style.fontSize=size+'px';}));
const fogBtn=$('#fogbtn');if(fogBtn)fogBtn.addEventListener('click',()=>{document.body.classList.toggle('fog');fogBtn.setAttribute('aria-pressed',document.body.classList.contains('fog'));});
const fogOff=$('#fogoff');if(fogOff)fogOff.addEventListener('click',e=>{e.preventDefault();document.body.classList.remove('fog');});
const sf=$('#search');if(sf)sf.addEventListener('submit',e=>{e.preventDefault();const q=$('#q').value.trim();const r=$('#sres');r.hidden=false;r.textContent=q?'Wyniki wyszukiwania dla „'+q+'”: 0. Nie znaleziono również innych wyników.':'Prosimy wpisać szukaną frazę. Pustych fraz Urząd nie wyszukuje od 1999 r.';});
const kom=$('#kom');if(kom){const d=(new Date().getDay()+3)%7;const ago=['','W dniu wczorajszym','Przedwczoraj','3 dni temu','4 dni temu','5 dni temu','6 dni temu'];
const tail=['Trwa awaria czwartku. Prosimy zachować spokój i nie korzystać z czwartku do odwołania.',' wystąpiła awaria czwartku. Czwartek zostanie odpracowany w niedzielę w godz. 6.00–22.00.',' wystąpiła awaria czwartku. Czwartek zostanie odpracowany w niedzielę w godz. 6.00–22.00.',' wystąpiła awaria czwartku. Odpracowanie czwartku trwa dziś w godz. 6.00–22.00. Prosimy nie przeszkadzać.',' wystąpiła awaria czwartku. Odpracowanie czwartku zostało przełożone na najbliższą niedzielę.',' wystąpiła awaria czwartku. Odpracowanie czwartku zostało przełożone na najbliższą niedzielę.',' wystąpiła awaria czwartku. Uprzejmie informujemy, że jutro wystąpi kolejny czwartek. Za ewentualną awarię nie przepraszamy.'];
kom.textContent=ago[d]+tail[d];}
const y2k=$('#y2k');if(y2k)y2k.addEventListener('click',()=>{const on=document.documentElement.classList.toggle('y2k');store.set('zb-y2k',on?'1':'0');});
const closed=$('#closed');let seen=false;try{seen=sessionStorage.getItem('zb-thu')==='1'}catch(e){}
if(closed&&new Date().getDay()===4&&!seen){closed.classList.add('show');$('#goon').addEventListener('click',e=>{e.preventDefault();closed.classList.remove('show');try{sessionStorage.setItem('zb-thu','1')}catch(err){}});}
}
"""


def page(fname, title, crumb, body, active=None, extra_script="", sidebar=True):
    nav = "".join(
        f'<a href="{h}"{" class=on" if h == active else ""}>{t}</a>' for h, t in NAV
    )
    side = SIDEBAR if sidebar else ""
    grid_style = "" if sidebar else ' style="grid-template-columns:minmax(0,1fr)"'
    html = f"""<!DOCTYPE html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<script>try{{if(localStorage.getItem("zb-y2k")==="1")document.documentElement.classList.add("y2k")}}catch(e){{}}</script>
<style>{CSS}</style>
</head>
<body>
<div id="closed" role="dialog" aria-label="Strona nieczynna"><div><p><b>Strona internetowa Urzędu Miasta i Gminy Postojno jest nieczynna w czwartki.</b></p><p>Zapraszamy w piątek.</p><a href="#" id="goon">Kontynuuj mimo to (niezalecane)</a></div></div>
<div id="fogmsg">Wersja kontrastowa została zastąpiona wersją mglistą zgodnie z uchwałą nr XII/4/99. <a href="#" id="fogoff">Wyłącz</a></div>
<div class="wrap">
<div class="topbar"><span>Dziś jest: piątek, 31 grudnia 1999 r., godz. 23:59</span>
<span class="tools">Rozmiar tekstu: <button data-fs="15" aria-label="Tekst normalny">A</button><button data-fs="17" aria-label="Tekst większy">A+</button><button data-fs="19" aria-label="Tekst największy">A++</button>
<button id="fogbtn" aria-pressed="false">Wersja kontrastowa</button> <a href="bip.html">BIP</a></span></div>
<header class="head">{HERB}<div class="name"><small>Oficjalna strona internetowa</small><b>Urząd Miasta i Gminy Postojno</b><small>Gmina miejsko-wiejska</small></div>
<form class="search" id="search" role="search"><label for="q" style="position:absolute;left:-9999px">Szukaj</label><input id="q" type="search" placeholder="Szukaj w serwisie"><button>Szukaj</button></form></header>
<nav class="nav" aria-label="Menu główne">{nav}</nav>
<div class="crumbs">Jesteś tutaj: <a href="index.html">Strona główna</a> › {crumb}</div>
<p id="sres" class="note" hidden style="margin:12px 16px 0"></p>
<div class="grid"{grid_style}><main>{body}</main>{side}</div>
{FOOTER}
</div>
<script>{SCRIPT_COMMON}{extra_script}</script>
</body>
</html>"""
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(html)



# ---------- stałe podstrony ----------
# ---------- urzad.html ----------
URZAD = """<h1>Urząd</h1>
<h2>Godziny pracy Urzędu</h2>
<div class="scroll"><table class="t"><tr><th>Dzień</th><th>Godziny</th></tr>
<tr><td>Poniedziałek</td><td>7.30–15.30</td></tr>
<tr><td>Wtorek</td><td>7.30–15.30</td></tr>
<tr><td>Środa</td><td>7.30–15.30</td></tr>
<tr><td>Czwartek</td><td>nieczynne</td></tr>
<tr><td>Piątek</td><td>7.30–15.30</td></tr>
<tr><td>Sobota</td><td>—</td></tr>
<tr><td>Niedziela</td><td>6.00–22.00 (odpracowanie czwartku)</td></tr></table></div>
<h2>Kierownictwo</h2>
<div class="scroll"><table class="t"><tr><th>Funkcja</th><th>Imię i nazwisko</th><th>Uwagi</th></tr>
<tr><td>Burmistrz Miasta i Gminy (p.o.)</td><td>Ryszard Lipski</td><td>Pełniący obowiązki od 1999 r.</td></tr>
<tr><td>Zastępca Burmistrza ds. zwalczania decyzji Burmistrza</td><td>Leon Bednarczyk</td><td>Przyjmuje w godzinach pracy Burmistrza</td></tr>
<tr><td>Sekretarz Gminy</td><td>Józef Pawlak</td><td>W trakcie przeszkolenia</td></tr>
<tr><td>Wójt Honorowy</td><td>Stefan Ostaszewski</td><td>Przyjmuje wyłącznie weta</td></tr></table></div>
<h2>Wydziały</h2>
<div class="scroll"><table class="t"><tr><th>Wydział</th><th>Pokój</th><th>Kierownik</th></tr>
<tr><td>Wydział Ewidencji Mieszkańców</td><td>13 (wejście od podwórza)</td><td>Krystyna Bielak</td></tr>
<tr><td>Wydział Kalendarza i Dni Tygodnia</td><td>4</td><td>wakat</td></tr>
<tr><td>Wydział Klimatu i Spraw Wilgotnych</td><td>2</td><td>Danuta Mazurek</td></tr>
<tr><td><a href="403.html#wydzial-9">Wydział nr 9</a></td><td>—</td><td>—</td></tr></table></div>
<h2>Sołectwa</h2>
<div class="scroll"><table class="t"><tr><th>Sołectwo</th><th>Sołtys</th><th>Uwagi</th></tr>
<tr><td>Wilgocin</td><td>Tadeusz Krawczyk</td><td>Sołtys przyjmuje w świetlicy wiejskiej, gdy nie ma mgły. Przystanek PKS „Wilgocin – pętla”.</td></tr>
<tr><td>Oparowo</td><td>wakat</td><td>Wybory sołtysa odbędą się po zgłoszeniu kandydata, który zgłosi się do wyborów.</td></tr>
<tr><td>Mgliszewo</td><td>Irena Dziedzic</td><td>Sołectwo widoczne na mapie wyłącznie w pogodne dni.</td></tr></table></div>
<div class="note"><b>Ogłoszenie administracji budynku.</b> W dniu jutrzejszym w godz. 7.00–9.00 myte będą podłogi na parterze. Prosimy nie chodzić po mokrym. Podłogi na drugim piętrze nie będą myte, ponieważ budynek ma jedno piętro.<br><i>W. Rogala, woźny</i></div>
<p style="font-size:.85rem;color:#555">W pokoju 13 światło pozostaje zapalone przez całą dobę. Nie chodzi o pracowników.</p>"""

# ---------- rada.html ----------
RADA = """<h1>Rada Miejska</h1>
<p>Rada Miejska w Postojnie obraduje w sali obrad Urzędu, wyposażonej w jedno okno i jedne drzwi. Radni zrzeszeni są w Klubie przy Oknie i Klubie przy Drzwiach.</p>
<h2>Skład Rady</h2>
<div class="scroll"><table class="t"><tr><th>Radny</th><th>Klub</th></tr>
<tr><td>Zenon Bartoszek</td><td>przy Oknie</td></tr>
<tr><td>Teresa Wilkosz</td><td>przy Drzwiach</td></tr>
<tr><td>Marian Tomala</td><td>przy Oknie (do przerwy), przy Drzwiach (po przerwie)</td></tr>
<tr><td>Halina Gierczak</td><td>przy tym, który ma większość</td></tr>
<tr><td>Edward Kulesza</td><td>przy ścianie</td></tr>
<tr><td><span class="red">Xxxxxx Xxxxxxx</span></td><td>krzesło nr 7</td></tr></table></div>
<p style="font-size:.85rem;color:#555">Skład klubów aktualizowany jest po każdej sesji. Ostatnia aktualizacja: w trakcie sesji.</p>
<h2>Transmisja sesji</h2>
<div style="background:#111;color:#ccc;aspect-ratio:16/9;max-width:560px;display:flex;align-items:center;justify-content:center;text-align:center;padding:16px;font-size:.9rem">Transmisja niedostępna.<br>Sesja trwa.</div>
<h2>Najbliższa sesja</h2>
<p>31 grudnia 1999 r., godz. 23.00 (w toku).</p>
<p><a href="bip.html">Uchwały Rady Miejskiej »</a></p>"""


# ---------- 403.html ----------
E403 = """<div class="err"><div class="code">403</div>
<h1 style="border:0">Odmowa dostępu</h1>
<p>Wymagany poziom dostępu: <b>4</b>. Twój poziom dostępu: <b>nie dotyczy</b>.</p>
<p id="why">Dostęp ograniczony decyzją Wydziału nr 9.</p>
<p style="font-size:.85rem;color:#555">Decyzja nie wymaga uzasadnienia. Uzasadnienie jest dostępne w Wydziale nr 9.</p>
<p><a href="index.html">« Powrót do strony głównej</a></p></div>"""
E403_JS = """
{const why={
 'wybory':'Materiały wyborcze zostaną udostępnione po wyborach. Wybory odbędą się po ogłoszeniu wyników.',
 'komunikat':'Pełna treść komunikatu dostępna wyłącznie w czwartek.',
 'mgla':'Treść została udostępniona mgle. Mgła udostępni ją mieszkańcom według własnego uznania.',
 'wydzial-9':'Wydział nr 9 jest zamknięty. Informacja o zamknięciu Wydziału nr 9 jest dostępna w Wydziale nr 9.',
 'sprawa-0':'Dostęp do sprawy nr 0 ograniczony decyzją Wydziału nr 9. Status sprawy: zamknięta w dniu złożenia.',
 'oswiadczenia':'Oświadczenia majątkowe są jawne. Dostęp do jawnych dokumentów wymaga poziomu dostępu 4.',
 'bip':'Dokument w trakcie zaczerniania.',
 'druk':'Druk wydawany wyłącznie w pokoju 13. Pokój 13 nie wydaje druków osobom, które nie zgłosiły nadwyżki.',
 'rodo':'Administratorem Twoich danych jest Urząd Miasta i Gminy Postojno. Pozostałe informacje stanowią dane osobowe Administratora.'};
const el=document.getElementById('why'),def=el.textContent;const upd=()=>{const h=location.hash.slice(1);el.textContent=why[h]||def;};upd();addEventListener('hashchange',upd);}
"""

# ---------- 404.html ----------
E404 = """<div class="err"><div class="code">404</div>
<h1 style="border:0">Strona nie istnieje</h1>
<p>Strona nie istnieje od 31 grudnia 1999 r., godz. 23:59. Wcześniej również nie istniała.</p>
<p>W przypadku odnalezienia strony prosimy o jej zwrot do Urzędu Miasta i Gminy (pokój 13).</p>
<p style="font-size:.85rem;color:#555" id="again"></p>
<p><a href="index.html">« Powrót do strony głównej</a></p></div>"""
E404_JS = """
{let n=0;try{n=(+(sessionStorage.getItem('zb-404')||0))+1;sessionStorage.setItem('zb-404',String(n))}catch(e){}
const a=document.getElementById('again');
if(n===2)a.textContent='Odwiedzasz nieistniejącą stronę po raz drugi. Wizyta została odnotowana.';
else if(n>=3)a.textContent='Wydział Ewidencji uprzejmie prosi o zaprzestanie odwiedzania nieistniejących stron. Liczba odwiedzin: '+n+'.';}
"""

# ---------- kontakt.html ----------
KONTAKT = """<h1>Formularz kontaktowy</h1>
<p>Urząd Miasta i Gminy Postojno zaprasza mieszkańców do kontaktu za pośrednictwem formularza. Szacowany czas odpowiedzi: <b id="eta">14</b> dni roboczych. Prosimy nie przesyłać załączników większych niż 1,44 MB.</p>
<form id="cf" novalidate style="max-width:560px">
<style>
#cf label{display:block;font-weight:700;margin:14px 0 4px;font-size:.9rem}
#cf input[type=text],#cf input[type=email],#cf select,#cf textarea{width:100%;font:inherit;font-size:16px;padding:8px;border:1px solid var(--line);background:#fff}
#cf :disabled{background:#eee;color:#888}
#cf .chk{display:flex;gap:8px;align-items:flex-start;font-weight:400;margin:10px 0}
#cf .chk input{margin-top:5px}
#terms{height:170px;overflow-y:auto;border:1px solid var(--line);padding:10px 12px;font-size:.82rem;background:var(--soft);margin-top:14px}
#terms p{margin:0 0 8px}
#send{margin-top:16px;font:inherit;padding:10px 22px;min-height:44px;background:var(--navy);color:#fff;border:0;cursor:pointer;position:relative;left:0;transition:left .25s}
#send:disabled{background:#9aa7b6;cursor:not-allowed}
.step{display:none}.step.show{display:block}
.bar{height:16px;border:1px solid var(--line);margin:14px 0 6px;background:#fff}
.bar i{display:block;height:100%;width:0;background:var(--navy)}
</style>
<label for="topic">Czego dotyczy problem? *</label>
<select id="topic">
<option value="">— wybierz —</option>
<option>Nadwyżka sąsiadów</option>
<option>Mgła w lokalu bez skierowania</option>
<option>Utracony czwartek</option>
<option>Uchwała, której nie mogę znaleźć</option>
<option>Problem, którego nie umiem nazwać</option>
<option disabled>Inne (niedostępne)</option>
</select>
<div class="step" id="s1">
<div id="terms" tabindex="0" aria-label="Warunki kontaktu">
<p><b>WARUNKI KONTAKTU Z URZĘDEM MIASTA I GMINY POSTOJNO</b></p>
<p>§ 1. Kontakt z Urzędem jest dobrowolny, z zastrzeżeniem § 4.</p>
<p>§ 2. Zgłoszenie uznaje się za złożone z chwilą jego przyjęcia. Zgłoszenie uznaje się za przyjęte z chwilą jego złożenia.</p>
<p>§ 3. Urząd nie odpowiada na zgłoszenia dotyczące spraw, które nie istnieją. Ustalenie, czy sprawa istnieje, następuje po rozpatrzeniu zgłoszenia.</p>
<p>§ 4. Mieszkaniec zobowiązany jest do kontaktu z Urzędem w przypadku stwierdzenia nadwyżki, niedoboru lub mgły.</p>
<p>§ 5. Zgłoszenia złożone w czwartek rozpatruje się w czwartek.</p>
<p>§ 6. W sprawach nieuregulowanych niniejszymi Warunkami stosuje się przepisy § 7.</p>
<p style="color:#888">— koniec dokumentu —</p>
</div>
<label for="q1">Zgodnie z § 7 Warunków kontaktu, ile czwartków przysługuje mieszkańcowi w miesiącu? *</label>
<select id="q1"><option value="">— wybierz odpowiedź —</option><option>Cztery</option><option>Pięć</option><option>Zależy od miesiąca</option><option value="x">§ 7 nie istnieje</option></select>
<p id="q1res" class="note" hidden></p>
</div>
<div class="step" id="s2">
<label class="chk"><input type="checkbox" id="c1"> Potwierdzam, że zapoznałem(-am) się z Warunkami kontaktu w całości, łącznie z § 7.</label>
<label class="chk step" id="c2wrap"><input type="checkbox" id="c2"> Potwierdzam powyższe potwierdzenie.</label>
</div>
<label for="nm">Imię i nazwisko *</label><input type="text" id="nm" disabled autocomplete="off">
<label for="em">Adres e-mail *</label><input type="email" id="em" disabled autocomplete="off">
<label for="msg">Treść zgłoszenia *</label><textarea id="msg" rows="5" disabled></textarea>
<button id="send" disabled>Wyślij</button>
<div id="prog" hidden><div class="bar"><i id="pbar"></i></div><p id="ptxt" style="font-size:.85rem;margin:0">Wysyłanie zgłoszenia…</p></div>
<div id="done" class="note" hidden><p style="margin-top:0"><b>Ten problem nie istnieje.</b></p><p>W razie wątpliwości prosimy o wypełnienie <a href="kontakt.html">formularza kontaktowego</a>.</p><p style="margin-bottom:0">Numer sprawy: <b>0</b>. <a href="403.html#sprawa-0">Sprawdź status sprawy »</a></p></div>
</form>
<p style="font-size:.85rem;color:#555;margin-top:24px">Pola oznaczone * są wymagane. Pola nieoznaczone * również są wymagane.</p>"""
KONTAKT_JS = """
{const $=s=>document.getElementById(s);
let eta=14;const bump=()=>{eta+=7;$('eta').textContent=eta;};
const show=id=>$(id).classList.add('show');
$('topic').addEventListener('change',e=>{bump();if(e.target.value){show('s1');}});
$('q1').addEventListener('change',e=>{bump();const r=$('q1res');if(!e.target.value){r.hidden=true;return;}r.hidden=false;
 r.textContent=e.target.value==='x'?'Odpowiedź prawidłowa. Prosimy potwierdzić zapoznanie się z § 7.':'Odpowiedź została przyjęta do wiadomości.';show('s2');});
$('c1').addEventListener('change',e=>{bump();$('c2wrap').classList.toggle('show',e.target.checked);if(!e.target.checked){$('c2').checked=false;lock(true);}});
const lock=v=>{['nm','em','msg','send'].forEach(i=>$(i).disabled=v);};
$('c2').addEventListener('change',e=>{bump();lock(!e.target.checked);});
let dodged=false;const send=$('send');
send.addEventListener('mouseenter',()=>{if(!dodged&&!send.disabled){dodged=true;send.style.left='48px';}});
$('cf').addEventListener('submit',e=>{e.preventDefault();if(send.disabled)return;
 send.disabled=true;$('prog').hidden=false;let p=0;
 const t=setInterval(()=>{p=Math.min(99,p+Math.ceil(Math.random()*9));$('pbar').style.width=p+'%';$('ptxt').textContent='Wysyłanie zgłoszenia… '+p+'%';
  if(p>=99){clearInterval(t);setTimeout(()=>{$('prog').hidden=true;$('done').hidden=false;['topic','q1','c1','c2'].forEach(i=>$(i).disabled=true);},2200);}},180);});}
"""



# =====================================================================
#  TREŚCI STRONY
#  Jak dodawać nowe rzeczy (wszystko poniżej to zwykłe listy Pythona):
#  - Obrazki (plakaty) wrzucaj do folderu obrazy/; trafią na stronę same.
#  - AKTUALNOSCI: dopisz nowy słownik NA POCZĄTKU listy. "nr" = kolejny
#    numer wpisu, "wprowadzono" = prawdziwa data dodania (RRRR-MM-DD).
#    Strona główna pokazuje 5 pierwszych wpisów, archiwum pokazuje wszystkie.
#  - UCHWALY: dopisz słownik; każda uchwała dostaje własną podstronę.
#    Uchwała XII/1/98 jest zaczerniona na stałe i nie ma podstrony.
#  - PRZEDMIOTY: przedmioty się dopisuje, nigdy nie skreśla.
#  - ZAMOWIENIA, BUDZET_*, OGLOSZENIA: jak wyżej.
#  Po zmianach uruchom:  python3 build.py
# =====================================================================

MIESIACE = ["styczeń", "luty", "marzec", "kwiecień", "maj", "czerwiec", "lipiec",
            "sierpień", "wrzesień", "październik", "listopad", "grudzień"]


def pl_date(iso):
    y, m, d = iso.split("-")
    return f"{d}.{m}.{y}"


AKTUALNOSCI = [
    {
        "nr": 1, "wprowadzono": "2026-11-30", "autor": "Sekretariat Urzędu",
        "tytul": "Gmina Postojno uruchamia swoją stronę internetową",
        "zajawka": "Uprzejmie informuje się mieszkańców, że z dniem dzisiejszym Urząd Miasta i Gminy Postojno uruchamia oficjalną stronę internetową. Strona jest czynna całodobowo, z wyjątkiem czwartków.",
        "tresc": """<p class="lead">Uprzejmie informuje się mieszkańców, że z dniem dzisiejszym Urząd Miasta i Gminy Postojno uruchamia oficjalną stronę internetową.</p>
<p>Strona została przygotowana na podstawie <a href="uchwala-xiv-2-99.html">uchwały nr XIV/2/99</a> w sprawie unowocześnienia kontaktu z mieszkańcem. Uchwałę przyjęto głosami Klubu przy Oknie i Klubu przy Drzwiach, przy jednym głosie wstrzymującym się, którego pochodzenia nie ustalono.</p>
<p>Na stronie mieszkańcy znajdą aktualne komunikaty, informacje o pracy Urzędu, Biuletyn Informacji Publicznej oraz formularz kontaktowy. Część działów jest w trakcie przygotowania. Prosimy nie zgłaszać tego faktu.</p>
<p>Przypomina się, że strona internetowa nie zastępuje osobistej wizyty w Urzędzie. Osobista wizyta w Urzędzie również nie zastępuje strony internetowej.</p>
<p>Strona jest czynna całodobowo, z wyjątkiem czwartków.</p>
<p class="sign">p.o. Burmistrza<br>Ryszard Lipski</p>""",
    },
    {
        "nr": 2, "wprowadzono": "2026-11-30", "autor": "Biuro Wójta Honorowego",
        "tytul": "Wójt Honorowy zgłosił weto do uruchomienia strony",
        "zajawka": "Wójt Honorowy Stefan Ostaszewski zgłosił weto do uchwały nr XIV/2/99. Weto zostało opublikowane na stronie internetowej Urzędu. Strona działa zgodnie z wetem.",
        "tresc": """<p>Wójt Honorowy Stefan Ostaszewski zgłosił weto do <a href="uchwala-xiv-2-99.html">uchwały nr XIV/2/99</a> w sprawie unowocześnienia kontaktu z mieszkańcem.</p>
<div class="doc"><p><b>WETO</b></p><p>Treść: Wetuję.</p><p>Uzasadnienie: Jak wyżej.</p><p style="text-align:right">(–) Stefan Ostaszewski<br>Wójt Honorowy</p></div>
<p>Zgodnie z procedurą weto zostało opublikowane na stronie internetowej Urzędu, której dotyczy. Strona działa zgodnie z wetem.</p>""",
    },
    {
        "nr": 3, "wprowadzono": "2026-11-30", "autor": "Wydział Kalendarza i Dni Tygodnia",
        "tytul": "Komunikat w sprawie awarii czwartku",
        "zajawka": "W związku z awarią ostatniego czwartku czwartek zostanie odpracowany w najbliższą niedzielę. Mieszkańcy, którzy przeżyli ostatni czwartek, proszeni są o zgłoszenie tego faktu w okienku nr 4.",
        "tresc": """<div class="doc">
<p>URZĄD MIASTA I GMINY POSTOJNO<br>Wydział Kalendarza i Dni Tygodnia<br>Znak: KAL-IV/99/czw.</p>
<p style="text-align:center"><b>KOMUNIKAT</b><br>w sprawie awarii czwartku</p>
<p>Uprzejmie informuje się mieszkańców, że w związku z awarią ostatniego czwartku czwartek zostanie odpracowany w najbliższą niedzielę w godz. 6.00–22.00.</p>
<p>Mieszkańcy, którzy przeżyli ostatni czwartek, proszeni są o zgłoszenie tego faktu w okienku nr 4. Zgłoszeń nie przyjmuje się w czwartki.</p>
<p>Za utrudnienia nie przepraszamy, ponieważ ich nie było.</p>
<p>p.o. Burmistrza (–) Ryszard Lipski<br>Zastępca Burmistrza ds. zwalczania decyzji Burmistrza (–) Leon Bednarczyk, <a href="403.html#bip">sprzeciw w załączeniu</a></p>
<p>Otrzymują: 1. Mieszkańcy (wszyscy, także nadliczbowi), 2. Czwartek (do wiadomości), 3. Klub przy Oknie i Klub przy Drzwiach (każdy osobno), 4. a/a</p>
</div>
<p style="font-size:.85rem;color:#555">Aktualny stan odpracowania czwartku podawany jest na bieżąco w ramce „Komunikat”.</p>""",
    },
    {
        "nr": 4, "wprowadzono": "2026-11-30", "autor": "Wydział Ewidencji Mieszkańców",
        "tytul": "Ruszyła kampania „Policz sąsiadów”",
        "zajawka": "Wydział Ewidencji zachęca mieszkańców do codziennego liczenia sąsiadów. Jeśli wyszło więcej niż wczoraj, nadwyżkę należy zgłosić w pokoju 13. Nadwyżki nie należy karmić.",
        "tresc": """<p class="lead">Wydział Ewidencji Mieszkańców uprzejmie informuje o rozpoczęciu kampanii społecznej „Policz sąsiadów”. Celem kampanii jest uzgodnienie stanu faktycznego ze stanem ewidencyjnym.</p>
<figure class="poster"><img src="plakat-policz-sasiadow.jpg" alt="Plakat kampanii: OBYWATELU! Czy policzyłeś dziś swoich sąsiadów? Rząd czarnych sylwetek, jedna czerwona." width="900" height="1320"><figcaption>Plakat kampanii. Egzemplarze dostępne w okienku nr 4. Plakat nie podlega wydaniu.</figcaption></figure>
<h2>Jak liczyć sąsiadów</h2>
<ol class="steps">
<li>Liczenia dokonuje się codziennie, w godzinach porannych, przez okno lub wizjer.</li>
<li>Liczy się wyłącznie sąsiadów widocznych. Sąsiadów słyszanych liczy się połowicznie.</li>
<li>Wynik należy porównać z wynikiem z dnia poprzedniego.</li>
<li>Jeśli wynik jest taki sam, nie należy liczyć ponownie.</li>
<li>Jeśli wynik jest większy, nadwyżkę należy zgłosić w pokoju 13 (wejście od podwórza). Nadwyżki nie należy karmić, nazywać po imieniu ani zapraszać na imieniny.</li>
<li>Jeśli wynik jest mniejszy, należy liczyć do skutku.</li>
</ol>
<p>Osoba licząca nie wlicza siebie. Wydział Ewidencji nie udziela informacji, kto liczy osobę liczącą.</p>
<p class="sign">Krystyna Bielak<br>Kierownik Wydziału Ewidencji Mieszkańców</p>""",
    },
    {
        "nr": 5, "wprowadzono": "2026-11-30", "autor": "Wydział Klimatu i Spraw Wilgotnych",
        "tytul": "Mgła pracuje dla ciebie",
        "zajawka": "Przypominamy, że mgła jest pracownikiem gminy i posiada prawo wstępu do lokali mieszkalnych. Prosimy nie zamykać przed nią okien.",
        "tresc": """<p class="lead">Wydział Klimatu i Spraw Wilgotnych przypomina, że zgodnie z <a href="uchwala-xii-4-99.html">uchwałą nr XII/4/99</a> mgła jest pracownikiem Urzędu Miasta i Gminy zatrudnionym w pełnym wymiarze czasu pracy.</p>
<figure class="poster"><img src="plakat-mgla.jpg" alt="Plakat: MGŁA PRACUJE DLA CIEBIE. Nie zamykaj przed nią okien. Mgła wpływa przez okno." width="900" height="1320"><figcaption>Plakat Wydziału Klimatu i Spraw Wilgotnych.</figcaption></figure>
<p>Mgła wykonuje czynności służbowe od zmierzchu do świtu oraz w pozostałych godzinach. Mieszkańcy proszeni są o:</p>
<ul>
<li>niezamykanie okien przed mgłą,</li>
<li>niepytanie mgły o legitymację służbową (mgła nie posiada legitymacji, ponieważ nie mieści się na zdjęciu),</li>
<li>niezgłaszanie mgły jako nadwyżki w ramach kampanii „Policz sąsiadów”.</li>
</ul>
<p>Ocena okresowa mgły za rok 1999: zadowalająca. Prosimy nie mylić mgły z dymem.</p>
<p class="sign">Danuta Mazurek<br>Kierownik Wydziału Klimatu i Spraw Wilgotnych</p>""",
    },
]

UCHWALY = [
    {"nr": "XIV/2/99", "slug": "uchwala-xiv-2-99", "w_sprawie": "unowocześnienia kontaktu z mieszkańcem",
     "status": "obowiązuje (zawetowana)",
     "paragrafy": ["Uruchamia się stronę internetową Urzędu Miasta i Gminy Postojno.",
                   "Strona jest czynna całodobowo, z wyjątkiem czwartków.",
                   "Treści zamieszczone na stronie obowiązują od chwili ich przeczytania.",
                   "Wykonanie uchwały powierza się Sekretarzowi Gminy (w trakcie przeszkolenia).",
                   "Uchwała wchodzi w życie z dniem podjęcia."],
     "uwagi": "Weto Wójta Honorowego nie wstrzymuje wykonania uchwały. Uchwała nie wstrzymuje weta."},
    {"nr": "XIII/7/99", "slug": "uchwala-xiii-7-99", "w_sprawie": "uchylenia uchwały nr XIII/6/99",
     "status": "uchylona uchwałą nr XIII/8/99 (w trakcie podejmowania)",
     "paragrafy": ["Uchyla się uchwałę nr XIII/6/99.",
                   "W przypadku uchylenia niniejszej uchwały przywraca się uchwałę nr XIII/6/99 w brzmieniu sprzed jej uchylenia.",
                   "Uchwała wchodzi w życie z dniem podjęcia."],
     "uwagi": "Projekt Klubu przy Oknie. Klub przy Drzwiach głosował za, ponieważ siedział wtedy przy Oknie."},
    {"nr": "XIII/6/99", "slug": "uchwala-xiii-6-99", "w_sprawie": "uchylenia uchwały nr XIII/5/99",
     "status": "przywrócona",
     "paragrafy": ["Uchyla się uchwałę nr XIII/5/99.", "Uchwała wchodzi w życie z dniem podjęcia."],
     "uwagi": "Projekt Klubu przy Drzwiach."},
    {"nr": "XIII/5/99", "slug": "uchwala-xiii-5-99", "w_sprawie": "uchylenia uchwały nr XIII/4/99",
     "status": "nie dotyczy",
     "paragrafy": ["Uchyla się uchwałę nr XIII/4/99.", "Uchwała wchodzi w życie z dniem podjęcia."],
     "uwagi": "Uchwała uchyla uchwałę, która nie weszła w życie. Rada uznała, że na wszelki wypadek."},
    {"nr": "XIII/4/99", "slug": "uchwala-xiii-4-99", "w_sprawie": "przyjęcia strategii rozwoju gminy",
     "status": "utraciła moc w chwili podjęcia",
     "paragrafy": ["Przyjmuje się strategię rozwoju Gminy Postojno na lata 1999–1999.",
                   "Strategia stanowi <a href=\"404.html\">załącznik nr 1</a> do uchwały.",
                   "Uchwała wchodzi w życie z dniem podjęcia."],
     "uwagi": "W chwili podjęcia uchwały wystąpiła awaria czwartku."},
    {"nr": "XII/4/99", "slug": "uchwala-xii-4-99", "w_sprawie": "uprawnień mgły do wstępu do lokali mieszkalnych",
     "status": "obowiązuje",
     "paragrafy": ["Mgła ma prawo wstępu do lokali mieszkalnych, użytkowych i niezamieszkałych na terenie gminy.",
                   "Mgła nie ma obowiązku pukania.",
                   "Mieszkańcy obowiązani są nie utrudniać mgle wykonywania czynności służbowych.",
                   "Nadzór nad mgłą sprawuje Wydział Klimatu i Spraw Wilgotnych.",
                   "Uchwała wchodzi w życie z dniem podjęcia."],
     "uwagi": "Jedyna uchwała przyjęta jednogłośnie. Nikt nie pamięta głosowania."},
]

PRZEDMIOTY = [
    ("Krzesło nr 7 (sala obrad)", "Każdorazowo stoi przy Oknie. Przestawianie nie przynosi rezultatu."),
    ("Pieczątka „ZATWIERDZONO”", "Odbija się samoczynnie. Wszystkie odbite dokumenty uznaje się za zatwierdzone."),
    ("Parasol czarny", "Otwiera się wyłącznie w pomieszczeniach. Obecnie zaginiony (zob. ogłoszenia drobne)."),
    ("Segregator z napisem „1998”", "Pusty. Nie daje się zamknąć."),
]

ZAMOWIENIA = [
    ("ZP/1/99", "Dostawa jednego czwartku, fabrycznie nowego", "przetarg nieograniczony",
     "unieważnione: termin składania ofert przypadał w czwartek"),
    ("ZP/2/99", "Zakup mgły na zapas (500 m³)", "z wolnej ręki",
     "w toku: dostawca nie przestaje dostarczać"),
    ("ZP/3/99", "Dostawa 40 pustych segregatorów do Wydziału nr 9", "zapytanie ofertowe",
     "zrealizowane; odbiorca nieustalony"),
    ("ZP/4/99", "Remont sali obrad: wymiana okna na drzwi lub drzwi na okno", "przetarg ograniczony",
     "zawieszone do czasu porozumienia klubów"),
    ("ZP/5/99", "Wykonanie strony internetowej Urzędu", "zamówienie poniżej progu",
     "zrealizowane przed ogłoszeniem"),
]

ZP1_OGLOSZENIE = """<div class="doc"><p><b>OGŁOSZENIE O ZAMÓWIENIU ZP/1/99</b><br>Dostawa jednego czwartku, fabrycznie nowego</p>
<p>1. Przedmiot zamówienia: czwartek kompletny, 24-godzinny, z gwarancją wystąpienia.</p>
<p>2. Wymagania: czwartek nie może być używany, odpracowany ani pochodzić z demobilu. Zamawiający dopuszcza czwartki z innych gmin pod warunkiem zgodności strefy czasowej.</p>
<p>3. Kryteria oceny ofert: cena 40%, punktualność 60%.</p>
<p>4. Termin składania ofert: najbliższy czwartek, do godz. 10.00.</p>
<p>5. Postępowanie unieważniono. Nie złożono żadnej oferty w terminie.</p></div>"""

# Budżet: kwoty w złotych. Saldo bilansuje się z definicji.
BUDZET_DOCHODY = [
    ("Opłata za wstęp mgły do lokali (pobierana od mieszkańców)", 41_200),
    ("Kary za niezgłoszenie nadwyżki mieszkańców", 12_800),
    ("Sprzedaż czwartków przeterminowanych", 3_150),
    ("Subwencja z Województwa (sporna)", 90_000),
]
BUDZET_WYDATKI = [
    ("Utrzymanie mgły (wynagrodzenie i nadgodziny)", 48_000),
    ("Odpracowywanie czwartków w niedziele", 27_500),
    ("Całodobowe oświetlenie pokoju 13", 9_870),
    ("Komisja do Spraw Zbadania Poprzedniej Komisji", 31_000),
    ("Obsługa wet Wójta Honorowego", 18_400),
    ("Rezerwa na nadwyżkę mieszkańców", 22_380),
    ("Strategia rozwoju gminy", 0),
]

OGLOSZENIA = [
    "Sprzedam czwartek, mało używany. Stan dobry, bez awarii. Odbiór osobisty. A. Szymczak, ul. Polna.",
    "Zaginął parasol, czarny, otwiera się tylko w pomieszczeniach. Znalazcę prosimy o kontakt z Urzędem (rejestr przedmiotów, poz. 3).",
    "Oddam w dobre ręce nadwyżkę. Spokojna, nie je. Kontakt: rodzina Kowalczyków.",
    "Kupię dzień tygodnia, dowolny, byle nie czwartek. Oferty w okienku nr 4.",
    "Sprzedam telefon komórkowy, mało używany. Zasięg wyłącznie przy wieży ciśnień.",
]


def fmt(n):
    return f"{n:,}".replace(",", " ") + " zł"


def news_card(a, full_link=True):
    more = f'<a class="more" href="wpis-{a["nr"]}.html">Czytaj więcej »</a>' if full_link else ""
    return f"""<article class="news">
<h2><a href="wpis-{a['nr']}.html" style="text-decoration:none">{a['tytul']}</a></h2>
<div class="meta">Opublikowano: 31.12.1999 · Autor: {a['autor']} · <span class="num">wpis nr {a['nr']}</span></div>
<p>{a['zajawka']}</p>{more}
</article>"""


# ---------- index.html ----------
INDEX = "<h1>Aktualności</h1>" + "".join(news_card(a) for a in AKTUALNOSCI[:5]) + \
    '<p style="margin-top:18px"><a href="archiwum.html">Archiwum aktualności »</a></p>'
page("index.html", "Gmina Postojno", "Aktualności", INDEX, "index.html")

# ---------- wpisy ----------
by_nr = sorted(AKTUALNOSCI, key=lambda a: a["nr"])
for i, a in enumerate(by_nr):
    prev = f'<a href="wpis-{by_nr[i-1]["nr"]}.html">« {by_nr[i-1]["tytul"]}</a>' if i > 0 else "<span></span>"
    nxt = f'<a href="wpis-{by_nr[i+1]["nr"]}.html">{by_nr[i+1]["tytul"]} »</a>' if i + 1 < len(by_nr) else "<span></span>"
    body = f"""<h1>{a['tytul']}</h1>
<div class="meta">Opublikowano: 31.12.1999 · Autor: {a['autor']} · Wpis nr {a['nr']} · Data wprowadzenia do systemu: {pl_date(a['wprowadzono'])}</div>
{a['tresc']}
<div class="pager">{prev}{nxt}</div>
<p style="font-size:.85rem"><a href="archiwum.html">Archiwum aktualności</a></p>"""
    page(f"wpis-{a['nr']}.html", a["tytul"][:40], f'<a href="index.html">Aktualności</a> › Wpis nr {a["nr"]}', body, "index.html")

# ---------- archiwum.html ----------
groups = {}
for a in sorted(AKTUALNOSCI, key=lambda a: -a["nr"]):
    y, m, _ = a["wprowadzono"].split("-")
    groups.setdefault(f"{MIESIACE[int(m)-1].capitalize()} {y}", []).append(a)
arch = ""
for g, items in groups.items():
    arch += f"<h2>{g}</h2><ul class='arch'>" + "".join(
        f'<li><a href="wpis-{a["nr"]}.html">{a["tytul"]}</a> <span class="num">wpis nr {a["nr"]} · opublikowano 31.12.1999</span></li>'
        for a in items) + "</ul>"
ARCH = f"""<h1>Archiwum aktualności</h1>
<p>Wszystkie aktualności opublikowano 31 grudnia 1999 r. Dla wygody mieszkańców wpisy pogrupowano według daty wprowadzenia do systemu, która nie ma znaczenia urzędowego.</p>
{arch}"""
page("archiwum.html", "Archiwum – Gmina Postojno", "Archiwum aktualności", ARCH, "index.html")

# ---------- urzad.html, rada.html (bez zmian treści) ----------
page("urzad.html", "Urząd Miasta i Gminy Postojno", "Urząd", URZAD, "urzad.html")
page("rada.html", "Rada Miejska w Postojnie", "Rada Miejska", RADA, "rada.html")

# ---------- uchwały ----------
for u in UCHWALY:
    pars = "".join(f"<p>§ {i}. {t}</p>" for i, t in enumerate(u["paragrafy"], 1))
    body = f"""<h1>Uchwała nr {u['nr']}</h1>
<p>Status: <span class="status">{u['status']}</span></p>
<div class="doc"><p style="text-align:center"><b>UCHWAŁA NR {u['nr']}<br>RADY MIEJSKIEJ W POSTOJNIE</b><br>z dnia 31 grudnia 1999 r.<br>w sprawie {u['w_sprawie']}</p>
<p>Na podstawie uchwały nr XII/1/98 Rada Miejska w Postojnie uchwala, co następuje:</p>{pars}</div>
<p style="font-size:.88rem;color:#555">Uwagi: {u['uwagi']}</p>
<p><a href="bip.html">« Powrót do BIP</a></p>"""
    page(f"{u['slug']}.html", f"Uchwała {u['nr']}", f'<a href="bip.html">BIP</a> › Uchwała nr {u["nr"]}', body, "bip.html")

# ---------- bip.html ----------
rows = "".join(f'<tr><td><a href="{u["slug"]}.html">{u["nr"]}</a></td><td>{u["w_sprawie"]}</td><td>{u["status"]}</td></tr>' for u in UCHWALY)
rows += '<tr><td><a href="#xii-1-98">XII/1/98</a></td><td><span class="red">xxxxxxxxxxxxxxxxxxxx</span></td><td>obowiązuje bezterminowo</td></tr>'
przed = "".join(f"<tr><td>{i}</td><td>{n}</td><td>{u}</td></tr>" for i, (n, u) in enumerate(PRZEDMIOTY, 1))
BIP = f"""<h1>Biuletyn Informacji Publicznej</h1>
<p><a href="#uchwaly">Uchwały</a> · <a href="budzet.html">Budżet gminy</a> · <a href="zamowienia.html">Zamówienia publiczne</a> · <a href="#rejestr">Rejestr przedmiotów</a> · <a href="403.html#oswiadczenia">Oświadczenia majątkowe</a> · <a href="403.html#bip">Rejestr zarządzeń</a></p>
<h2 id="uchwaly">Uchwały Rady Miejskiej</h2>
<div class="scroll"><table class="t"><tr><th>Numer</th><th>W sprawie</th><th>Status</th></tr>{rows}</table></div>
<h2 id="xii-1-98">Uchwała nr XII/1/98</h2>
<div class="doc">
<p style="text-align:center"><b>UCHWAŁA NR XII/1/98<br>RADY MIEJSKIEJ W POSTOJNIE</b><br>z dnia <span class="red">xx xxxxxx</span> 1998 r.<br>w sprawie <span class="red">xxxxxxxxxxxxxxxxxxxxxxxxx</span></p>
<p>Na podstawie <span class="red">xxxxxxxxxxxxxxxx</span>, Rada Miejska w Postojnie, działając przy jednym stole, uchwala, co następuje:</p>
<p>§ 1. Gmina pozostaje w stanie <span class="red">xxxxxxxxxxxx</span> do czasu przyjęcia <span class="red">xxxxxxxxxxxxxxxxxxx</span>.</p>
<p>§ 2. <span class="red">xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx</span> nie podlega korekcie.</p>
<p>§ 3. Wykonanie uchwały powierza się <span class="red">xxxx</span>.</p>
<p>§ 4. Uchwała wchodzi w życie z dniem podjęcia i obowiązuje bezterminowo.</p>
</div>
<p style="font-size:.85rem;color:#555">Zaczernienia wprowadzono na podstawie decyzji Wydziału nr 9. Treść decyzji podlega zaczernieniu.</p>
<h2 id="rejestr">Rejestr przedmiotów o nieustalonym przeznaczeniu</h2>
<div class="scroll"><table class="t"><tr><th>Nr</th><th>Przedmiot</th><th>Uwagi</th></tr>{przed}</table></div>
<p style="font-size:.85rem;color:#555">Przedmiotów nie wykreśla się z rejestru.</p>"""
page("bip.html", "BIP Gminy Postojno", "Biuletyn Informacji Publicznej", BIP, "bip.html")

# ---------- zamowienia.html ----------
zr = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in ZAMOWIENIA)
ZAM = f"""<h1>Zamówienia publiczne</h1>
<div class="scroll"><table class="t"><tr><th>Nr</th><th>Przedmiot zamówienia</th><th>Tryb</th><th>Status</th></tr>{zr}</table></div>
<h2>Ogłoszenie o zamówieniu ZP/1/99</h2>{ZP1_OGLOSZENIE}
<p><a href="bip.html">« Powrót do BIP</a></p>"""
page("zamowienia.html", "Zamówienia – Gmina Postojno", '<a href="bip.html">BIP</a> › Zamówienia publiczne', ZAM, "bip.html")

# ---------- budzet.html ----------
d_sum = sum(v for _, v in BUDZET_DOCHODY)
w_sum = sum(v for _, v in BUDZET_WYDATKI)
deficyt = w_sum - d_sum
dr = "".join(f'<tr><td>{n}</td><td style="text-align:right;white-space:nowrap">{fmt(v)}</td></tr>' for n, v in BUDZET_DOCHODY)
wr = "".join(f'<tr><td>{n}</td><td style="text-align:right;white-space:nowrap">{fmt(v)}</td></tr>' for n, v in BUDZET_WYDATKI)
BUD = f"""<h1>Budżet Gminy Postojno na rok 1999</h1>
<p>Budżet obowiązuje w roku 1999 oraz w latach następnych, które również są rokiem 1999.</p>
<h2>Dochody</h2><div class="scroll"><table class="t"><tr><th>Pozycja</th><th style="text-align:right">Kwota</th></tr>{dr}
<tr><th>Razem dochody</th><th style="text-align:right;white-space:nowrap">{fmt(d_sum)}</th></tr></table></div>
<h2>Wydatki</h2><div class="scroll"><table class="t"><tr><th>Pozycja</th><th style="text-align:right">Kwota</th></tr>{wr}
<tr><th>Razem wydatki</th><th style="text-align:right;white-space:nowrap">{fmt(w_sum)}</th></tr></table></div>
<h2>Wynik</h2>
<p>Deficyt w wysokości {fmt(deficyt)} pokrywa się przesunięciem wydatków na czwartek 30 grudnia 1999 r., który nie wystąpił. Budżet jest zrównoważony.</p>
<p style="font-size:.85rem;color:#555">Projekty budżetu Klubu przy Oknie i Klubu przy Drzwiach różniły się wyłącznie kolejnością pozycji. Przyjęto kolejność alfabetyczną, której nie zastosowano.</p>
<p><a href="bip.html">« Powrót do BIP</a></p>"""
page("budzet.html", "Budżet – Gmina Postojno", '<a href="bip.html">BIP</a> › Budżet gminy', BUD, "bip.html")

# ---------- mieszkancy.html ----------
ogl = "".join(f"<li>{t}</li>" for t in OGLOSZENIA)
MIESZ = f"""<h1>Dla mieszkańca</h1>
<h2>Druki do pobrania</h2>
<div class="scroll"><table class="t"><tr><th>Druk</th><th>Gdzie złożyć</th></tr>
<tr><td><a href="druk-zaswiadczenie.html">Wniosek o wydanie zaświadczenia o nieistnieniu</a></td><td>Okienko nr 4</td></tr>
<tr><td><a href="403.html#druk">Zgłoszenie nadwyżki sąsiadów</a></td><td>Pokój 13 (wejście od podwórza)</td></tr>
<tr><td><a href="404.html">Oświadczenie o przeżyciu czwartku</a></td><td>Okienko nr 4, nie w czwartki</td></tr>
<tr><td><a href="403.html#komunikat">Wniosek o przydział czwartku</a></td><td>Wydział Kalendarza i Dni Tygodnia</td></tr></table></div>
<h2>Konkurs „Najładniejsza mgła w oknie”</h2>
<p>Wydział Klimatu i Spraw Wilgotnych zaprasza mieszkańców do udziału w konkursie na najładniejszą mgłę w oknie. Zgłoszenia przyjmowane są w formie zdjęcia okna wraz z mgłą.</p>
<ul><li>Zdjęcia okien bez mgły nie będą rozpatrywane.</li>
<li>Zdjęcia, na których mgła patrzy w obiektyw, przekazuje się do Wydziału Klimatu bez rozpatrywania.</li>
<li>Nagrodą jest dodatkowa godzina mgły w lokalu zwycięzcy.</li></ul>
<h2>Programy</h2>
<p><b>Czwartek Plus</b> – program w przygotowaniu. Program zapowiedział Komitet Obywatelski „Jutro”. Komitet Obywatelski „Pojutrze” zapowiedział program Czwartek Plus Plus. Szczegóły zostaną ogłoszone po wyborach.</p>
<h2>Ogłoszenia drobne mieszkańców</h2>
<ul>{ogl}</ul>
<p style="font-size:.85rem;color:#555">Urząd nie odpowiada za treść ogłoszeń drobnych ani za ich nadawców.</p>"""
page("mieszkancy.html", "Dla mieszkańca – Gmina Postojno", "Dla mieszkańca", MIESZ, "mieszkancy.html")

DRUK = """<h1>Wniosek o wydanie zaświadczenia o nieistnieniu</h1>
<div class="doc">
<p>Postojno, dnia 31.12.1999 r.</p>
<p>Wnioskodawca: ........................................................<br>(imię i nazwisko osoby nieistniejącej)</p>
<p style="text-align:center"><b>WNIOSEK</b></p>
<p>Zwracam się z prośbą o wydanie zaświadczenia stwierdzającego, że nie istnieję / nie istnieje* osoba wskazana powyżej.</p>
<p>Zaświadczenie jest mi potrzebne w celu: ........................................................</p>
<p>Do wniosku załączam:<br>☐ dowód istnienia wnioskodawcy<br>☐ oświadczenie o nieistnieniu wnioskodawcy<br>☐ oba powyższe (wymagane)</p>
<p style="text-align:right">........................................<br>(podpis osoby nieistniejącej)</p>
<p style="font-size:.85em">* niepotrzebne skreślić. Skreślenie obu opcji oznacza wycofanie wniosku i wnioskodawcy.</p>
</div>
<p style="font-size:.85rem;color:#555">Wniosek wypełnia się drukowanymi literami. Wnioski wypełnione przez osoby istniejące rozpatruje się odmownie.</p>
<p><a href="mieszkancy.html">« Powrót</a></p>"""
page("druk-zaswiadczenie.html", "Wniosek o nieistnieniu", '<a href="mieszkancy.html">Dla mieszkańca</a> › Wniosek', DRUK, "mieszkancy.html")

# ---------- 403, 404, kontakt ----------
page("403.html", "Odmowa dostępu", "Odmowa dostępu", E403, None, E403_JS, sidebar=False)
page("404.html", "Strona nie istnieje", "Strona nie istnieje", E404, None, E404_JS, sidebar=False)
page("kontakt.html", "Kontakt – Gmina Postojno", "Kontakt", KONTAKT, "kontakt.html", KONTAKT_JS)


NOTA = """<h1>Nota prawna</h1>
<p>Niniejszy serwis jest utworem satyrycznym. Gmina Postojno, miasto Postojno, sołectwa Wilgocin, Oparowo i Mgliszewo oraz wszystkie osoby, instytucje, uchwały, dokumenty i zdarzenia opisane w serwisie są fikcyjne.</p>
<p>Serwis nie jest stroną internetową żadnego organu administracji publicznej i nie jest z żadnym takim organem powiązany. Treści serwisu nie stanowią informacji publicznej. Biuletyn Informacji Publicznej prezentowany w serwisie nie jest Biuletynem Informacji Publicznej.</p>
<p>Wszelkie podobieństwo do rzeczywistych osób, gmin, urzędów i zdarzeń jest przypadkowe.</p>
<p>Jeśli mimo to rozpoznają Państwo w serwisie swoją gminę, Urząd uprzejmie prosi o zachowanie spokoju.</p>
<p style="font-size:.85rem;color:#555">Kontakt w sprawach serwisu: sekretariat@postojno.gmina.pl</p>"""
page("nota-prawna.html", "Nota prawna – Postojno", "Nota prawna", NOTA, None)

import shutil
IMG_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "obrazy")
if os.path.isdir(IMG_DIR):
    for img in os.listdir(IMG_DIR):
        shutil.copy(os.path.join(IMG_DIR, img), os.path.join(OUT, img))

print("ok", len(os.listdir(OUT)), "plików")
