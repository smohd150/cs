import json, html, re
HUB_CSS = open("/home/claude/work/hub_style.css", encoding="utf-8").read()
e = html.escape

EXTRA_CSS = r"""
.pills{position:sticky;top:0;z-index:20;margin:0 -20px 26px;padding:10px 20px;display:flex;gap:8px;overflow-x:auto;background:rgba(9,14,28,.86);backdrop-filter:blur(10px);border-bottom:1px solid var(--stroke);padding-top:calc(10px + env(safe-area-inset-top))}
.pills a{flex:none;text-decoration:none;font-size:13px;font-weight:700;color:#c3cdea;border:1px solid #354460;border-radius:999px;padding:8px 14px;background:#141e33b8}
.pills a:hover,.pills a.on{border-color:var(--accent);color:var(--accent)}
.crumb{font-size:13px;color:var(--muted);text-decoration:none}.crumb:hover{color:var(--accent)}
section.blk{margin:0 0 40px;scroll-margin-top:70px}
h2.sec{font-size:26px;letter-spacing:-.035em;margin:0 0 6px}p.lead{color:var(--muted);font-size:14px;line-height:1.7;margin:0 0 18px}
.card{background:linear-gradient(155deg,rgba(25,37,61,.96),rgba(17,26,46,.98));border:1px solid var(--stroke);border-radius:20px;padding:22px;margin-bottom:16px}
.card h3{margin:0 0 10px;font-size:18px;letter-spacing:-.02em}.card p,.card li{color:#d3dbf0;font-size:14.5px;line-height:1.75}.card p{margin:0 0 10px}.card ul,.card ol{margin:0 0 10px;padding-left:22px}
.card b,.card strong{color:#fff}
.two{display:grid;grid-template-columns:1fr 1fr;gap:16px}.three{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
@media(max-width:760px){.two,.three{grid-template-columns:1fr}}
.mini{border:1px solid var(--stroke);border-radius:16px;padding:16px;background:#0f1730b0}.mini h4{margin:0 0 8px;font-size:15px;color:var(--accent)}.mini p{margin:0;font-size:13.5px}
.note{border-left:4px solid var(--accent);background:#79e5cb14;border-radius:0 14px 14px 0;padding:12px 16px;margin:12px 0;color:#d3dbf0;font-size:14px;line-height:1.7}
.warn{border-left-color:#ffd479;background:#ffd47914}
code,.mono{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;background:#0b1226;border:1px solid #2a3858;border-radius:7px;padding:1px 7px;font-size:.92em;color:#bff5e8}
.f{font-family:ui-monospace,Menlo,Consolas,monospace;color:#bff5e8;font-weight:700}
.tbl{width:100%;border-collapse:collapse;font-size:13.5px;margin:8px 0 14px}.tbl th,.tbl td{border:1px solid var(--stroke);padding:7px 10px;text-align:center}.tbl th{background:#1a2644;color:var(--violet);font-size:12px;letter-spacing:.06em;text-transform:uppercase}.tbl td{color:#d3dbf0}.tbl td.l,.tbl th.l{text-align:left}.tbl tr.hi td{background:#79e5cb18;color:#fff;font-weight:700}
.wide{overflow-x:auto}
figure.sf{margin:14px 0 4px}figure.sf img{width:100%;height:auto;display:block;border-radius:14px;border:1px solid var(--stroke);background:#fff}figure.sf figcaption{font-size:12.5px;color:var(--muted);margin-top:7px}
.figs{display:grid;grid-template-columns:1fr 1fr;gap:14px}@media(max-width:760px){.figs{grid-template-columns:1fr}}
.chip{display:inline-block;border:1px solid #425173;border-radius:999px;padding:3px 10px;font-size:11px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:#c3cdea}
.tier-E{color:#79e5cb;border-color:#3f8f7e}.tier-T{color:#ffd479;border-color:#9a8140}.tier-C{color:#ff9db2;border-color:#9b4c5f}
.btn{background:linear-gradient(135deg,var(--accent),var(--violet));color:#10152b;border:0;border-radius:999px;padding:12px 22px;font-weight:800;font-size:14px;cursor:pointer;font-family:inherit;text-decoration:none;display:inline-block}
.btn.ghost{background:#141e33;color:#c3cdea;border:1px solid #425173}.btn.sm{padding:8px 15px;font-size:13px}
.cta{display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap}.cta p{margin:0}
.sq{border:1px solid var(--stroke);border-radius:16px;padding:16px 18px;margin:0 0 14px;background:#0f1730b0}.sq .src{font-size:11px;color:var(--violet);font-weight:800;letter-spacing:.1em;text-transform:uppercase}.sq h4{margin:6px 0 10px;font-size:15.5px;line-height:1.55;font-weight:600;color:#fff}
.sq .row{display:flex;gap:8px;flex-wrap:wrap;align-items:center}.sq input{flex:1;min-width:180px;background:#0b1226;border:1px solid #354460;color:#fff;border-radius:12px;padding:11px 14px;font:inherit;font-size:14px}.sq input:focus{outline:2px solid var(--accent);border-color:transparent}
.sq .res{margin-top:10px;font-size:13.5px;font-weight:700}.res.ok{color:#79e5cb}.res.bad{color:#ff9db2}
details.sol{margin-top:10px}details.sol summary{cursor:pointer;color:var(--accent);font-weight:800;font-size:13px}details.sol .in{margin-top:8px;padding:12px 14px;border-radius:12px;background:#79e5cb12;color:#d3dbf0;font-size:13.5px;line-height:1.75}
.deck{border:1px solid var(--stroke);border-radius:18px;overflow:hidden;background:#0b1226}.deckbar{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;padding:11px 14px;border-bottom:1px solid var(--stroke);font-size:13px;color:#c3cdea}.deckbar b{color:var(--accent)}
.deckscroll{max-height:76vh;overflow-y:auto;padding:12px;display:flex;flex-direction:column;gap:12px;background:#070b16}.deckscroll img{width:100%;height:auto;aspect-ratio:16/9;display:block;border-radius:10px;background:#fff}.deck:fullscreen .deckscroll{max-height:calc(100vh - 56px)}
.termswitch{display:inline-flex;gap:6px;margin:26px 0 6px;padding:5px;border:1px solid #354460;border-radius:999px;background:#141e33b8}.termswitch button{border:0;background:transparent;color:#c3cdea;font:inherit;font-size:14px;font-weight:800;border-radius:999px;padding:10px 22px;cursor:pointer}.termswitch button.on{background:linear-gradient(135deg,var(--accent),var(--violet));color:#10152b}
.box.locked{opacity:.5;pointer-events:none;border-style:dashed}.box.locked .go{color:var(--muted)}
/* quiz */
.opts{display:grid;gap:9px;margin:10px 0 4px}.opt{text-align:left;background:#0f1730;border:1px solid #2f3d5f;color:#e8eeff;border-radius:14px;padding:12px 15px;font:inherit;font-size:14.5px;line-height:1.5;cursor:pointer}.opt:hover{border-color:var(--accent)}.opt.sel{border-color:var(--accent);background:#79e5cb14}.opt.correct{border-color:#47d6a8;background:#47d6a822}.opt.wrong{border-color:#ff7f9b;background:#ff7f9b22}.opt:disabled{cursor:default}
.tfrow{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:10px}
.mrow{margin:0 0 10px}.mrow label{display:block;font-size:14px;font-weight:700;margin-bottom:5px;color:#fff}.mrow select{width:100%;background:#0b1226;color:#fff;border:1px solid #354460;border-radius:12px;padding:11px 12px;font:inherit;font-size:14px}.mrow select.good{border-color:#47d6a8}.mrow select.wrongsel{border-color:#ff7f9b}
.qc{margin-bottom:14px}.qc.ok{border-color:#3f9d83}.qc.bad{border-color:#b45a70}.qc.skip{border-color:#a18a3d}
.qhead{display:flex;gap:7px;align-items:center;flex-wrap:wrap;margin-bottom:10px}.qn{font-weight:800;color:var(--accent)}.qq{font-size:16px;line-height:1.6;font-weight:600;margin:0;color:#fff}
.verdict{margin-top:12px;border-radius:14px;padding:12px 15px;background:#0b1226;font-size:13.5px;line-height:1.7;color:#d3dbf0}.verdict ul{margin:6px 0 0;padding-left:20px}.verdict .ok{color:#79e5cb}.verdict .bad{color:#ff9db2}.verdict .skip{color:#ffd479}
.settabs{display:flex;gap:8px;overflow-x:auto;padding:4px 0 12px}.settab{flex:none;border:1px solid #354460;background:#141e33b8;color:#c3cdea;border-radius:999px;padding:10px 16px;font:inherit;font-size:13px;font-weight:800;cursor:pointer;white-space:nowrap}.settab.on{background:linear-gradient(135deg,var(--accent),var(--violet));color:#10152b;border-color:transparent}.settab.soon{opacity:.45;cursor:not-allowed}
.bar{height:9px;background:#0b1226;border-radius:99px;overflow:hidden;border:1px solid #2a3858}.bar i{display:block;height:100%;background:linear-gradient(90deg,var(--accent),var(--violet))}
.score{font-size:54px;font-weight:900;letter-spacing:-.04em;text-align:center;background:linear-gradient(100deg,var(--accent),#c1b4ff);-webkit-background-clip:text;background-clip:text;color:transparent}
.brow{display:grid;grid-template-columns:190px 1fr 52px;gap:10px;align-items:center;font-size:13px;margin:7px 0;color:#d3dbf0}@media(max-width:560px){.brow{grid-template-columns:110px 1fr 44px}}
.acts{display:flex;gap:10px;flex-wrap:wrap;justify-content:center;margin:18px 0}.hide{display:none!important}
.filters{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0}.fl{border:1px solid #354460;background:#141e33b8;color:#c3cdea;border-radius:999px;padding:8px 14px;font:inherit;font-size:13px;font-weight:800;cursor:pointer}.fl.on{border-color:var(--accent);color:var(--accent)}
.stickyprog{position:sticky;top:56px;z-index:15}
table.key{width:100%;border-collapse:collapse;font-size:13.5px}table.key td,table.key th{border-bottom:1px solid var(--stroke);padding:9px 8px;text-align:left;vertical-align:top;color:#d3dbf0}table.key th{color:var(--violet);font-size:12px;text-transform:uppercase;letter-spacing:.06em}
"""

