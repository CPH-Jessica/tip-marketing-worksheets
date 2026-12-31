#!/usr/bin/env python3
"""Build the Seasonal Novella Write-Along pages from seasons.json.

  python3 tools/build_cohort.py                # shared pages + every cohort that is not 'delivered'
  python3 tools/build_cohort.py beach-read-2027

Shared pages (seasonal-trope-workbook.html, seasonal-marketing-planner.html,
seasonal-calendar.html, index.html) are written next to this folder's README.
Each cohort gets cohorts/<id>/ with student-workbook.html, instructor-workbook.html,
signup.html, prompts.md and prompts.html. A cohort whose status is 'draft' gets a
visible banner on every page until the status is changed.
"""
import datetime, html, json, pathlib, re, sys, urllib.parse
HERE = pathlib.Path(__file__).resolve().parent
S = HERE.parent; T = S / "templates"; C = S / "cohorts"
sys.path.insert(0, str(HERE)); import build_prompt_pack as bpp

CFG = json.load(open(S / "seasons.json", encoding="utf-8"))
WAVES, COHORTS = CFG["waves"], CFG["cohorts"]
WAVE_ORDER = list(WAVES)
BLOCKS = "Every class protects 45 minutes for your manuscript: 10 minutes check-in and goal, 10 minutes mini-lesson, 25 minutes quiet writing or revision, 5 minutes break, 15 minutes optional coaching, 20 minutes quiet writing or revision, 5 minutes save and commit."
EXAMPLE_TITLES = {"christmas": "Snowed In at the Bookshop", "summer": "Last Summer at the Lake House", "spring": "The Wedding Season Bet", "valentines": "The Anti-Valentine's Pact", "spooky": "The Innkeeper's Ghost", "autumn": "Cider Mill Second Chances"}

def dt(iso): return datetime.date.fromisoformat(iso)
def f_long(x): return x.strftime("%A, %B %-d, %Y")
def f_wd_md(x): return x.strftime("%A, %B %-d")
def f_short(x): return x.strftime("%a %b %-d")
def f_md(x): return x.strftime("%B %-d")
def f_s(x): return x.strftime("%b %-d")
def group_months(dates, joiner):
    groups = []
    for x in dates:
        if groups and groups[-1][0] == x.month: groups[-1][1].append(str(x.day))
        else: groups.append([x.month, [str(x.day)], x.strftime("%B")])
    return joiner.join(f"{g[2]} {', '.join(g[1])}" for g in groups)

