#!/usr/bin/env python3
"""Turn the delivered Q4 Holiday pages into season-neutral templates.

Reads the Christmas 2026 originals in q4-holiday-workshop/ and writes
templates/ with {{TOKENS}} where the season, dates, price and links were.
Re-run it if the Q4 originals change. build_cohort.py fills the tokens.
"""
import re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
Q4 = ROOT / "q4-holiday-workshop"
OUT = ROOT / "seasonal-novella" / "templates"
OUT.mkdir(parents=True, exist_ok=True)

def apply(text, rules, name):
    for old, new in rules:
        n = text.count(old)
        if n == 0:
            print(f"  [{name}] WARNING not found: {old[:70]!r}")
        text = text.replace(old, new)
    return text

DATE_RULES = [
    ("CLASS 1 / THURSDAY, OCTOBER 8, 2026", "CLASS 1 / {{C1_UPPER}}"),
    ("CLASS 2 / THURSDAY, OCTOBER 15, 2026", "CLASS 2 / {{C2_UPPER}}"),
    ("CLASS 3 / THURSDAY, OCTOBER 22, 2026", "CLASS 3 / {{C3_UPPER}}"),
    ("CLASS 4 / THURSDAY, OCTOBER 29, 2026", "CLASS 4 / {{C4_UPPER}}"),
    ("CLASS 5 / THURSDAY, NOVEMBER 5, 2026", "CLASS 5 / {{C5_UPPER}}"),
    ("October 8 – November 5, 2026", "{{DATE_RANGE}}"),
    ("October 8 - November 5, 2026", "{{DATE_RANGE}}"),
    ("October 8, 15, 22, 29 &amp; November 5, 2026", "{{DATE_LIST}}"),
    ("October 15, 22, 29 and November 5", "{{REST_DATES}}"),
    ("Thursday, October 8, 2026", "{{C1_LONG}}"),
    ("Thursday, October 8", "{{C1_WD_MD}}"),
    ("Thursday, November 5", "{{C5_WD_MD}}"),
    ("Thu Oct 8", "{{C1_SHORT}}"), ("Thu Oct 15", "{{C2_SHORT}}"), ("Thu Oct 22", "{{C3_SHORT}}"),
    ("Thu Oct 29", "{{C4_SHORT}}"), ("Thu Nov 5", "{{C5_SHORT}}"),
    ("October 8", "{{C1_MD}}"), ("October 15", "{{C2_MD}}"), ("October 22", "{{C3_MD}}"),
    ("October 29", "{{C4_MD}}"), ("November 5", "{{C5_MD}}"), ("November 4", "{{DRAFT_MD}}"),
    ("Oct 8", "{{C1_S}}"), ("Oct 15", "{{C2_S}}"), ("Oct 22", "{{C3_S}}"), ("Oct 29", "{{C4_S}}"),
    ("Nov 5", "{{C5_S}}"), ("Nov 4", "{{DRAFT_S}}"),
    ("1:00–2:30 p.m. Eastern", "{{TIME_LONG}}"), ("1:00-2:30 p.m. Eastern", "{{TIME_LONG}}"),
    ("1:00&ndash;2:30pm ET", "{{TIME_ET}}"), ("1:00&ndash;2:30pm Eastern", "{{TIME_PM}}"), ("1:00–2:30pm ET", "{{TIME_ET}}"),
    ("2026", "{{YEAR}}"),
]
SEASON_RULES = [
    ("Holiday Novella Write-Along", "{{COURSE_NAME}}"),
    ("Holiday Novella Student Workbook", "{{COURSE_SHORT}} Student Workbook"),
    ("Holiday Novella student workbook", "{{COURSE_SHORT}} student workbook"),
    ("Holiday Novella<br>Student Workbook", "{{COURSE_SHORT}}<br>Student Workbook"),
    ("Holiday Novella<br>Prompt Pack", "{{COURSE_SHORT}}<br>Prompt Pack"),
    ("Holiday Novella Prompt Pack", "{{COURSE_SHORT}} Prompt Pack"),
    ("Q4 Holiday Release Workshop", "{{WORKSHOP_NAME}}"),
    ("Q4 Holiday Workshop", "{{WORKSHOP_NAME}}"),
    ("Holiday Trope Workbook", "{{TROPE_WORKBOOK_NAME}}"),
    ("Q4 Marketing Planner", "{{PLANNER_NAME}}"),
    ("holiday-trope-workbook.html", "{{TROPE_WORKBOOK_HREF}}"),
    ("q4-marketing-planner.html", "{{PLANNER_HREF}}"),
    ("holiday-novella-prompts.html", "prompts.html"),
    ("Christmas Novella", "{{BOOK_TITLE_CASE}}"),
    ("Christmas novella", "{{BOOK}}"),
    ("Christmas & Holiday", "{{WAVE_LABEL}}"),
    ("Christmas &amp; Holiday", "{{WAVE_LABEL}}"),
    ("Christmas gift drive", "{{EXAMPLE_PRESSURE}}"),
    ("Remove Christmas", "Remove {{SEASON_NOUN}}"),
    ("Christmas story", "{{SEASON_NOUN}} story"),
    ("Christmas hook", "{{SEASON_NOUN}} hook"),
    ("Christmas deadline", "{{SEASON_NOUN}} deadline"),
    ("Christmas makes someone", "{{SEASON_NOUN}} makes someone"),
    ("Christmas make your character", "{{SEASON_NOUN}} make your character"),
    ("Christmas change the pressure", "{{SEASON_NOUN}} change the pressure"),
    ("Christmas setting should", "{{SEASON_NOUN}} setting should"),
    ("Christmas disappears", "{{SEASON_NOUN}} disappears"),
    ("Christmas Is Our Focus", "{{SEASON_NOUN_CAP}} Is Our Focus"),
    ("focus is Christmas", "focus is {{SEASON_NOUN}}"),
    ("Make the holiday matter", "Make the {{HOL}} matter"),
    ("Make the holiday shape a choice", "Make the {{HOL}} shape a choice"),
    ("Make the holiday affect", "Make the {{HOL}} affect"),
    ("the holiday make your character", "the {{HOL}} make your character"),
    ("holiday pressure", "{{HOL_ADJ}} pressure"),
    ("holiday-pressure", "{{HOL_ADJ}}-pressure"),
    ("holiday trope stack", "{{HOL_ADJ}} trope stack"),
    ("holiday countdown", "{{HOL}} countdown"),
    ("holiday logistics", "{{HOL_ADJ}} logistics"),
    ("holiday texture", "{{HOL_ADJ}} texture"),
    ("holiday readers", "{{HOL_ADJ}} readers"),
    ("holiday book", "{{HOL_ADJ}} book"),
    ("holiday hook", "{{HOL_ADJ}} hook"),
    ("Holiday Rules", "{{HOL_CAP}} Rules"),
    ("the holiday itself", "the {{HOL}} itself"),
    ("the holiday earns", "the {{HOL}} earns"),
    ("the holiday and the plot", "the {{HOL}} and the plot"),
    ("Delete the holiday", "Delete the {{HOL}}"),
    ("the holiday could force", "the {{HOL}} could force"),
    ("the holiday can force", "the {{HOL}} can force"),
    ("the holiday forces", "the {{HOL}} forces"),
    ("the holiday is decoration", "the {{HOL}} is decoration"),
    ("the holiday off this book", "the {{HOL}} off this book"),
    ("the holiday does", "the {{HOL}} does"),
    ("$47", "{{PRICE}}"),
]