def shell(title, body, root="../", eyebrow="", h1="", desc="", pills=None, extra_js="", stats=None, hero=True):
    pl = ""
    if pills:
        pl = '<nav class="pills" aria-label="Page sections">' + "".join(f'<a href="#{i}">{e(t)}</a>' for i, t in pills) + "</nav>"
    st = ""
    if stats: st = '<div class="stats">' + "".join(f'<span class="stat"><strong>{e(a)}</strong> {e(b)}</span>' for a, b in stats) + "</div>"
    hh = f'<header class="hero" style="padding:34px 0 26px"><div class="eyebrow">{e(eyebrow)}</div><h1 style="font-size:clamp(34px,5.4vw,56px)">{h1}</h1><p>{desc}</p>{st}</header>' if hero else ""
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>{e(title)}</title><style>{HUB_CSS}{EXTRA_CSS}</style></head><body><div class="wrap">
<nav class="top" aria-label="Course branding"><a class="brand" href="{root}index.html#term2" style="text-decoration:none"><span class="brand-icon" aria-hidden="true">⚡</span><span>Course Hub</span></a><span class="tag">Term 2</span></nav>
{hh}{pl}<main>{body}</main><footer class="footer">AWS Academy · Data Center Technician · Term 2</footer></div>{extra_js}</body></html>'''

def fig(prefix, n, caption=""):
    return f'<figure class="sf"><img src="{prefix}-slide-{n:02d}.jpg" alt="Slide {n}" loading="lazy"><figcaption>{e(caption or "Slide %d" % n)}</figcaption></figure>'

def viewer(prefix, count):
    imgs = "\n".join(f'<img src="{prefix}-slide-{i:02d}.jpg" width="1000" height="563" loading="lazy" alt="Slide {i} of {count}">' for i in range(1, count + 1))
    return f'''<section class="blk" id="slides"><h2 class="sec">📑 The original slides</h2><p class="lead">All {count} slides from your PowerPoint. Scroll inside the box, or use Prev / Next.</p>