def tokens_for(cid, co):
    w = WAVES[co["wave"]]; cl = [dt(x) for x in co["classes"]]; draft = dt(co["draftTarget"])
    t = {}
    for i, x in enumerate(cl, 1):
        t[f"C{i}_LONG"] = f_long(x); t[f"C{i}_WD_MD"] = f_wd_md(x); t[f"C{i}_SHORT"] = f_short(x); t[f"C{i}_MD"] = f_md(x); t[f"C{i}_S"] = f_s(x); t[f"C{i}_UPPER"] = f_long(x).upper()
    t.update(DRAFT_MD=f_md(draft), DRAFT_S=f_s(draft), YEAR=str(cl[0].year), C1_MONTH=cl[0].strftime("%B"),
             DATE_RANGE=f"{f_md(cl[0])} – {f_md(cl[-1])}, {cl[-1].year}", DATE_LIST=group_months(cl, " &amp; ") + f", {cl[-1].year}",
             REST_DATES=group_months(cl[1:], " and "),
             TIME_LONG=co["timeLong"], TIME_ET=co["timeET"], TIME_PM=co["timePM"], TIME_UPPER=co["timeLong"].upper().replace("–", "-"),
             CLOCK_NOTE=co["clockNote"], CLOCK_CHANGE_MONTH=co["clockChangeMonth"], PRICE=co["price"], CHECKOUT_URL=co["checkoutUrl"],
             SLUG=cid, COURSE_NAME=co["courseName"], COURSE_SHORT=co["courseShort"], COURSE_SHORT_UPPER=co["courseShort"].upper(), WORKSHOP_NAME=co["workshopName"],
             BOOK=co["book"], BOOK_TITLE_CASE=co["bookTitleCase"], HOL=co["hol"], HOL_ADJ=co["holAdj"], HOL_CAP=co["holCap"], HOL_CAP_ADJ=co["holAdj"][:1].upper() + co["holAdj"][1:],
             EXAMPLE_PRESSURE=co["examplePressure"], RUNWAY_NOTE=co["runwayNote"],
             INQUIRY_TAG=co["courseShort"].upper() + " WORKSHOP", INQUIRY_TAG_URL=urllib.parse.quote(co["courseShort"].upper() + " WORKSHOP"),
             WAVE_LABEL=w["label"], SEASON_NOUN=w["seasonNoun"], SEASON_NOUN_CAP=w["seasonNoun"][:1].upper() + w["seasonNoun"][1:], SEASON_TIME=w["seasonTime"],
             SEASON_EVENT=w["seasonEvent"], SEASON_MOMENT=w["seasonMoment"], OFF_MONTH=w["offMonth"], KW=w["kw"], ADJ=w["adj"], KW_TITLE=w["kwTitle"], PROMISE=w["promise"],
             TAGS_ROM=" ".join("#" + x for x in w["tags"]), TAGS_NOROM=" ".join("#" + x for x in w["tagsNoRom"]), SEARCH_EXAMPLES=w["searchExamples"], SEARCH_EXAMPLE_PLAIN=w["searchExamplePlain"],
             TIME_MARKERS=w["timeMarkers"], BUY_WINDOW_TEXT=w["buyWindowText"], SWEET_SPOT_TEXT=w["sweetSpotText"],
             WRAPPER_TABLE_ROWS="\n".join(f"| {n} | {sw} |" for n, sw in w["wrappers"]),
             TROPE_WORKBOOK_NAME="Seasonal Trope Workbook", TROPE_WORKBOOK_HREF="../../seasonal-trope-workbook.html", PLANNER_NAME="Seasonal Marketing Planner", PLANNER_HREF="../../seasonal-marketing-planner.html",
             CONTEXT_HEADING=f"This Season &mdash; {w['seasonNoun'][:1].upper() + w['seasonNoun'][1:]} Is Our Focus")
    # signup wave cards: this cohort's wave, then the next two waves of the year
    i0 = WAVE_ORDER.index(co["wave"]); nxt = [WAVES[WAVE_ORDER[(i0 + k) % len(WAVE_ORDER)]] for k in (1, 2)]
    cards = [f'<div class="wave {w["cls"]}"><div class="emoji">{w["emoji"]}</div><h3>{html.escape(w["label"], quote=False)}</h3><div class="window"><b>Our class project</b><br>{html.escape(co["bookTitleCase"], quote=False)} draft target: <b>{f_s(draft)}</b><br><b>You choose your release date</b></div></div>']
    for n in nxt:
        cards.append(f'<div class="wave {n["cls"]}"><div class="emoji">{n["emoji"]}</div><h3>{html.escape(n["label"], quote=False)}</h3><div class="window"><b>For a future project</b><br>Keep {html.escape(n["seasonNoun"], quote=False)} ideas on your list<br>Our five-week focus is {html.escape(w["seasonNoun"], quote=False)}</div></div>')
    t["WAVE_CARDS"] = '    <div class="waves">\n      ' + "\n      ".join(cards) + "\n"
    return t

def fill(text, t):
    out = re.sub(r"\{\{([A-Z_0-9]+)\}\}", lambda m: t.get(m.group(1), m.group(0)), text)
    left = sorted(set(re.findall(r"\{\{[A-Z_0-9]+\}\}", out)))
    if left: print("  WARNING unfilled tokens:", left)
    return out

def banner_html(co):
    if co.get("status") != "draft": return ""
    msg = co.get("_draftBanner", "DRAFT: dates, price, and checkout link are proposals until confirmed.")
    return f'<div class="draft-banner" role="status" style="background:#fff4dc;border:2px solid #9d681b;color:#5a3a06;font-family:system-ui,sans-serif;font-weight:600;text-align:center;padding:10px 16px">{html.escape(msg, quote=False)}</div>'

def with_banner(page_html, co):
    b = banner_html(co)
    if not b or "</header>" not in page_html: return page_html
    return page_html.replace("</header>", "</header>\n" + b, 1)