def report(text, name):
    left = re.findall(r"Christmas|October|November|\bOct\b|\bNov\b|Q4|\$47|payhip|2026|Holiday Novella", text)
    from collections import Counter
    c = Counter(left)
    print(f"  [{name}] leftovers: {dict(c) if c else 'none'}")

# ---------- prompt pack Markdown ----------
md = (Q4 / "holiday-novella-prompts.md").read_text(encoding="utf-8")
md = apply(md, DATE_RULES, "md")
# wrapper table rows -> generated by the builder
start = md.index("| Wrapper | Search phrase |")
end = md.index("\n\n", start)
md = md[:start] + "| Wrapper | Search phrase |\n| --- | --- |\n{{WRAPPER_TABLE_ROWS}}" + md[end:]
MD_SPECIFIC = [
    ("steamy small-town Christmas second-chance romance", "steamy small-town {{SEASON_NOUN}} second-chance romance"),
    ("the sensory signature of this place at Christmas", "the sensory signature of this place at {{SEASON_TIME}}"),
    ("how this town or family does Christmas", "how this town or family does {{SEASON_NOUN}}"),
    ("\"three days before Christmas,\"", "\"three days before {{SEASON_EVENT}},\""),
    ("the Advent calendar on the fridge, the tree still in its netting, the last ferry before the storm, church bells, wrapping paper on the floor", "{{TIME_MARKERS}}"),
    ("next year's Christmas book", "next year's {{SEASON_NOUN}} book"),
    ("The lists below are the Christmas wave of the", "The lists below are the {{WAVE_LABEL}} wave of the"),
    ("Christmas readers shop from early October to about December 20, with the launch sweet spot in the first ten days of November.", "{{SEASON_NOUN_CAP}} readers shop {{BUY_WINDOW_TEXT}}, with the launch sweet spot {{SWEET_SPOT_TEXT}}."),
    ("the Christmas buy window (early October to about December 20, sweet spot the first ten days of November)", "the {{WAVE_LABEL}} buy window ({{BUY_WINDOW_TEXT}}, sweet spot {{SWEET_SPOT_TEXT}})"),
    ("**Christmas buy window, for context.** Readers shop this wave from early October to about December 20, with the launch sweet spot in the first ten days of November. Your release date is still your choice. A draft finished on {{DRAFT_MD}} points to a late-window release or a deliberate decision that this is next year's {{SEASON_NOUN}} book. Both are fine. Decide it on purpose.",
     "**{{WAVE_LABEL}} buy window, for context.** Readers shop this wave {{BUY_WINDOW_TEXT}}, with the launch sweet spot {{SWEET_SPOT_TEXT}}. Your release date is still your choice. {{RUNWAY_NOTE}}"),
    ("A draft finished on {{DRAFT_MD}} points to a late-window release or a deliberate decision that this is next year's {{SEASON_NOUN}} book. Either is fine, decided on purpose.", "{{RUNWAY_NOTE}}"),
    ("Wave: Christmas & Holiday.", "Wave: {{WAVE_LABEL}}."),
    ("wrapper + christmas + shelf; first trope + christmas + shelf; second trope + wrapper + shelf; first and second trope + holiday book; third trope + christmas story; (clean) christmas + shelf + first trope; holiday + shelf + standalone or series",
     "wrapper + {{KW}} + shelf; first trope + {{KW}} + shelf; second trope + wrapper + shelf; first and second trope + {{ADJ}} book; third trope + {{KW}} story; (clean) {{KW}} + shelf + first trope; {{ADJ}} + shelf + standalone or series"),
    ("the word christmas, and my shelf word (for example \"snowed in small town romance,\" \"grumpy sunshine christmas romance\")", "the word {{KW}}, and my shelf word (for example {{SEARCH_EXAMPLES}})"),
    ("\"A [Wrapper] Christmas [Shelf],\" without saying Christmas twice", "\"A [Wrapper] {{KW_TITLE}} [Shelf],\" without saying {{KW_TITLE}} twice"),
    ("#ChristmasRomance #HolidayRomance #SnowedIn #ChristmasBooks", "{{TAGS_ROM}}"),
    ("#ChristmasBooks #HolidayReads #CozyChristmas #WinterReads #BookishCommunity", "{{TAGS_NOROM}} #BookishCommunity"),
    ("twinkle-light magic", "{{PROMISE}}"),
    ("until [the Christmas deadline]", "until [the {{SEASON_NOUN}} deadline]"),
    ("could not happen in June", "could not happen in {{OFF_MONTH}}"),
    ("could not stage in June", "could not stage in {{OFF_MONTH}}"),
    ("A holiday book is a normal trope stack", "A {{HOL_ADJ}} book is a normal trope stack"),
    ("Holiday readers search in season-speak", "{{HOL_CAP_ADJ}} readers search in season-speak"),
    ("The single biggest reason holiday books flop", "The single biggest reason {{HOL_ADJ}} books flop"),
    ("snowed in grumpy sunshine Christmas romance", "{{SEARCH_EXAMPLE_PLAIN}}"),
    ("a Q4 bestseller pattern", "a seasonal bestseller pattern"),
    ("HOLIDAY NOVELLA HOUSE RULES", "{{COURSE_SHORT_UPPER}} HOUSE RULES"),
    ("The holiday earns the emotional payoff", "The {{HOL}} earns the emotional payoff"),
    ("Holiday trope stack — [WORKING TITLE]", "{{HOL_CAP_ADJ}} trope stack — [WORKING TITLE]"),
    ("on or around the holiday", "on or around {{SEASON_MOMENT}}"),
    ("lands on the holiday", "lands on {{SEASON_MOMENT}}"),
    ("the Holiday Novella write-along", "the {{COURSE_NAME}}"),
    ("Holiday pressure (how the season presses", "{{HOL_CAP_ADJ}} pressure (how the season presses"),
    ("the plot breaks without the holiday", "the plot breaks without the {{HOL}}"),
    ("how far the holiday has advanced", "how far the {{HOL}} has advanced"),
    ("who could be where at Christmas", "who could be where at {{SEASON_TIME}}"),
    ("a holiday novella covers", "a {{HOL_ADJ}} novella covers"),
]
md = apply(md, MD_SPECIFIC + SEASON_RULES, "md")
(OUT / "prompt-pack.md").write_text(md, encoding="utf-8"); report(md, "prompt-pack.md")

