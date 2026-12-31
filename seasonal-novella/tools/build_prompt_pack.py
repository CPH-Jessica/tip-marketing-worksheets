#!/usr/bin/env python3
"""Markdown prompt pack -> paged, interactive HTML (Student Workbook design).

Used by build_cohort.py. The Markdown is already season-filled when it gets here.
Structure it understands: `## Prompt NN — Title` sections, other `##` sections,
`**Label**` lines followed by ```text fences (copyable prompts), `- ` lists,
`1. ` lists, `| |` tables, and the trope stack section (the one holding a
`| Wrapper | Search phrase |` table), which becomes clickable chips.
"""
import html, re

GENRES = [("Contemporary Romance","contemporary romance"),("Small Town Romance","small town romance"),("Romantic Comedy","romantic comedy, romcom"),("Clean & Wholesome Romance","clean romance"),("Paranormal Romance","paranormal romance"),("Romantasy / Fantasy Romance","romantasy"),("Romantic Suspense","romantic suspense"),("Historical / Regency Romance","regency romance"),("Cozy Mystery","cozy mystery, no romance thread needed"),("Women's Fiction","women's fiction, no romance thread needed")]
HEAT_BANDS = ["clean or closed door (1–2)","warm, on the page but soft (3)","spicy, open door (4–5)","no romance thread"]
NO_ROM_OK = {"Forced Proximity","Small Town","Single Dad / Mom","Secret Identity","Return to Hometown","Amateur Sleuth","Found Family"}