<div class="deck" id="deck"><div class="deckbar"><span id="deckcount">Slide <b>1</b> / {count}</span><span><button class="btn ghost sm" type="button" onclick="deckGo(-1)">◀ Prev</button> <button class="btn ghost sm" type="button" onclick="deckGo(1)">Next ▶</button> <button class="btn ghost sm" type="button" onclick="deckFull()">⛶ Full screen</button></span></div>
<div class="deckscroll" id="deckscroll">{imgs}</div></div></section>
<script>(function(){{var box=document.getElementById('deckscroll'),imgs=box.getElementsByTagName('img'),cur=0,total={count},tick=false;
function setCur(i){{cur=i;document.getElementById('deckcount').innerHTML='Slide <b>'+(i+1)+'</b> / '+total;}}
function update(){{var top=box.scrollTop+box.offsetTop,i=0;for(;i<imgs.length-1;i++){{if(imgs[i].offsetTop+imgs[i].offsetHeight/2>top)break;}}setCur(i);}}
box.addEventListener('scroll',function(){{if(!tick){{tick=true;requestAnimationFrame(function(){{tick=false;update();}});}}}});update();
window.deckGo=function(d){{var t=Math.max(0,Math.min(total-1,cur+d));box.scrollTo({{top:imgs[t].offsetTop-box.offsetTop-8,behavior:'smooth'}});}};
window.deckFull=function(){{var d=document.getElementById('deck');if(document.fullscreenElement){{document.exitFullscreen();}}else if(d.requestFullscreen){{d.requestFullscreen();}}}};}})();</script>'''

SQ_JS = r"""
<script>
const SQ = __SQ__;
function norm(s){return String(s).toLowerCase().replace(/[\s,_]/g,'').replace(/^0x/,'').replace(/[₀-₉]/g,'');}
function bparse(s){s=s.replace(/\s+/g,'').replace(/[·.*]/g,'');let i=0;const pk=()=>s[i];
 function ex(){let n=tm();while(pk()==='+'){i++;n=['or',n,tm()];}return n;}
 function tm(){let n=fc();while(i<s.length&&pk()!=='+'&&pk()!==')'){n=['and',n,fc()];}return n;}
 function fc(){let g=0;while(pk()==='~'||pk()==='!'){i++;g++;}let n=at();while(pk()==="'"||pk()==='’'){i++;g++;}return g%2?['not',n]:n;}
 function at(){const c=s[i++];if(c==='('){const n=ex();if(s[i++]!==')')throw 0;return n;}if(/[A-Za-z]/.test(c))return['var',c.toUpperCase()];if(c==='0'||c==='1')return['const',+c];throw 0;}
 const t=ex();if(i!==s.length)throw 0;return t;}
function bev(n,e){switch(n[0]){case'var':return e[n[1]];case'const':return n[1];case'not':return 1-bev(n[1],e);case'and':return bev(n[1],e)&bev(n[2],e);default:return bev(n[1],e)|bev(n[2],e);}}
function bvars(s){return [...new Set((s.match(/[A-Za-z]/g)||[]).map(x=>x.toUpperCase()))].sort();}
function bequiv(a,b){const ta=bparse(a),tb=bparse(b),v=[...new Set([...bvars(a),...bvars(b)])];for(let m=0;m<(1<<v.length);m++){const e={};v.forEach((x,k)=>e[x]=(m>>k)&1);if(bev(ta,e)!==bev(tb,e))return false;}return true;}
function checkSQ(i){const q=SQ[i],v=document.getElementById('sq'+i).value,r=document.getElementById('sr'+i);let ok=false,msg='';
 try{ if(q.kind==='expr'){ if(!bequiv(v,q.target)){msg='Not equal to the original expression yet. Check each step again.';} else if(v.match(/[A-Za-z]/g).length>q.maxLit){msg='Correct value, but it is not fully simplified. Aim for at most '+q.maxLit+' literals.';} else ok=true; }
 else { ok=q.answers.some(a=>norm(a)===norm(v)); if(!ok&&!q.strict) ok=q.answers.some(a=>/^[01]+$/.test(norm(a))&&norm(v).replace(/^0+(?=.)/,'')===norm(a).replace(/^0+(?=.)/,'')); if(!ok) msg='Not quite. Try again or open the solution.'; } }catch(x){msg='I could not read that expression. Use letters, + for OR, a quote (A\') for NOT, and brackets.';}
 r.className='res '+(ok?'ok':'bad');r.textContent=ok?'✅ Correct!':'❌ '+msg;}
</script>"""

def slide_questions(items, prefix):
    """items: dict(src, q, kind('text'|'expr'|'show'), answers, target, maxLit, strict, hint, sol)"""
    out = []; data = []
    for i, it in enumerate(items):
        kind = it.get("kind", "show")
        data.append(dict(kind=kind, answers=it.get("answers", []), target=it.get("target", ""), maxLit=it.get("maxLit", 99), strict=it.get("strict", False)))
        inp = ""
        if kind in ("text", "expr"):
            inp = f'<div class="row"><input id="sq{i}" placeholder="{e(it.get("hint", "Type your answer"))}" autocomplete="off" onkeydown="if(event.key===\'Enter\')checkSQ({i})"><button class="btn sm" type="button" onclick="checkSQ({i})">Check</button></div><div class="res" id="sr{i}"></div>'
        out.append(f'<div class="sq"><span class="src">{e(it["src"])}</span><h4>{it["q"]}</h4>{inp}<details class="sol"><summary>Show the solution</summary><div class="in">{it["sol"]}</div></details></div>')
    return "".join(out) + SQ_JS.replace("__SQ__", json.dumps(data))

def tt(headers, rows, hi=None, cls=""):
    th = "".join(f"<th>{e(h)}</th>" for h in headers)
    trs = "".join(f'<tr{" class=hi" if hi and i in hi else ""}>' + "".join(f"<td>{e(str(c))}</td>" for c in r) + "</tr>" for i, r in enumerate(rows))
    return f'<div class="wide"><table class="tbl {cls}"><tr>{th}</tr>{trs}</table></div>'