# ---------- student workbook ----------
st = (Q4 / "student-workbook.html").read_text(encoding="utf-8")
st = apply(st, DATE_RULES, "student")
st = apply(st, SEASON_RULES + [
    ("Check your local calendar time, especially for {{C5_MD}} after the Eastern clock change.", "{{CLOCK_NOTE}}"),
    ("tip-holiday-novella-student-{{YEAR}}", "tip-{{SLUG}}-student-{{YEAR}}"),
    ("THURSDAY, OCTOBER 8, {{YEAR}}", "{{C1_UPPER}}"), ("THURSDAY, OCTOBER 15, {{YEAR}}", "{{C2_UPPER}}"), ("THURSDAY, OCTOBER 22, {{YEAR}}", "{{C3_UPPER}}"),
    ("THURSDAY, OCTOBER 29, {{YEAR}}", "{{C4_UPPER}}"), ("THURSDAY, NOVEMBER 5, {{YEAR}}", "{{C5_UPPER}}"), ("1:00-2:30 P.M. EASTERN", "{{TIME_UPPER}}"),
    ("'holiday-novella-workbook-'", "'{{SLUG}}-workbook-'"),
    ("'holiday-novella-stored-data-'", "'{{SLUG}}-stored-data-'"),
], "student")
(OUT / "student-workbook.html").write_text(st, encoding="utf-8"); report(st, "student-workbook.html")