def pages_for(co, t):
    hol = co["hol"]
    return [
        {"id": "start-here", "nav": "Start here", "sub": "Before Class 1", "eyebrow": "Start here · Before Class 1, and the check-in at the start of every class", "title": "Set up once, then reuse every week",
         "paras": ["Read how the pack works, paste the house rules into your book Project with Prompt 01, and keep Prompt 02, the class check-in, handy. Everything on this page is reused for all five weeks. Your details box above feeds every prompt on every page."],
         "sections": ["how-to-use-this-pack", "the-five-class-path-and-the-prompts", "the-house-rules", "prompt-01", "prompt-02"]},
        {"id": "class-1", "nav": "Class 1", "sub": t["C1_SHORT"], "eyebrow": f"Class 1 of 5 · {t['C1_LONG']} · {t['TIME_LONG']}", "title": "Choose your novella. Begin.", "leave": "A novella brief, a writing plan, and a scene segment.", "worksheets": "3 to 7",
         "note": "Build your trope stack first, then take the fast lane if you want words on the page inside this class. The full Prompts 03 to 06 are for the work blocks between classes. " + BLOCKS,
         "between": f"By {t['C2_MD']}: try two manageable 20-minute work blocks, or a smaller agreed alternative. Bring one passage or question.",
         "sections": ["STACK", "the-fast-lane", "prompt-03", "prompt-04", "prompt-05", "prompt-06", "prompt-07"]},
        {"id": "class-2", "nav": "Class 2", "sub": t["C2_SHORT"], "eyebrow": f"Class 2 of 5 · {t['C2_LONG']} · {t['TIME_LONG']}", "title": f"Make the {hol} matter.", "leave": "A scene with a clear want, obstacle, and turn.", "worksheets": "8",
         "note": "Run Prompt 08 in Block 1. For Block 2, co-write with Prompt 07B and finish with the quality check in Prompt 07C, both on the Class 1 page.",
         "between": f"By {t['C3_MD']}: repeat the work blocks that proved feasible. Draft the next connected scene or repair one chosen issue. Bring the weakest transition or question.", "sections": ["prompt-08"]},
        {"id": "class-3", "nav": "Class 3", "sub": t["C3_SHORT"], "eyebrow": f"Class 3 of 5 · {t['C3_LONG']} · {t['TIME_LONG']}", "title": "Connect the middle.", "leave": "A repaired story link and a remaining-work list.", "worksheets": "9",
         "note": "Prompt 09 rebuilds the Story State Ledger from your actual pages before it checks anything, so have the chapters you have drafted in your Project.",
         "between": f"By {t['C4_MD']}: tackle the highest-priority gap. Simplify scope if needed; do not double homework to catch up. Bring your ending plan or one passage.", "sections": ["prompt-09"]},
        {"id": "class-4", "nav": "Class 4", "sub": t["C4_SHORT"], "eyebrow": f"Class 4 of 5 · {t['C4_LONG']} · {t['TIME_LONG']}", "title": "Move toward the ending.", "leave": "An ending or priority scene moved forward, plus a short quality-check list.", "worksheets": "10",
         "note": "If your draft is already complete, Prompt 10 runs one focused revision pass instead of drafting.",
         "between": f"By {t['DRAFT_MD']}: aim to complete the draft, read one passage aloud, and list editing and production tasks. Bring your draft, or unfinished scenes and a completion question, to the final class.", "sections": ["prompt-10"]},
        {"id": "class-5", "nav": "Class 5", "sub": t["C5_SHORT"], "eyebrow": f"Class 5 of 5 · {t['C5_LONG']} · {t['TIME_LONG']}", "title": "Review. Strengthen. Plan.", "leave": "A stronger passage and your individual next-stage plan.", "worksheets": "11 and 15",
         "note": "Keep the writing blocks for the manuscript. Run the edit sequence on one chapter in class, then set your next clear commitment.",
         "between": "After class: date your completion, revision, editing, and release work with Prompts 15 to 17 on the Any time page. Your release date is your choice; no further class is assumed.", "sections": ["prompt-11", "prompt-15"]},
        {"id": "any-time", "nav": "Any time", "sub": "Toolkit", "eyebrow": "Any class or work block", "title": "The toolkit",
         "paras": ["Coaching prep, the small moves for when you are stuck, the work-block log, your release runway, the reader-facing promise, and the scene workbench. Use whichever one the moment needs."],
         "sections": ["prompt-12", "prompt-13", "prompt-14", "prompt-16", "prompt-17", "prompt-18"]},
    ]

def build_cohort(cid):
    co = COHORTS[cid]; w = WAVES[co["wave"]]; t = tokens_for(cid, co)
    out = C / cid; out.mkdir(parents=True, exist_ok=True)
    for name in ("student-workbook.html", "instructor-workbook.html", "signup.html"):
        page = with_banner(fill((T / name).read_text(encoding="utf-8"), t), co)
        (out / name).write_text(page, encoding="utf-8")
    md = fill((T / "prompt-pack.md").read_text(encoding="utf-8"), t)
    (out / "prompts.md").write_text(md, encoding="utf-8")
    pcfg = {"title": f"{co['courseShort']} Prompt Pack | The Invisible Pen", "h1_html": f"{html.escape(co['courseShort'], quote=False)}<br>Prompt Pack",
            "description": f"Claude prompts that pair with the 18 worksheets of the {co['courseShort']} Student Workbook, built on the plan, draft, and edit pipeline.",
            "workbook_link_html": f'<a href="student-workbook.html"><strong>{html.escape(co["courseShort"], quote=False)} Student Workbook</strong></a>',
            "storage_key": f"tip-{cid}-prompt-pack", "wrappers": w["wrappers"], "example_title": EXAMPLE_TITLES.get(co["wave"], "My Seasonal Novella"),
            "pages": pages_for(co, t), "banner_html": banner_html(co)}
    (out / "prompts.html").write_text(bpp.build(md, pcfg), encoding="utf-8")
    print(f"built cohort {cid} -> {out.relative_to(S)}")