def esc(s): return html.escape(s, quote=False)
def inline(s):
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    return s
def slug(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def parse(md):
    lines = md.split("\n"); title = ""; lead = []; sections = []; cur = None; footer = ""; i = 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("# ") and not title: title = ln[2:].strip(); i += 1; continue
        if ln.startswith("## "): cur = {"heading": ln[3:].strip(), "blocks": []}; sections.append(cur); i += 1; continue
        if ln.strip() == "---": i += 1; continue
        if ln.startswith("```"):
            fence = []; i += 1
            while i < len(lines) and not lines[i].startswith("```"): fence.append(lines[i]); i += 1
            i += 1; cur["blocks"].append(("fence", "\n".join(fence).strip("\n"))); continue
        if ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
            rows = [r for r in rows if not all(re.fullmatch(r"-+", c or "-") for c in r)]
            cur["blocks"].append(("table", rows)); continue
        if ln.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "): items.append(lines[i][2:].strip()); i += 1
            cur["blocks"].append(("list", items)); continue
        if re.match(r"^\d+\. ", ln):
            items = []
            while i < len(lines) and re.match(r"^\d+\. ", lines[i]): items.append(re.sub(r"^\d+\. ", "", lines[i]).strip()); i += 1
            cur["blocks"].append(("olist", items)); continue
        if ln.strip() == "": i += 1; continue
        para = [ln.strip()]; i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(## |- |\d+\. |\||```|---$)", lines[i]): para.append(lines[i].strip()); i += 1
        text = " ".join(para)
        if cur is None:
            if text.startswith("*") and text.endswith("*"): lead.append(text.strip("*").strip())
            continue
        if text.startswith("©"): footer = text; continue
        cur["blocks"].append(("para", text))
    return title, lead, sections, footer

def stack_widget(kind, val, wrappers):
    if kind == "table" and val and val[0] and val[0][0].startswith("Genre"):
        opts = "".join(f'<option value="{esc(n)} ({esc(sw)})">{esc(n)} · {esc(sw)}</option>' for n, sw in GENRES)
        hb = "".join(f'<option value="{esc(b)}">{esc(b)}</option>' for b in HEAT_BANDS)
        return True, ('<div class="stack-home"><div class="answer"><label for="s-genre">Genre shelf</label><select id="s-genre"><option value="">Choose your shelf</option>' + opts + '</select></div>'
                      '<div class="answer"><label for="s-heatband">Heat band</label><select id="s-heatband"><option value="">Follow my heat level from "Your details"</option>' + hb + '</select></div></div>')
    if kind == "table" and val and val[0] and val[0][0].startswith("Wrapper"):
        chips = "".join(f'<button type="button" class="chip" data-group="wrapper" data-value="{esc(n)}" data-search="{esc(sw)}" aria-pressed="false"><span class="chip-name">{esc(n)}</span><span class="chip-sub">{esc(sw)}</span></button>' for n, sw in wrappers)
        return True, f'<div class="chips" id="wrapper-chips" role="group" aria-label="Seasonal wrapper, choose exactly one">{chips}</div><p class="small" id="wrapper-status" role="status" aria-live="polite"></p>'
    if kind == "list" and val and val[0] == "Grumpy / Sunshine":
        chips = "".join(f'<button type="button" class="chip" data-group="trope" data-value="{esc(t)}" aria-pressed="false"' + (' title="Also works without a romance thread"' if t in NO_ROM_OK else '') + f'><span class="chip-name">{esc(t)}</span></button>' for t in val)
        return True, f'<div class="chips" id="trope-chips" role="group" aria-label="Core tropes, up to three">{chips}</div><p class="small" id="trope-status" role="status" aria-live="polite">0 of 3 selected</p>'
    if kind == "olist" and len(val) == 5:
        checks = []
        for i, item in enumerate(val[:4]):
            first, _, rest = item.partition(". ")
            checks.append(f'<label class="check"><input type="checkbox" data-costume="{i}"><span><strong>{inline(first)}.</strong> {inline(rest)}</span></label>')
        inp = ('<div class="answer"><label for="s-seasondoes">Point 5. In one line, what does the season make happen that could not happen out of season?</label>'
               '<input id="s-seasondoes" type="text" maxlength="300" autocomplete="off" placeholder="e.g. The storm strands them at the inn, and the thing she has avoided saying for six years has nowhere to go but out."></div>')
        return True, ('<div class="costume" id="costume-checks">' + "".join(checks) + inp + '<p class="verdict" id="costume-verdict" role="status" aria-live="polite"></p>'
                      '<div class="toolbar no-print"><button type="button" class="secondary" id="clear-stack">Clear my trope stack</button></div></div>')
    return False, ""

CSS = """:root{--navy:#0e3e47;--gold:#d4a853;--cream:#fbf8f1;--text:#2d2d2d;--muted:#595959;--border:#c9c6be;--panel:#fdfbf6;--panel-2:#f4edde;color-scheme:light}
*{box-sizing:border-box}body{margin:0;background:var(--cream);color:var(--text);font-family:Georgia,serif;font-size:1rem;line-height:1.65}a{color:var(--navy);text-underline-offset:3px}a:hover{text-decoration-thickness:2px}button,input,select,textarea{font:inherit}button,a,input,select,textarea{touch-action:manipulation}button:focus-visible,a:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible,pre:focus-visible{outline:3px solid #996216;outline-offset:3px}[hidden]{display:none!important}
header{background:var(--navy);border-bottom:4px solid var(--gold);color:white;text-align:center;padding:40px 20px 34px}header h1{font-size:clamp(2rem,6vw,2.7rem);line-height:1.2;margin:12px 0;text-wrap:balance}header p{color:#ebd3a0;margin:12px 0}.brand,.eyebrow{text-transform:uppercase;letter-spacing:2px;font-size:.78rem;font-weight:bold}.brand{color:var(--gold)}.course-tag{font-size:.9rem;color:#fff}
.draft-banner{background:#fff4dc;border:2px solid #9d681b;color:#5a3a06;font-family:system-ui,sans-serif;font-weight:600;text-align:center;padding:10px 16px}
.container{max-width:940px;margin:auto;padding-block:24px;padding-inline:20px}.workbook-tools,.worksheet{background:white;border:1px solid #e2ddd4;border-radius:10px;padding:28px 32px;margin:0 0 24px;box-shadow:0 2px 8px #00000008;min-width:0}h2{font-size:1.55rem;line-height:1.3;color:var(--navy);margin:0 0 18px;padding-bottom:10px;border-bottom:2px solid var(--gold);text-wrap:balance}h3{font-size:1.1rem;color:var(--navy);margin:22px 0 6px}p{margin:12px 0}ul,ol{margin:12px 0;padding-left:22px}li{margin:6px 0}.eyebrow{color:var(--muted);margin-bottom:8px}.small,.back-top{font-size:.88rem;color:var(--muted)}.lead{font-style:italic;color:var(--muted)}
.toolbar{display:flex;flex-wrap:wrap;gap:10px;margin:16px 0}button{background:var(--navy);border:2px solid var(--navy);border-radius:6px;color:white;min-height:46px;padding:9px 16px;cursor:pointer}button:hover{background:#19545e}.secondary{background:white;color:var(--navy)}.secondary:hover{background:var(--panel-2)}#details-status{font-size:.9rem;font-weight:bold;color:var(--navy);min-height:1.6em;margin:8px 0 0}
.worksheet,.page{scroll-margin-top:92px}h2[tabindex="-1"]:focus{outline:none}
.meta{font-family:system-ui,sans-serif;font-size:.85rem;font-weight:600;color:var(--navy);border-left:4px solid var(--gold);padding:10px 14px;background:var(--cream);margin:0 0 16px}
.answer{margin:14px 0;min-width:0}.answer label{display:block;font-weight:bold;color:var(--navy);margin-bottom:7px;line-height:1.45}.answer input,.answer select{display:block;width:100%;min-height:46px;background:var(--panel);border:1px solid #929a98;border-radius:5px;padding:10px 12px;color:var(--text)}.details-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0 16px}
.prompt-block{margin:18px 0 22px;border-radius:6px;min-width:0}.prompt-head{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;background:var(--navy);color:#fff;border-radius:6px 6px 0 0;padding:10px 14px}.prompt-label{font-family:system-ui,sans-serif;font-size:.85rem;font-weight:600;letter-spacing:.3px;min-width:0}.prompt-head button{min-height:38px;padding:6px 14px;background:var(--gold);border-color:var(--gold);color:var(--navy);font-weight:bold;font-family:system-ui,sans-serif;font-size:.85rem}.prompt-head button:hover{background:#e3bd6a}
pre.prompt{white-space:pre-wrap;overflow-wrap:anywhere;font-family:Georgia,serif;font-size:.95rem;line-height:1.55;background:var(--panel);border:1px solid var(--border);border-top:0;border-radius:0 0 6px 6px;padding:16px 18px;margin:0;color:var(--text)}
.table-wrap{overflow-x:auto;margin:14px 0}table{border-collapse:collapse;width:100%;font-size:.92rem}th,td{border:1px solid var(--border);padding:8px 10px;text-align:left;vertical-align:top}th{background:var(--panel-2);color:var(--navy)}td:first-child{white-space:nowrap}
.back-top{border-top:1px solid #e6e0d5;padding-top:12px;margin-top:24px}footer{text-align:center;padding:20px;font-size:.85rem;color:var(--muted)}.skip-link{position:absolute;left:12px;top:-200px;background:white;padding:12px;z-index:10}.skip-link:focus{top:12px}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0 6px}.chip{display:inline-flex;flex-direction:column;align-items:flex-start;gap:1px;min-height:40px;padding:7px 13px;border:1px solid var(--border);border-radius:999px;background:var(--panel);color:var(--text);font-family:Georgia,serif;font-size:.92rem;line-height:1.25;text-align:left;cursor:pointer}.chip:hover{background:var(--panel-2)}.chip[aria-pressed="true"]{background:var(--navy);border-color:var(--navy);color:#fff}.chip .chip-sub{font-family:system-ui,sans-serif;font-size:.72rem;opacity:.72;letter-spacing:.2px}.chip[aria-pressed="true"] .chip-sub{opacity:.9}.stack-home{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 16px}.check{display:flex;align-items:flex-start;gap:12px;margin:12px 0;cursor:pointer}.check input{flex:0 0 auto;width:22px;height:22px;accent-color:var(--navy);margin:3px 0}.verdict{font-family:system-ui,sans-serif;font-size:.9rem;font-weight:600;color:var(--navy);background:var(--panel-2);border-left:4px solid var(--gold);padding:10px 14px;margin:14px 0}
.day-nav{position:sticky;top:env(safe-area-inset-top,0px);z-index:5;display:flex;flex-wrap:wrap;gap:8px;background:var(--cream);padding:10px 0;margin:0 0 10px;border-bottom:1px solid var(--border)}.day{display:inline-flex;flex-direction:column;justify-content:center;gap:1px;min-height:46px;padding:7px 14px;border:1px solid var(--border);border-radius:8px;background:white;color:var(--navy);text-decoration:none}.day:hover{background:var(--panel-2)}.day[aria-current="page"]{background:var(--navy);border-color:var(--navy);color:#fff}.day-k{font-weight:bold;font-size:.95rem;line-height:1.2}.day-d{font-family:system-ui,sans-serif;font-size:.74rem;opacity:.85}.jump{display:flex;flex-wrap:wrap;gap:8px 12px;align-items:center;margin:0 0 20px}.jump label{font-weight:bold;color:var(--navy)}.jump select{flex:1 1 260px;min-height:46px;padding:10px;border:1px solid var(--border);border-radius:5px;background:white;color:var(--text)}.page-hidden{display:none}.page-intro{background:var(--panel-2)}.pager{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;margin:0 0 24px}.pager-link{display:inline-block;padding:10px 16px;border:1px solid var(--border);border-radius:6px;background:white;text-decoration:none;color:var(--navy);min-height:46px;line-height:1.5}.pager-link:hover{background:var(--panel-2)}details.tools{padding:18px 24px}details.tools summary{cursor:pointer;font-weight:bold;color:var(--navy);font-size:1.1rem;list-style:none;display:flex;flex-wrap:wrap;gap:4px 12px;align-items:baseline;min-height:30px}details.tools summary::-webkit-details-marker{display:none}details.tools summary::before{content:"\\25B8";display:inline-block;color:var(--gold)}details.tools[open] summary::before{content:"\\25BE"}details.tools[open] summary{margin-bottom:6px;padding-bottom:10px;border-bottom:2px solid var(--gold)}.summary-line{font-size:.9rem;font-weight:normal;color:var(--muted);font-family:system-ui,sans-serif}
@media(max-width:700px){.details-grid,.stack-home{grid-template-columns:1fr}.day-nav{position:static}.worksheet,.page{scroll-margin-top:16px}.pager-link{flex:1 1 100%;text-align:center}}
@media(max-width:600px){.container{padding-block:14px;padding-inline:16px}.workbook-tools,.worksheet{padding:22px 16px}.toolbar button{flex:1 1 100%;width:100%}h2{font-size:1.35rem}pre.prompt{padding:14px 12px;font-size:.92rem}td:first-child{white-space:normal}}
@media(prefers-reduced-motion:reduce){*{scroll-behavior:auto!important}}
@media print{@page{size:auto;margin:16mm}.no-print,header,.skip-link,noscript,footer,.day-nav,.jump,.pager,details.tools,.draft-banner{display:none!important}body{background:white;color:black;font-size:10.5pt;line-height:1.45}.container{max-width:none;padding:0}.worksheet{box-shadow:none;border:0;border-radius:0;padding:0;margin:0 0 18pt;scroll-margin-top:0}.worksheet+.worksheet{break-before:page}h2{font-size:18pt;break-after:avoid}h3,.eyebrow,.meta,.prompt-head{break-after:avoid}p{margin:7pt 0}.meta{background:white;border-color:#777;color:black}.prompt-head{background:white;color:black;border:1px solid #777;border-bottom:0;border-radius:0}pre.prompt{border:1px solid #777;border-radius:0;background:white;font-size:9.5pt;break-inside:auto}a{color:black;text-decoration:none}.eyebrow{font-size:8pt;color:#444}th{background:#eee}.chip{border:1px solid #777;background:white;color:black;border-radius:4px}.chip[aria-pressed="true"]{font-weight:bold;background:#eee}.chip[aria-pressed="true"] .chip-name::before{content:"\\2713 "}.check input{display:inline-block}.verdict{background:white;border-color:#777;color:black}.page-hidden{display:block!important}.page-intro{background:white;border-bottom:1px solid #777}}"""

SCRIPT = r"""<script>(function(){
var KEY='__STORAGE_KEY__';
var FIELDS=[['d-pen','PEN NAME'],['d-title','WORKING TITLE'],['d-heat','HEAT'],['d-pov','POV'],['d-length','TARGET LENGTH'],['d-stop','STOP WORD']];
var STACK_FIELDS=[['s-genre','GENRE SHELF'],['s-heatband','HEAT BAND'],['s-seasondoes','SEASON DOES']];
var FALLBACK={'GENRE SHELF':'[genre shelf: choose one in the trope stack section]','HEAT BAND':'[heat band: clean 1–2 / warm 3 / spicy 4–5 / no romance thread]','WRAPPER':'[wrapper: click one in the trope stack section]','WRAPPER SEARCH':'[its search phrase]','CORE TROPES':'[core tropes: click up to three in the trope stack section]','SEASON DOES':'[one line, or "not sure yet"]','COSTUME SCORE':'[not scored yet]'};
var stack={wrapper:'',wrapperSearch:'',tropes:[],costume:[]};
var pres=Array.prototype.slice.call(document.querySelectorAll('pre.prompt, p.meta'));
pres.forEach(function(p){p.setAttribute('data-tpl',p.textContent);});
var status=document.getElementById('details-status');
function $(id){return document.getElementById(id);}
function val(id){var el=$(id);return el&&el.value?el.value.trim():'';}
function load(){try{var s=localStorage.getItem(KEY);return s?JSON.parse(s):{};}catch(e){return {};}}
function save(d){try{localStorage.setItem(KEY,JSON.stringify(d));return true;}catch(e){return false;}}
function persist(){var d={};FIELDS.concat(STACK_FIELDS).forEach(function(f){var v=val(f[0]);if(v)d[f[1]]=v;});d.STACK={wrapper:stack.wrapper,wrapperSearch:stack.wrapperSearch,tropes:stack.tropes.slice(),costume:stack.costume.slice()};return save(d);}
function heatBand(){var b=val('s-heatband');if(b)return b;var h=parseInt(val('d-heat'),10);if(!h)return '';if(h<=2)return 'clean or closed door (1–2)';if(h===3)return 'warm, on the page but soft (3)';return 'spicy, open door (4–5)';}
function costumeScore(){var n=stack.costume.length;if(val('s-seasondoes').length>25)n+=1;return Math.min(n,5);}
function verdict(n){if(n<=1)return 'right now this is a costume';if(n<=3)return 'halfway, the season is doing some work';return 'a real seasonal book, not a costume on a cover';}
function stackTouched(){return !!(stack.wrapper||stack.tropes.length||stack.costume.length||val('s-seasondoes'));}
function values(){var d={};FIELDS.forEach(function(f){var v=val(f[0]);if(v)d[f[1]]=v;});var g=val('s-genre');if(g)d['GENRE SHELF']=g;var hb=heatBand();if(hb)d['HEAT BAND']=hb;var sd=val('s-seasondoes');if(sd)d['SEASON DOES']=sd;if(stack.wrapper){d['WRAPPER']=stack.wrapper;d['WRAPPER SEARCH']=stack.wrapperSearch||stack.wrapper.toLowerCase();}if(stack.tropes.length)d['CORE TROPES']=stack.tropes.join(' + ');if(stackTouched()){var sc=costumeScore();d['COSTUME SCORE']=sc+' of 5, '+verdict(sc);}return d;}
function paintStack(){Array.prototype.forEach.call(document.querySelectorAll('button.chip[data-group="wrapper"]'),function(c){c.setAttribute('aria-pressed',c.getAttribute('data-value')===stack.wrapper?'true':'false');});Array.prototype.forEach.call(document.querySelectorAll('button.chip[data-group="trope"]'),function(c){c.setAttribute('aria-pressed',stack.tropes.indexOf(c.getAttribute('data-value'))>=0?'true':'false');});var ws=$('wrapper-status');if(ws){ws.textContent=stack.wrapper?('Wrapper: '+stack.wrapper+' (search phrase: '+stack.wrapperSearch+')'):'No wrapper chosen yet. Pick exactly one.';}var ts=$('trope-status');if(ts&&!ts.getAttribute('data-hold')){ts.textContent=stack.tropes.length+' of 3 selected'+(stack.tropes.length?(': '+stack.tropes.join(' + ')):'');}Array.prototype.forEach.call(document.querySelectorAll('input[data-costume]'),function(b){b.checked=stack.costume.indexOf(parseInt(b.getAttribute('data-costume'),10))>=0;});var v=$('costume-verdict');if(v){if(stackTouched()){var sc=costumeScore();var vt=verdict(sc);v.textContent='Score: '+sc+' of 5. '+vt.charAt(0).toUpperCase()+vt.slice(1)+'.';}else{v.textContent='Tick the points that are true for your book. The score fills [COSTUME SCORE] in the prompts.';}}}
function updateSummary(d){var el=$('details-summary');if(!el)return;var a=[];if(d['PEN NAME'])a.push(d['PEN NAME']);if(d['WORKING TITLE'])a.push(d['WORKING TITLE']);if(d['HEAT'])a.push('heat '+d['HEAT']+'/5');if(d['POV'])a.push(d['POV']);if(d['TARGET LENGTH'])a.push(d['TARGET LENGTH']+' words');var b=[];if(stack.wrapper)b.push(stack.wrapper);if(stack.tropes.length)b.push(stack.tropes.join(' + '));if(stackTouched())b.push('Costume Test '+costumeScore()+' of 5');el.textContent=(a.length?a.join(' · '):'Not filled in yet. Open to fill them in once.')+(b.length?(' · Trope stack: '+b.join(' · ')):'');}
function render(){var d=values();pres.forEach(function(p){var t=p.getAttribute('data-tpl');Object.keys(d).forEach(function(k){t=t.split('['+k+']').join(d[k]);});Object.keys(FALLBACK).forEach(function(k){if(!(k in d))t=t.split('['+k+']').join(FALLBACK[k]);});p.textContent=t;});var n=FIELDS.filter(function(f){return !!val(f[0]);}).length;if(status){status.textContent=n?('Filled in: '+n+' of '+FIELDS.length+' details. Prompts are updated on every page.'):'';}paintStack();updateSummary(d);}
var saved=load();
var detailsBox=$('pack-tools');if(detailsBox&&!Object.keys(saved).filter(function(k){return k!=='STACK';}).length)detailsBox.open=true;
if(saved.STACK){stack.wrapper=saved.STACK.wrapper||'';stack.wrapperSearch=saved.STACK.wrapperSearch||'';stack.tropes=Array.isArray(saved.STACK.tropes)?saved.STACK.tropes.slice(0,3):[];stack.costume=Array.isArray(saved.STACK.costume)?saved.STACK.costume.filter(function(x){return typeof x==='number';}):[];}
FIELDS.concat(STACK_FIELDS).forEach(function(f){var el=$(f[0]);if(!el)return;if(saved[f[1]])el.value=saved[f[1]];var h=function(){render();if(!persist()&&status){status.textContent='Prompts updated. This browser is not saving your details, so re-enter them next visit.';}};el.addEventListener('input',h);el.addEventListener('change',h);});
render();
var clearBtn=$('clear-details');
if(clearBtn){clearBtn.addEventListener('click',function(){FIELDS.forEach(function(f){var el=$(f[0]);if(el)el.value='';});persist();render();if(status)status.textContent='Details cleared.';});}
var clearStack=$('clear-stack');
if(clearStack){clearStack.addEventListener('click',function(){stack={wrapper:'',wrapperSearch:'',tropes:[],costume:[]};STACK_FIELDS.forEach(function(f){var el=$(f[0]);if(el)el.value='';});var ts=$('trope-status');if(ts)ts.removeAttribute('data-hold');persist();render();});}
document.addEventListener('click',function(e){var c=e.target&&e.target.closest?e.target.closest('button.chip'):null;if(!c)return;var g=c.getAttribute('data-group'),v=c.getAttribute('data-value');if(g==='wrapper'){if(stack.wrapper===v){stack.wrapper='';stack.wrapperSearch='';}else{stack.wrapper=v;stack.wrapperSearch=c.getAttribute('data-search')||'';}}else if(g==='trope'){var i=stack.tropes.indexOf(v);if(i>=0){stack.tropes.splice(i,1);}else if(stack.tropes.length>=3){var ts=$('trope-status');if(ts){ts.textContent='Three at most. Unselect one before adding '+v+'.';ts.setAttribute('data-hold','1');setTimeout(function(){ts.removeAttribute('data-hold');paintStack();},2500);}return;}else{stack.tropes.push(v);}}persist();render();});
document.addEventListener('change',function(e){var b=e.target;if(!b||!b.getAttribute||b.getAttribute('data-costume')===null)return;var i=parseInt(b.getAttribute('data-costume'),10);var at=stack.costume.indexOf(i);if(b.checked&&at<0)stack.costume.push(i);if(!b.checked&&at>=0)stack.costume.splice(at,1);persist();render();});
document.addEventListener('click',function(e){var b=e.target&&e.target.closest?e.target.closest('button.copy'):null;if(!b)return;var pre=document.getElementById(b.getAttribute('data-for'));if(!pre)return;var text=pre.textContent;var orig=b.getAttribute('data-label')||b.textContent;b.setAttribute('data-label',orig);
var done=function(){b.textContent='Copied';setTimeout(function(){b.textContent=orig;},1600);};
var fail=function(){try{var r=document.createRange();r.selectNodeContents(pre);var s=window.getSelection();s.removeAllRanges();s.addRange(r);pre.focus();}catch(err){}b.textContent='Selected: press Ctrl+C or Cmd+C';setTimeout(function(){b.textContent=orig;},3000);};
try{if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(text).then(done,fail);}else{fail();}}catch(err){fail();}});
var sel=document.getElementById('page-select');
if(sel){sel.addEventListener('change',function(){if(sel.value){location.hash=sel.value;sel.value='';}});}
var PAGE_IDS=__PAGE_IDS__;var pageEls=PAGE_IDS.map(function(id){return $(id);}).filter(Boolean);
function showPage(pid){pageEls.forEach(function(p){p.classList.toggle('page-hidden',p.id!==pid);});Array.prototype.forEach.call(document.querySelectorAll('a.day'),function(a){if(a.getAttribute('href')==='#'+pid)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');});try{localStorage.setItem(KEY+':page',pid);}catch(e){}}
function focusHeading(el){var hh=el&&el.querySelector?el.querySelector('h2'):null;if(hh){hh.setAttribute('tabindex','-1');hh.focus({preventScroll:true});}}
function route(){var h=(location.hash||'').replace(/^#/,'');if(!h){var last='';try{last=localStorage.getItem(KEY+':page')||'';}catch(e){}showPage(PAGE_IDS.indexOf(last)>=0?last:'start-here');return;}if(PAGE_IDS.indexOf(h)>=0){showPage(h);var pg=$(h);if(pg){pg.scrollIntoView();focusHeading(pg);}return;}var t=$(h);if(!t){showPage('start-here');return;}var within=t.closest?t.closest('.page'):null;if(within)showPage(within.id);if(h==='pack-tools'&&detailsBox)detailsBox.open=true;t.scrollIntoView();focusHeading(t);}
window.addEventListener('hashchange',route);route();
})();</script>"""

def build(md_text, cfg):
    title, lead, sections, footer = parse(md_text)
    wrappers = cfg["wrappers"]
    total_prompts = sum(1 for s in sections if s["heading"].startswith("Prompt "))
    section_html, section_titles, stack_sid = {}, {}, None
    for s in sections:
        if any(b[0] == "table" and b[1] and b[1][0] and b[1][0][0].startswith("Wrapper") for b in s["blocks"]):
            stack_sid = slug(s["heading"])
    for s in sections:
        h = s["heading"]; m = re.match(r"Prompt (\d+) — (.+)", h)
        if m:
            num, name = m.group(1), m.group(2); sid = f"prompt-{num}"; eyebrow = f"Prompt {num} / {total_prompts:02d}"; fence_prefix = f"p{int(num):02d}"; h2 = name
        else:
            sid = slug(h); eyebrow = "Start here"; fence_prefix = sid; h2 = h
        out = [f'<section class="worksheet" id="{sid}" aria-labelledby="heading-{sid}">', f'<div class="eyebrow">{esc(eyebrow)}</div>', f'<h2 id="heading-{sid}">{inline(h2)}</h2>']
        blocks = s["blocks"]; fence_n = 0; k = 0; first_para = True
        while k < len(blocks):
            kind, val = blocks[k]
            if sid == stack_sid:
                handled, widget = stack_widget(kind, val, wrappers)
                if handled: out.append(widget); k += 1; continue
            if kind == "para":
                lab = re.fullmatch(r"\*\*(.+?)\*\*:?", val)
                if lab and k + 1 < len(blocks) and blocks[k + 1][0] == "fence":
                    fence_n += 1
                    fid = "house-rules-block" if "house-rules" in sid else f"{fence_prefix}-{chr(96 + fence_n)}"
                    out.append(f'<div class="prompt-block"><div class="prompt-head"><span class="prompt-label">{inline(lab.group(1))}</span><button type="button" class="copy no-print" data-for="{fid}" aria-label="Copy: {esc(lab.group(1))}">Copy prompt</button></div><pre class="prompt" id="{fid}" tabindex="0">{esc(blocks[k + 1][1])}</pre></div>')
                    k += 2; continue
                if m and first_para and val.startswith("*") and val.endswith("*"): out.append(f'<p class="meta">{inline(val.strip("*"))}</p>')
                else: out.append(f"<p>{inline(val)}</p>")
                first_para = False; k += 1; continue
            if kind == "fence":
                fence_n += 1; fid = "house-rules-block" if "house-rules" in sid else f"{fence_prefix}-{chr(96 + fence_n)}"
                out.append(f'<div class="prompt-block"><div class="prompt-head"><span class="prompt-label">Prompt</span><button type="button" class="copy no-print" data-for="{fid}">Copy prompt</button></div><pre class="prompt" id="{fid}" tabindex="0">{esc(val)}</pre></div>'); k += 1; continue
            if kind == "list": out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in val) + "</ul>"); k += 1; continue
            if kind == "olist": out.append("<ol>" + "".join(f"<li>{inline(x)}</li>" for x in val) + "</ol>"); k += 1; continue
            if kind == "table":
                head, rows = val[0], val[1:]
                t = ['<div class="table-wrap"><table><thead><tr>' + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"]
                for r in rows:
                    r = r + [""] * (len(head) - len(r)); t.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
                t.append("</tbody></table></div>"); out.append("".join(t)); k += 1; continue
            k += 1
        out.append('<p class="back-top no-print"><a href="#pack-tools">Back to your details</a></p></section>')
        section_html[sid] = "\n".join(out); section_titles[sid] = re.sub(r"<[^>]+>", "", inline(h2))

    pages = [dict(p) for p in cfg["pages"]]
    for pg in pages: pg["sections"] = [stack_sid if s == "STACK" else s for s in pg["sections"]]
    assigned = {sid for pg in pages for sid in pg["sections"]}
    for sid in section_html:
        if sid not in assigned: pages[-1]["sections"].append(sid)
    def plist(pg):
        names = []
        for sid in pg["sections"]:
            m2 = re.match(r"prompt-(\d+)", sid); names.append(f'<a href="#{sid}">{("Prompt " + m2.group(1) + ": ") if m2 else ""}{esc(section_titles.get(sid, sid))}</a>')
        return ", ".join(names)
    pages_out = []
    for i, pg in enumerate(pages):
        intro = [f'<section class="worksheet page-intro" aria-labelledby="heading-{pg["id"]}">', f'<div class="eyebrow">{esc(pg["eyebrow"])}</div>', f'<h2 id="heading-{pg["id"]}">{esc(pg["title"])}</h2>']
        for para in pg.get("paras", []): intro.append(f"<p>{esc(para)}</p>")
        if "leave" in pg:
            intro.append(f'<p><strong>Leave with:</strong> {esc(pg["leave"])}</p>')
            intro.append(f'<p><strong>Worksheets:</strong> {esc(pg["worksheets"])}. <strong>Open the class</strong> with <a href="#prompt-02">Prompt 02, the class check-in</a>. <strong>Stuck or low on energy?</strong> <a href="#prompt-13">Prompt 13</a> has the small moves. <strong>After the block:</strong> log it with <a href="#prompt-14">Prompt 14</a>.</p>')
            intro.append(f'<p>{esc(pg["note"])}</p>')
        intro.append(f'<p><strong>On this page:</strong> {plist(pg)}.</p>')
        if "between" in pg: intro.append(f'<p><strong>Between classes:</strong> {esc(pg["between"])}</p>')
        intro.append("</section>")
        prev_link = f'<a class="pager-link" href="#{pages[i-1]["id"]}">Previous: {esc(pages[i-1]["nav"])} · {esc(pages[i-1]["sub"])}</a>' if i > 0 else "<span></span>"
        next_link = f'<a class="pager-link" href="#{pages[i+1]["id"]}">Next: {esc(pages[i+1]["nav"])} · {esc(pages[i+1]["sub"])}</a>' if i + 1 < len(pages) else "<span></span>"
        body = "\n".join(section_html[sid] for sid in pg["sections"] if sid in section_html)
        pages_out.append(f'<div class="page" id="{pg["id"]}">\n' + "\n".join(intro) + "\n" + body + f'\n<div class="pager no-print">{prev_link}{next_link}</div>\n</div>')
    pages_html = "\n".join(pages_out)
    page_ids_js = "[" + ",".join(f"'{pg['id']}'" for pg in pages) + "]"
    day_nav = '<nav class="day-nav no-print" id="day-nav" aria-label="Pages">' + "".join(f'<a class="day" href="#{pg["id"]}"><span class="day-k">{esc(pg["nav"])}</span><span class="day-d">{esc(pg["sub"])}</span></a>' for pg in pages) + "</nav>"
    groups = []
    for pg in pages:
        opts = ""
        for sid in pg["sections"]:
            if sid not in section_html: continue
            m3 = re.match(r"prompt-(\d+)", sid); opts += f'<option value="{sid}">{esc(("Prompt " + m3.group(1) + " · ") if m3 else "")}{esc(section_titles.get(sid, sid))}</option>'
        groups.append(f'<optgroup label="{esc(pg["nav"] + " · " + pg["sub"])}">{opts}</optgroup>')
    jump = '<div class="jump no-print"><label for="page-select">Jump to a prompt</label><select id="page-select"><option value="">Choose a prompt or section</option>' + "".join(groups) + "</select></div>"
    course_tag = lead[1] if len(lead) > 1 else ""; lead_text = lead[0] if lead else ""
    tools = f"""<details class="workbook-tools tools" id="pack-tools"><summary><span>Your details</span> <span class="summary-line" id="details-summary">Not filled in yet. Open to fill them in once.</span></summary>
<p>Fill these in once. Every prompt below swaps in your answers wherever it shows <strong>[PEN NAME]</strong>, <strong>[WORKING TITLE]</strong>, <strong>[HEAT]</strong>, <strong>[POV]</strong>, <strong>[TARGET LENGTH]</strong>, or <strong>[STOP WORD]</strong>. Your details stay <strong>in this browser on this device</strong>; nothing is sent to Jessica or anywhere else. Any other bracket, you fill in as you paste.</p>
<div class="details-grid no-print">
<div class="answer"><label for="d-pen">Pen name</label><input id="d-pen" type="text" autocomplete="off" maxlength="80" placeholder="e.g. Maren Hale"></div>
<div class="answer"><label for="d-title">Working title</label><input id="d-title" type="text" autocomplete="off" maxlength="120" placeholder="e.g. {esc(cfg.get('example_title','Snowed In at the Bookshop'))}"></div>
<div class="answer"><label for="d-heat">Heat level (out of 5)</label><select id="d-heat"><option value="">Choose</option><option value="1">1 · clean, closed door</option><option value="2">2 · sweet, closed door</option><option value="3">3 · warm, on the page but soft</option><option value="4">4 · open door</option><option value="5">5 · fully explicit</option></select></div>
<div class="answer"><label for="d-pov">Point of view</label><select id="d-pov"><option value="">Choose</option><option value="single POV, first person">Single POV, first person</option><option value="single POV, third person">Single POV, third person</option><option value="dual POV, first person">Dual POV, first person</option><option value="dual POV, third person">Dual POV, third person</option></select></div>
<div class="answer"><label for="d-length">Target length (words)</label><input id="d-length" type="text" inputmode="numeric" autocomplete="off" maxlength="12" placeholder="e.g. 25,000"></div>
<div class="answer"><label for="d-stop">Your stop word</label><input id="d-stop" type="text" autocomplete="off" maxlength="40" placeholder="e.g. TIMBER"></div>
</div>
<div class="toolbar no-print"><button type="button" class="copy" data-for="house-rules-block">Copy the house rules</button><button type="button" class="secondary" id="clear-details">Clear my details</button></div>
<p id="details-status" role="status" aria-live="polite"></p>
<p class="small">Each prompt has its own Copy button. To keep a paper copy, use your browser's print command; buttons and this box stay out of the printout, and every page prints. The worksheets themselves live in the {cfg['workbook_link_html']}; this pack adds the Claude prompt for each page.</p>
</details>
<p class="lead">{inline(lead_text)}</p>
<noscript><p class="warning">JavaScript is off. You can read, print, and copy the prompts by hand, but the Copy buttons and the automatic fill-in of your details will not work.</p></noscript>"""
    script = SCRIPT.replace("__PAGE_IDS__", page_ids_js).replace("__STORAGE_KEY__", cfg["storage_key"])
    banner = cfg.get("banner_html", "")
    body = f"""<a class="skip-link" href="#pack-tools">Skip to prompts</a>
<header><div class="brand">The Invisible Pen</div><h1>{cfg['h1_html']}</h1><p>Your story. Your pace. Your release date.</p><div class="course-tag">{esc(course_tag)}</div></header>
{banner}
<main class="container">
{tools}
{day_nav + jump}
{pages_html}
</main><footer>{inline(footer) if footer else '© Clark Publishing House LLC · The Invisible Pen'}</footer>
{script}"""
    return f"""<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="referrer" content="no-referrer">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src 'self' data:; connect-src 'none'; form-action 'none'; base-uri 'none'; object-src 'none'">
<meta name="description" content="{esc(cfg['description'])}">
<title>{esc(cfg['title'])}</title><style>{CSS}</style></head>
<body>
{body}
</body>
</html>
"""