# ---------- instructor workbook ----------
ins = (Q4 / "instructor-workbook.html").read_text(encoding="utf-8")
ins = apply(ins, DATE_RULES, "instructor")
ins = apply(ins, SEASON_RULES + [
    ("including after the November clock change", "including after the {{CLOCK_CHANGE_MONTH}} clock change"),
    ("https://payhip.com/buy?s=1&amp;cart_links%5B%5D=dgLbp&amp;qty%5BdgLbp%5D=1", "{{CHECKOUT_URL}}"),
    ("Is October too late to start?", "Is {{C1_MONTH}} too late to start?"),
    ("a holiday deadline, tradition, obligation, or weather event", "a {{HOL_ADJ}} deadline, tradition, obligation, or weather event"),
    ("subject%3A%22%5BQ4%20WORKSHOP%5D%22", "subject%3A%22%5B{{INQUIRY_TAG_URL}}%5D%22"),
    ("If the holiday disappeared", "If the {{HOL}} disappeared"),
    ('var KEY = "tip-q4-instructor";', 'var KEY = "tip-{{SLUG}}-instructor";'),
], "instructor")
(OUT / "instructor-workbook.html").write_text(ins, encoding="utf-8"); report(ins, "instructor-workbook.html")

# ---------- signup ----------
su = (Q4 / "signup.html").read_text(encoding="utf-8")
su = apply(su, DATE_RULES, "signup")
wave_block_start = su.index('    <div class="waves">')
wave_block_end = su.index("    </div>\n  </div>", wave_block_start)
su = su[:wave_block_start] + "{{WAVE_CARDS}}\n" + su[wave_block_end:]
su = apply(su, SEASON_RULES + [
    ("The Q4 Context &mdash; {{SEASON_NOUN_CAP}} Is Our Focus", "{{CONTEXT_HEADING}}"),
    ("https://payhip.com/buy?s=1&amp;cart_links%5B%5D=dgLbp&amp;qty%5BdgLbp%5D=1", "{{CHECKOUT_URL}}"),
    ("including after the November clock change", "including after the {{CLOCK_CHANGE_MONTH}} clock change"),
    ("'[Q4 WORKSHOP] Enrollment inquiry - '", "'[{{INQUIRY_TAG}}] Enrollment inquiry - '"),
    ("  .wave.christmas {", "  .wave.valentines { background: linear-gradient(160deg, #5a1f33, #b03a5b); }\n  .wave.spring { background: linear-gradient(160deg, #2f5a3a, #6aa84f); }\n  .wave.summer { background: linear-gradient(160deg, #1f4e5f, #2a9d8f); }\n  .wave.spooky { background: linear-gradient(160deg, #3d2a4a, #6b3fa0); }\n  .wave.christmas {"),
], "signup")
(OUT / "signup.html").write_text(su, encoding="utf-8"); report(su, "signup.html")