def build_shared():
    themes = {k: {kk: v[kk] for kk in ("label", "emoji", "cls", "buy", "releaseBy", "sweet", "releaseByMD", "kw", "adj", "kwTitle", "promise", "promiseNoRom", "tags", "tagsNoRom", "wrappers")} for k, v in WAVES.items()}
    tw = (T / "seasonal-trope-workbook.html").read_text(encoding="utf-8")
    tw = tw.replace("/*__THEMES__*/{}", json.dumps(themes, ensure_ascii=False, indent=2))
    tw = tw.replace("/*__DEFAULT_WAVES__*/{}", json.dumps({k: {"title": "", "wrapper": None, "tropes": [], "costume": [], "seasonDoes": ""} for k in WAVES}, ensure_ascii=False))
    tw = tw.replace('/*__FIRST_WAVE__*/""', json.dumps(WAVE_ORDER[0]))
    (S / "seasonal-trope-workbook.html").write_text(tw, encoding="utf-8")
    def mmdd(md_): return f"-{md_[0] + 1:02d}-{md_[1]:02d}"
    waves = {"none": {"label": "Pick a wave…", "emoji": "📘", "cls": "none", "releaseBy": None, "hardEnd": None, "opens": None}}
    for k, v in WAVES.items(): waves[k] = {"label": v["label"], "emoji": v["emoji"], "cls": v["cls"], "releaseBy": mmdd(v["releaseByMD"]), "hardEnd": mmdd(v["hardEndMD"]), "opens": mmdd(v["opensMD"])}
    pl = (T / "seasonal-marketing-planner.html").read_text(encoding="utf-8").replace("/*__WAVES__*/{}", json.dumps(waves, ensure_ascii=False, indent=2))
    (S / "seasonal-marketing-planner.html").write_text(pl, encoding="utf-8")
    cal = (T / "seasonal-calendar.html").read_text(encoding="utf-8").replace("/*__WAVES__*/{}", json.dumps({k: {kk: v[kk] for kk in ("label", "emoji", "buy", "releaseBy", "sweet", "releaseByMD", "hardEndMD", "opensMD")} for k, v in WAVES.items()}, ensure_ascii=False, indent=2))
    (S / "seasonal-calendar.html").write_text(cal, encoding="utf-8")
    rows = []
    for cid, co in COHORTS.items():
        w = WAVES[co["wave"]]; cl = [dt(x) for x in co["classes"]]
        base = co.get("outputDir", f"cohorts/{cid}")
        links = [("Student Workbook", f"{base}/student-workbook.html"), ("Prompt Pack", f"{base}/prompts.html" if "outputDir" not in co else f"{base}/holiday-novella-prompts.html"), ("Instructor Workbook", f"{base}/instructor-workbook.html"), ("Sign-up page", f"{base}/signup.html")]
        rows.append(f'<tr><td>{w["emoji"]} {html.escape(co["courseName"], quote=False)}</td><td>{html.escape(f_md(cl[0]))} – {html.escape(f_md(cl[-1]))}, {cl[-1].year}</td><td>{html.escape(co["status"])}</td><td>' + " · ".join(f'<a href="{h}">{n}</a>' for n, h in links) + "</td></tr>")
    wave_rows = "".join(f'<tr><td>{v["emoji"]} {html.escape(v["label"], quote=False)}</td><td>{html.escape(v["buy"])}</td><td>{html.escape(v["releaseBy"])}</td><td>{html.escape(v["sweet"])}</td></tr>' for v in WAVES.values())
    idx = (T / "index.html").read_text(encoding="utf-8").replace("{{COHORT_ROWS}}", "".join(rows)).replace("{{WAVE_ROWS}}", wave_rows)
    (S / "index.html").write_text(idx, encoding="utf-8")
    print("built shared pages: seasonal-trope-workbook.html, seasonal-marketing-planner.html, seasonal-calendar.html, index.html")

if __name__ == "__main__":
    build_shared()
    ids = sys.argv[1:] or [k for k, v in COHORTS.items() if v.get("status") != "delivered"]
    for cid in ids:
        if COHORTS[cid].get("status") == "delivered" and "outputDir" in COHORTS[cid]:
            print(f"skip {cid}: delivered pages live in {COHORTS[cid]['outputDir']}"); continue
        build_cohort(cid)