# ---------- trope workbook ----------
tw = (Q4 / "holiday-trope-workbook.html").read_text(encoding="utf-8")
a = tw.index("var THEMES = {"); b = tw.index("};", a) + 2
tw = tw[:a] + "var THEMES = /*__THEMES__*/{};" + tw[b:]
a = tw.index("  waves: {\n    spooky:"); b = tw.index("  }\n};", a) + len("  }\n")
tw = tw[:a] + "  waves: /*__DEFAULT_WAVES__*/{}\n" + tw[b:]
tw = apply(tw, [
    ('current: "spooky",', 'current: /*__FIRST_WAVE__*/"",'),
    ('state.current = (s.current && THEMES[s.current]) ? s.current : "spooky";', 'state.current = (s.current && THEMES[s.current]) ? s.current : Object.keys(THEMES)[0];'),
    ('var KEY = "tip-q4-trope-workbook";', 'var KEY = "tip-seasonal-trope-workbook";'),
    ("Holiday Trope Workbook", "Seasonal Trope Workbook"),
    ("Build a seasonal trope stack for each of your Q4 releases", "Build a seasonal trope stack for every season you publish into"),
    ("Q4 Holiday Release Workshop", "Seasonal Novella Write-Along"),
    ("Your Q4 Lineup", "Your Seasonal Lineup"),
    ("Q4 release lineup", "Seasonal release lineup"),
    ("Q4 RELEASE LINEUP", "SEASONAL RELEASE LINEUP"),
    ("Q4 Marketing Planner", "Seasonal Marketing Planner"),
    ("q4-marketing-planner.html", "seasonal-marketing-planner.html"),
    ("page one of your marketing plan", "page one of your marketing plan for the year"),
    ("Seasonal Trope Workbook — Q4 Release Workshop", "Seasonal Trope Workbook — Seasonal Novella Write-Along"),
    ('<strong>Holiday readers search in season-speak.</strong>', '<strong>Seasonal readers search in season-speak.</strong>'),
    ('They don\'t look for "a romance in October" &mdash; they type <em>snowed in grumpy sunshine Christmas romance</em>.', 'They don\'t look for "a romance in October" or "a romance in June" &mdash; they type <em>snowed in grumpy sunshine Christmas romance</em> or <em>beach house grumpy sunshine summer romance</em>.'),
    ("A holiday book is a normal trope stack", "A seasonal book is a normal trope stack"),
    ("(the holiday hook)", "(the season's hook)"),
    ("The wrapper is the holiday hook", "The wrapper is the season's hook"),
    ("a Q4 bestseller pattern", "a seasonal bestseller pattern"),
    ("The single biggest reason holiday books flop", "The single biggest reason seasonal books flop"),
    ('"Delete the holiday and the plot breaks."', '"Delete the season and the plot breaks."'),
    ("The holiday earns the emotional payoff", "The season earns the emotional payoff"),
    ("a real holiday book, not a wreath on a cover", "a real seasonal book, not a costume on a cover"),
    ('var season = (t.kw === "fall") ? "Autumn" : titleCase(t.kw);', 'var season = t.kwTitle || titleCase(t.kw);'),
    ("  .theme-tab.christmas {", "  .theme-tab.valentines { background: linear-gradient(160deg, #5a1f33, #b03a5b); }\n  .theme-tab.spring { background: linear-gradient(160deg, #2f5a3a, #6aa84f); }\n  .theme-tab.summer { background: linear-gradient(160deg, #1f4e5f, #2a9d8f); }\n  .theme-tab.christmas {"),
    ("  .dossier.christmas .dhead {", "  .dossier.valentines .dhead { background: linear-gradient(160deg, #5a1f33, #b03a5b); }\n  .dossier.spring .dhead { background: linear-gradient(160deg, #2f5a3a, #6aa84f); }\n  .dossier.summer .dhead { background: linear-gradient(160deg, #1f4e5f, #2a9d8f); }\n  .dossier.christmas .dhead {"),
], "trope")
(OUT / "seasonal-trope-workbook.html").write_text(tw, encoding="utf-8"); report(tw, "seasonal-trope-workbook.html")

# ---------- marketing planner ----------
pl = (Q4 / "q4-marketing-planner.html").read_text(encoding="utf-8")
a = pl.index("var WAVES = {"); b = pl.index("};", a) + 2
pl = pl[:a] + "var WAVES = /*__WAVES__*/{};" + pl[b:]
pl = apply(pl, [
    ('var WORKBOOK_KEY = "tip-q4-trope-workbook";', 'var WORKBOOK_KEY = "tip-seasonal-trope-workbook";'),
    ('["spooky","autumn","christmas"].forEach(function(k){', 'Object.keys(WAVES).filter(function(k){ return k !== "none"; }).forEach(function(k){'),
    ("Q4 Marketing Planner", "Seasonal Marketing Planner"),
    ("Q4 Holiday Release Workshop", "Seasonal Novella Write-Along"),
    ("How Many Q4 Releases?", "How Many Seasonal Releases?"),
    ("Master Q4 Calendar", "Master Seasonal Calendar"),
    ("Holiday wave", "Seasonal wave"),
    ("Holiday Trope Workbook", "Seasonal Trope Workbook"),
    ("Seasonal Marketing Planner — Q4 Release Workshop", "Seasonal Marketing Planner — Seasonal Novella Write-Along"),
    ("so you can see in July whether your Q4 actually fits", "so you can see months ahead whether your season actually fits"),
    ('href="holiday-trope-workbook.html"', 'href="seasonal-trope-workbook.html"'),
    ("One well-marketed holiday book beats three rushed ones", "One well-marketed seasonal book beats three rushed ones"),
    ("One flagship holiday release", "One flagship seasonal release"),
    ("Two waves, e.g. Autumn + Christmas", "Two waves, e.g. Summer + Christmas"),
    ("The full Q4 run &mdash; all three waves", "Three waves across the year"),
    ("The whole point of planning in October", "The whole point of planning early"),
    ("Seasonal aesthetic is free attention in Q4.", "Seasonal aesthetic is free attention in season."),
    ("seasonal keywords get pricey in Nov.", "seasonal keywords get pricey as the season peaks."),
    ("discovering it in October is not", "discovering it the week before is not"),
    ("Q4 LAUNCH CHECKLIST", "SEASONAL LAUNCH CHECKLIST"),
    ('var KEY = "tip-q4-marketing-planner";', 'var KEY = "tip-seasonal-marketing-planner";'),
    ('"UID:tip-q4-"', '"UID:tip-seasonal-"'),
    ('"q4-launch-plan.ics"', '"seasonal-launch-plan.ics"'),
    ("  .book-card.christmas .bc-head {", "  .book-card.valentines .bc-head { background: linear-gradient(160deg, #5a1f33, #b03a5b); }\n  .book-card.spring .bc-head { background: linear-gradient(160deg, #2f5a3a, #6aa84f); }\n  .book-card.summer .bc-head { background: linear-gradient(160deg, #1f4e5f, #2a9d8f); }\n  .book-card.christmas .bc-head {"),
    ("  .pill.christmas {", "  .pill.valentines { background:#b03a5b; }\n  .pill.spring { background:#4f8a3f; }\n  .pill.summer { background:#2a9d8f; }\n  .pill.christmas {"),
], "planner")
(OUT / "seasonal-marketing-planner.html").write_text(pl, encoding="utf-8"); report(pl, "seasonal-marketing-planner.html")
print("templates written to", OUT)
