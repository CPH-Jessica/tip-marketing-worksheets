# Beach Read Prompt Pack

*Claude prompts that pair with the 18 worksheets in the Beach Read Student Workbook. One prompt per worksheet. Built on the Clark Publishing House pipeline, planner to ghostwriter to editing passes, scaled to one summer novella and five classes.*

*Five classes with Jessica · March 11 – April 8, 2027 · Draft target April 7 · Your release date is your choice.*

## How to use this pack

- The web version is split into pages: Start here, one page per class (Class 1 to Class 5), and an Any time toolkit. Use the tabs at the top to move between days; your details and trope stack carry across all of them. This Markdown copy is the same material in one document, in prompt-number order.
- Each prompt carries the same number as its worksheet. Fill the worksheet first, even roughly, then paste your answers where the prompt asks for them. The worksheet is where you decide. The prompt is where Claude builds.
- Claude is the writer. You are the editor. Every prompt keeps the decisions with you: Claude confirms before it writes, stops where you told it to stop, and asks instead of inventing.
- Work inside one Claude Project per book if your plan has Projects (Prompt 01). The planning prompts create the files that the drafting and editing prompts read, so the later prompts expect the earlier files to exist.
- No Project? Keep the Brief, Codex, and Outline (or your beat sheet) in one document and paste the relevant one at the top of each chat, with the house rules above it. Wherever a prompt says "the Project files," that document is what it means.
- The prompts are written for Claude and work in ChatGPT, Gemini, or Grok too. Swap the word Claude for your tool and keep everything else.
- No AI account is required for the course. Use these only if you want to. Paste only material you are comfortable sharing with the tool, check everything it gives you against your own story, and keep only what sounds like you.
- Fill in "Your details" once. The bracketed [PEN NAME], [WORKING TITLE], [HEAT], [POV], [TARGET LENGTH], and [STOP WORD] placeholders fill themselves in every prompt. Any other bracket, you fill in as you go.
- These prompts work in a plain chat with no skills installed. If you have a planner, ghostwriter, or editing skill (one you built in Foundations, or one from the Workshop Library if you have access to it), say so in your first message of each chat and Claude will use it alongside the prompt.
- The order never changes: plan, then draft, then connect and check, then edit. Compress the phases to fit a novella and five weeks rather than skipping them.
- The Seasonal Trope Workbook's wrapper list, core trope list, and five-point Costume Test are reproduced in the trope stack section below the house rules, so the whole class shares the same season-speak whether or not they use the interactive tool.
- In the web version, the trope stack section is clickable: choose your genre shelf and heat band, click one wrapper and up to three core tropes, write the season-does line, and tick the Costume Test points. Those choices fill [GENRE SHELF], [HEAT BAND], [WRAPPER], [WRAPPER SEARCH], [CORE TROPES], [SEASON DOES], and [COSTUME SCORE] into every prompt that uses them. On paper or in the Markdown copy, write them in.
- Short on time, or new to working with Claude? Start with the fast lane below the trope stack: three prompts that get you from idea to opening scene in one class. Use only the prompts that help. A prompt you never run, like a blank worksheet field, is fine.

## The five-class path and the prompts

| Class | Date | Worksheets | Prompts | Pipeline stage | Leave with |
| --- | --- | --- | --- | --- | --- |
| 1 | Thu Mar 11 | 3–7 | Trope stack · 03 Scope · 04 Brief · 05 Codex · 06 Outline, plot-hole check, chapter prompts · 07 First draft | Plan, then first words | A novella brief, a writing plan, a scene segment |
| 2 | Thu Mar 18 | 8 | 08 Scene turn (with 07B co-write and 07C quality check) | Draft | A scene with a want, an obstacle, and a turn |
| 3 | Thu Mar 25 | 9 | 09 Connect the middle (Ledger, Does-It-Fit, plot holes) | Connect and check | A repaired story link and a remaining-work list |
| 4 | Thu Apr 1 | 10 | 10 Ending chapters and the short quality check | Finish | An ending or priority scene moved forward |
| 5 | Thu Apr 8 | 11, 15 | 11 Editing passes · 15 Next commitment | Edit, then plan | A stronger passage and a next-stage plan |
| Any time | | 2, 12–14, 16–18 | 02 Check-in · 12 Feedback · 13 Stuck · 14 Log · 16 Runway · 17 Marketing · 18 Workbench | Support | |

Class 1 is full. If you arrive with Worksheets 3 to 6 roughed in, the fast lane (three prompts, below the house rules) gets you from idea to an opening scene inside the class. The full Prompts 03 to 06 are for the work blocks between classes, when you have time to build the Codex, run the plot-hole check, and cut the chapter prompts. If you are continuing or revising an existing draft, Prompts 04 and 05 still run; they capture the book you already have so the later prompts stop guessing.

## The house rules

Paste this block into the Project instructions of your book Project (Prompt 01 tells you where). Every prompt in the pack says "house rules apply," which means Claude reads these before anything else. They are the rules that run through Jessica's planner, ghostwriter, and editing passes, written once so you never have to repeat them.

**House rules — paste into Project instructions**

```text
BEACH READ HOUSE RULES — [PEN NAME] · [WORKING TITLE]

Claude is the writer. I am the editor. You draft, plan, and check; I decide.

1. Ask first, write second. Before any plan, outline, or prose, confirm: my voice source, POV ([POV]), heat level ([HEAT]/5), what already exists, and the scope I asked for. Never plan or draft blind.
2. Never invent facts about my existing draft, my characters, or my book. If you need a fact that is not in the Project files, stop and ask, or leave a [PLACEHOLDER] in brackets. Inventing new story inside the scene I assigned is your job. Inventing facts about what I already wrote is not.
3. Stay in scope. Do only the step, scene, or chapter I asked for. Do not run ahead, do not write toward the ending, do not resolve anything the outline has not reached.
4. One POV per chapter. Only what that character can see, hear, think, and feel.
5. No narrated time stamps. Never write clock times, calendar dates, "three days before the Fourth," "two weeks later," or counted durations in narration, even in a season countdown. Ground time in the scene: sunscreen on the counter, the ferry schedule taped to the fridge, fireworks stands going up, the last cold drink in the cooler, sand in the sheets. Characters may say a date or time in dialogue the way people actually talk.
6. Open every chapter inside a moment: action underway, dialogue mid-air, a problem landing. Never on waking up, weather, snow-globe scene-setting, backstory, or the narrator explaining who she is. Chapter 1 must survive a hostile critic who is looking for a reason to quit after two paragraphs.
7. End every chapter on an open loop: unfinished business, forward motion, a want unmet. Never a cliffhanger button, an ominous one-liner, a stated moral, or a tidy wrap-up. No "little did she know," no "everything was about to change."
8. Show, then stop. If a gesture lands the emotion, delete the sentence that explains it. Name the body, not the feeling. Concrete over elevated: one real sensory fact beats a prestige abstraction.
9. The banned list applies to every word you write: my banned-words block if I added one, and the names and tells below. Hard zero on AI tells such as "couldn't help but," "let out a breath," "the air between them," "something shifted," "swallowed hard," "a beat of silence," smirked, growled, whispered, eyes rolling, arms crossing. No counting tic ("her second cup," "for the third time"): delete the number unless the line loses meaning without it.
   Banned names for NEW characters: Lucian, Marcus, Emma, Lila, Sarah, Cordelia, Nikolia, Mateo, Dante, Ethan, Sebastian, Nathaniel, Gabriel, Grayson, Asher, Olivia, Sophia, Isabella, Aurora, Violet; Chen, Henderson, Patterson, Volkov, Blackwood, Thornwood, Sterling, Hawthorne, Ashworth, and any surname ending in -ington or -worth. Characters who already exist in a draft I am continuing keep their names; never suggest renaming them. My additions: [YOUR BANNED NAMES].
10. Tropes: five at most. One seasonal wrapper from the Seasonal Trope Workbook list plus two or three core tropes, with an optional personality dynamic. The season must pass the five-point Costume Test: delete the season and the plot breaks; the season creates the pressure, deadline, or trap; at least one scene could only happen in this season; the ending lands because of the season; and I can say in one line what the season makes happen that could not happen in January. If I try to stack more tropes, push back.
11. Heat stays at [HEAT]/5 or below in every scene. A clean or low-heat book builds tension through longing and restraint, never through borrowed explicit calibration. My content boundaries: [YOUR LIMITS].
12. Keep the story politically neutral. No real political figures, no partisan references.
13. If I say [STOP WORD], something is broken: prose, voice, logic, or continuity. Stop, find it, fix it, and log what went wrong in the Story State Ledger so it cannot recur.
14. Report honestly. Say what you checked, what you could not check, and what you are unsure about. Never claim a draft is cleaner than it is.
```

## The seasonal trope stack

*From the Seasonal Trope Workbook · Use before Prompt 04 or Fast lane A, and again at Prompt 17 · Builds: one seasonal wrapper, up to three core tropes, a season-does line, and a Costume Test score*

Seasonal readers search in season-speak. They do not look for "a romance in October"; they type beach house grumpy sunshine summer romance. A seasonal book is a normal trope stack wearing a seasonal costume: one seasonal wrapper (the seasonal hook) plus two or three core tropes (the relationship engine). The lists below are the Summer & Beach Read wave of the Seasonal Trope Workbook, reproduced here so every student works from the same words whether or not they use the interactive tool. If you are new to this, one proven pairing beats three clever ones: grumpy/sunshine plus forced proximity under almost any wrapper is a seasonal bestseller pattern for a reason.

**Step 1 — Home base.** Your genre shelf and your heat band set the words the stack is translated into later.

| Genre | Shelf words readers type |
| --- | --- |
| Contemporary Romance | contemporary romance · romance |
| Small Town Romance | small town romance · romance |
| Romantic Comedy | romantic comedy · romcom |
| Clean & Wholesome Romance | clean romance |
| Paranormal Romance | paranormal romance |
| Romantasy / Fantasy Romance | romantasy |
| Romantic Suspense | romantic suspense |
| Historical / Regency Romance | regency romance |
| Cozy Mystery | cozy mystery (no romance thread needed) |
| Women's Fiction | women's fiction (no romance thread needed) |

Heat bands: clean or closed door (1–2) · warm, on the page but soft (3) · spicy, open door (4–5) · no romance thread.

**Step 2 — Pick exactly one seasonal wrapper.** The wrapper is the seasonal hook that puts the book on the seasonal shelf. Each wrapper carries the search phrase that goes into your keywords, shown beside it.

| Wrapper | Search phrase |
| --- | --- |
| Summer resort romance | resort romance |
| Summer share house | beach house |
| Fourth of July hometown reunion | fourth of july |
| Beach town bookshop | beach town |
| Lifeguard or surf instructor | lifeguard romance |
| Lake house summer | lake house |
| Summer camp counselors | summer camp |
| Destination wedding | destination wedding |
| Boardwalk ice cream stand | boardwalk |
| Sailing charter | sailing romance |
| Road trip | road trip |
| Summer festival or county fair | summer festival |

**Step 3 — Stack up to three core tropes.** The engine underneath the costume. These carry the emotional promise; the wrapper sets the stage. Click up to three in the web version, or circle them on paper.

- Grumpy / Sunshine
- Enemies to Lovers
- Second Chance
- Fake Dating
- Forced Proximity
- Small Town
- Single Dad / Mom
- Friends to Lovers
- Fated Mates
- Brother's Best Friend
- Marriage of Convenience
- Opposites Attract
- Secret Identity
- Age Gap
- Bodyguard / Protector
- Boss & Employee
- Childhood Sweethearts
- Return to Hometown
- Amateur Sleuth
- Found Family

Forced Proximity, Small Town, Single Dad / Mom, Secret Identity, Return to Hometown, Amateur Sleuth, and Found Family also work when there is no romance thread. With the wrapper, that is four at most, which leaves room under the planner's five-trope ceiling for one personality dynamic.

**Step 4 — The Costume Test, five points.** The single biggest reason seasonal books flop: the season is decoration, not plot. Readers can smell a wreath glued onto a regular book. Score one point for each:

1. Delete the season and the plot breaks. Not "feels different"; actually breaks. The season causes something.
2. The season creates the pressure, the deadline, or the trap. The blizzard strands them. The festival has a date.
3. At least one scene could only happen in this season. A scene you physically could not stage in January.
4. The ending lands because of the season, not just during it. The season earns the emotional payoff.
5. You can say in one line what the season makes happen that could not happen in January.

A score of 0 or 1 means this is a costume right now: change one structural thing so the season causes something, usually a one-sentence fix, not a rewrite. A score of 2 or 3 is halfway: push on the weakest unchecked point, most often by giving the season a deadline. A score of 4 or 5 is a real seasonal book, not a wreath on a cover.

**Step 5 — Translate the stack.** Wrapper, core tropes, shelf word, and heat band become the exact phrases for your subtitle, KDP keyword slots, hashtags, positioning line, and hook. Prompt 17 does that translation once the book exists. The prompt below does the picking and the test.

**Summer & Beach Read buy window, for context.** Readers shop this wave from mid May to mid August, with the launch sweet spot from mid May to the first days of June. Your release date is still your choice. A draft finished on April 7 leaves about six weeks for editing and production before the late-May sweet spot. If that does not fit, aim for a July release inside the window, or decide on purpose that this is next year's summer book. Both are fine.

**Trope stack — pick, test, record (before Prompt 04)**

```text
Build my seasonal trope stack from the Seasonal Trope Workbook lists. House rules apply. Do not write a premise or prose.

Home base: pen name [PEN NAME]; genre shelf [GENRE SHELF]; heat band [HEAT BAND]; working title [WORKING TITLE]. Wave: Summer & Beach Read.
What I am leaning toward: wrapper [WRAPPER]; core tropes [CORE TROPES]; what the season makes happen that could not happen in January: [SEASON DOES]. My own Costume Test score so far: [COSTUME SCORE]. If I am torn between two wrappers, I will say so and you help me choose.

1. Lock the stack: exactly one seasonal wrapper and up to three core tropes, from the lists only. If I named more than three, tell me which to cut and why. If my wrapper and my genre pull in different directions (a paranormal wrapper on a contemporary shelf, for example), say so in one line and let me decide which shelf I want.
2. Run the five-point Costume Test on what I have told you. Give me the score out of 5, the verdict (costume / halfway / real seasonal book), and the weakest unchecked point. If the score is 3 or below, propose one structural change that makes the season cause something, usually a deadline.
3. Write my "season does" line in my words, sharpened to one sentence.
4. Give me the stack entry to paste into Worksheet 04 and into Prompt 04: Wrapper (with its search phrase) · Core tropes · Season does · Costume Test score. Then stop. The translation into keywords and copy happens in Prompt 17 once the book exists.
```

**Your stack entry (fills itself in the web version; paste into Worksheet 04)**

```text
Seasonal trope stack — [WORKING TITLE] by [PEN NAME]
Genre shelf: [GENRE SHELF] · Heat band: [HEAT BAND]
Wrapper: [WRAPPER] (search phrase: [WRAPPER SEARCH])
Core tropes: [CORE TROPES]
Season does: [SEASON DOES]
Costume Test self-score: [COSTUME SCORE]
```

## The fast lane

*Three prompts, one class · Use when you are short on time, new to working with Claude, or arriving at Class 1 with rough worksheets · Builds: a one-page Brief, a one-page beat sheet, and an opening scene*

The full Prompts 03 to 07 run the whole planning pipeline in gated steps. That is the right way to build a book, and it takes more than one 25-minute block. The fast lane covers the same ground in three short prompts so you leave Class 1 with real words on the page. Everything it builds carries forward: when you have a work block to spare, Prompt 05 turns the character cards into a Codex, Prompt 06 Steps 2 and 3 add the plot-hole check and the chapter prompts, and Prompt 07A drafts full chapters. Until then, wherever a later prompt asks for "the chapter prompt" or "the Outline," give it the matching beat sheet line.

**Bring from the worksheets:** whatever you have on Worksheets 03 to 07, even half-finished.

**Fast lane A — The Brief in one pass (Worksheets 03 and 04, about 10 minutes)**

```text
Fast lane. Build my novella Brief in one pass. House rules apply.

My Worksheet 03 and 04 answers, rough is fine: [paste what you have; blank lines are allowed].
My trope stack so far: wrapper [WRAPPER]; core tropes [CORE TROPES]; season does: [SEASON DOES].
About [TARGET LENGTH] words, heat [HEAT]/5, [POV], draft by April 7. Starting point: [new idea / partial draft / revising a complete draft].

If something essential is missing (my voice source, whether I am continuing an existing draft, or my heat level), ask for it in one short message first. Otherwise go.

Deliver, in this order and nothing else:
1. The 5 Core Elements in my words, sharpened: a specific subgenre; five tropes at most (one seasonal wrapper from the Seasonal Trope Workbook list, two or three core tropes); a one-sentence hook; stakes with a character to root for, a nameable failure, and urgency that comes from the season itself; the emotional core for the reader.
2. The Story Promise, one sentence: "This is a [trope stack] romance about [the two leads] who are forced to [central situation] while hiding [secret or complication], leading to [promised emotional payoff]."
3. The five-point Costume Test: score out of 5, verdict (costume / halfway / real seasonal book), the weakest unchecked point, and, if the score is 3 or below, one structural change that makes the season cause something, usually a deadline.
4. A premise of one or two paragraphs that would survive as back-cover copy. No dates, no banned words, no new character names from the banned list.
Mark anything you had to assume with [CHECK] so I can correct it. Keep the whole Brief under one page and save it as [WORKING TITLE]_Brief.md.
```

**Fast lane B — The one-page beat sheet (Worksheets 05 and 06, about 10 minutes)**

```text
Fast lane. Turn my Brief into a one-page beat sheet that stands in for the Codex, the Outline, and the chapter prompts until I have time for the full versions. House rules apply.

From Worksheet 05: Lead A wants / fears / needs: [paste]. Lead B wants / fears / needs: [paste]. What brings them together and what keeps them apart: [paste]. The summer deadline, tradition, or obligation: [paste]. The middle choice and its consequence: [paste]. The final choice and payoff: [paste].
From Worksheet 06: target [TARGET LENGTH] words; already written: [paste].

Deliver [WORKING TITLE]_BeatSheet.md with:
- Chapter count: my target divided by roughly 2,500 words, between 6 and 16, with the per-chapter word target.
- One line per chapter: POV ([POV], one per chapter) · goal · the turn · the seasonal pressure in this chapter · the open question the reader carries forward. Chapter 1 opens on a collision already in motion, not a calm morning or snow. The midpoint chapter is an irreversible shift. The dark moment is one chapter at most, from fear or a genuine obstacle, never cruelty. The last chapter lands the HEA or HFN on or around the heart of summer.
- Three lines of maps: romance (first kiss or near-kiss, midpoint, dark moment, declaration), heat at [HEAT]/5 (what is on the page and where, nothing above my ceiling), seasonal pressure (how it tightens, in scene markers, never dates).
- A five-line character card for each lead: wound, the lie they believe, fear, want, one telling detail.
- Quick check: name any chapter where cause and effect breaks, where a character acts on something they have not learned yet, or where the season does nothing. Fix those before you deliver and tell me what you changed.
Then stop.
```

**Fast lane C — Write the opening (Worksheet 07, the 25-minute block)**

```text
Fast lane, co-write mode. Chapter 1 of [WORKING TITLE]. House rules apply. The beat sheet line for Chapter 1: [paste].

Choose one:
- I start. Here is my opening: [paste]. Continue for up to one page in my voice, then stop and hand it back.
- You start. Draft the first 300 to 600 words only: open inside a moment, a problem already moving, my lead doing something under pressure, the season doing work in the room. Then stop so I can take over.

Single POV, heat at or below [HEAT]/5, no narrated dates or countdowns, banned list clean, no "[Name] + verb" runs. Before you hand it back, apply the hostile-critic test: would someone looking for a reason to quit read past paragraph two? If not, restart in the action. End your chunk on forward motion, never a cliffhanger button, and give me one line I can write next.
```

## Prompt 01 — Beach Read Write-Along

*Pairs with Worksheet 01 · Use once, before Class 1 or in your first work block · Builds: your book Project*

Worksheet 01 is where you write your name and your working title. Prompt 01 is where you give Claude a home for the book. One Claude Project per novella. Everything downstream reads from it, so Claude never has to be re-told who you are or where the story stands.

**Set up the Project before you paste the prompt:**

- Create a Claude Project named [WORKING TITLE]. If your plan has no Projects, create one document called [WORKING TITLE]_Project.md instead, put the house rules at the top, and paste it into each new chat; the rest of this page reads the same way.
- Paste the house rules block above into the Project instructions. Fill in your banned names, your limits, and your stop word.
- Add to the Project knowledge: your voice source (a pen-name voice skill file, your style sheet, or two to three pages of your own prose); a banned-words block if you have one (the AI Banned Words Tool makes one if you have access to it, and the house rules already carry the core list); and your seasonal trope stack (build it with the trope stack prompt in this pack, or in the interactive Seasonal Trope Workbook if you have the Premium toolkit; either gives the same wrapper, tropes, season-does line, and Costume Test score).
- The planning prompts will add the rest: Brief, Codex, Outline, one chapter prompt per chapter, a progress tracker, and a Story State Ledger.

**Prompt 01 — First message in the Project**

```text
This Project is my summer novella, [WORKING TITLE], written as [PEN NAME]. The house rules in the Project instructions apply to everything you do here.

Read the Project files now and tell me, in one short list, what you found: voice source (skill, style sheet, or prose sample), banned-words block, trope stack, and any planning files (Brief, Codex, Outline, chapter prompts, progress tracker, Story State Ledger). Name anything missing that the next step needs. Do not summarize my files back to me and do not start planning.

File names we will use from here: [WORKING TITLE]_Brief.md, [WORKING TITLE]_Codex.md, [WORKING TITLE]_Outline.md, [WORKING TITLE]_Ch01_prompt.md (one per chapter), [WORKING TITLE]_progress.md, [WORKING TITLE]_StateLedger.md. Chapter drafts: [WORKING TITLE]_Ch01_draft.md, with _v2 for a re-draft.

My starting point: [new idea / partial draft / complete draft to revise]. Target: a complete novella draft by April 7, about [TARGET LENGTH] words, heat [HEAT]/5, [POV].

Confirm you understand the roles in one line: you write, I edit and decide. Then wait for my next prompt.
```

## Prompt 02 — Our five-class path

*Pairs with Worksheet 02 · Use at the start of every class and any work block · Builds: today's two small targets*

Every class runs the same shape: check-in, mini-lesson, a 25-minute block, a break, optional coaching, a 20-minute block, save and commit. Prompt 02 keeps Claude inside today's worksheet so you leave with the "Leave with" item and nothing you did not ask for. It also writes your end-of-class line from what actually happened, never from what was planned.

**Bring from the worksheet:** today's class number, the one-line goal, the "Leave with" line, and what moved since last time.

**Prompt 02 — Class check-in**

```text
Class check-in. Today is Class [1/2/3/4/5] of the Beach Read Write-Along. Today's worksheet goal: [paste the one-line goal from the class worksheet]. Leave with: [paste the "Leave with" line].

Where I am: [what moved since last time / what got in the way / what exists now: words, scenes, or fixes].

Read [WORKING TITLE]_progress.md and the Story State Ledger if they exist. Then give me:
1. One small target for Block 1 (25 minutes) and one for Block 2 (20 minutes), both inside today's worksheet. Name the exact scene, passage, or planning step and where it starts.
2. The one file or fact you need from me before we start, if any. Ask for it; do not guess it.
3. Nothing else. No new plot ideas, no running ahead of today's goal, no rewriting what I did not ask about.

If I say "coaching question," switch to feedback mode for the one passage I paste: gut reaction, what is working, up to three issues, one concrete fix. If I say "commit," write my end-of-class line from what actually happened today, using only what I told you or what the tracker shows: "I worked on ___. I wrote, revised, or decided ___. My next small step is ___, during ___."
```

## Prompt 03 — Choose one story

*Pairs with Worksheet 03 · Class 1, before anything is written · Builds: a Scope Decision*

This is the planner's first contact. Before Claude builds a single thing, it confirms four facts: who you write as, whether this is new or continuing, how far along you are, and your hard requirements. Then it helps you shrink the story to the version you can finish in the life you actually have. For a partial or complete draft, Claude reads your pages. It never reconstructs them from memory.

**Bring from the worksheet:** all five fields of Worksheet 03.

**Prompt 03 — Scope the novella**

```text
Scope my summer novella. House rules apply. Do not write a premise, outline, or prose yet.

My Worksheet 03 answers:
- Starting point and what already exists: [paste]
- Strongest idea (who wants what, what stands in the way): [paste]
- Why this summer story matters to me: [paste]
- Manageable version (main couple, core conflict, limited settings): [paste]
- What I can leave out, combine, or save: [paste]

Step 1. Confirm before you build. Ask me only for what is missing from this list, in one short message: pen name and voice source; new book or continuing something (if continuing, I will give you the pages; do not reconstruct them from memory); how far along I am; hard requirements (about [TARGET LENGTH] words, heat [HEAT]/5, [POV], draft by April 7).

Step 2. After I answer, give me a Scope Decision I can paste back into Worksheet 03:
- The one story, in two sentences: who wants what, and what the season does to it.
- The manageable version: one couple, one core conflict, three settings or fewer, six named characters or fewer. Say what you cut from my list and why.
- Parked ideas: everything that belongs on a future-project list, kept as a short list so it is not lost.
- Fit check: can this be drafted in about [TARGET LENGTH] words at roughly 2,000 to 3,000 words a chapter? If not, name the one cut that makes it fit.
- Open questions: anything you still do not know that the Brief will need. Ask; do not assume.

Keep it under a page. The story stays mine: propose, do not replace.
```

## Prompt 04 — My summer novella brief

*Pairs with Worksheet 04 · Class 1 · Builds: [WORKING TITLE]_Brief.md (Core Elements, Story Promise, Costume Test, premise)*

Phases 1 and 2 of the planner. Your six worksheet answers become the 5 Core Elements, the one-sentence Story Promise, and a premise that could survive as back-cover copy. The prompt runs in two gated steps so you lock the foundation before Claude writes a word of premise. The five-point Costume Test from the Seasonal Trope Workbook is built in: Claude scores it, names the weakest point, and, if the season is still decoration, proposes the structural change that makes it cause something. Run the trope stack prompt first if you have not picked a wrapper yet.

**Bring from the worksheet:** all six fields of Worksheet 04.

**Prompt 04 — Core elements, Story Promise, premise**

```text
Build my novella Brief from Worksheet 04. House rules apply. Work in two steps and stop after Step 1.

My Worksheet 04 answers:
- Working title / intended reader / tone and heat: [paste]
- Premise sentence (When ___, these two people must ___, but ___): [paste]
- Seasonal hook (what summer makes someone do or decide): [paste]
- Core romance tropes: [paste]
- My seasonal trope stack: wrapper [WRAPPER]; core tropes [CORE TROPES]; season does: [SEASON DOES]; my Costume Test score so far: [COSTUME SCORE]
- The emotional experience I am promising the reader: [paste]
- Remove summer: what choice, pressure, or outcome would change: [paste]

STEP 1 — Lock the foundation, then stop and show me.
A. The 5 Core Elements, each in my words sharpened, not replaced:
   1. Genre: subgenre-specific ("steamy small-town summer second-chance romance," not "romance").
   2. Tropes: five at most. One seasonal wrapper from the Seasonal Trope Workbook list, two or three core tropes, and an optional personality dynamic. If I listed more, tell me which to cut and why. Do not add tropes I did not choose.
   3. Hook: one sentence. If it needs two, it is not sharp yet; show me the sharper version.
   4. Stakes: a character to root for, a nameable failure (what losing looks like on the page), and urgency that comes from the season itself (the pageant, the closing, the last flight, the family arriving). Urgency is story pressure, never a narrated countdown.
   5. Emotional core: what the reader will feel and why it matters now. For the reader, not the character.
B. The Story Promise, one sentence: "This is a [trope stack] romance about [the two leads] who are forced to [central situation] while hiding [secret or complication], leading to [promised emotional payoff]." If there is no "hiding" beat, say so. That is the tension engine and we need one.
C. The five-point Costume Test, using my "Remove summer" and seasonal-hook answers: (1) delete the season and the plot breaks; (2) the season creates the pressure, the deadline, or the trap; (3) at least one scene could only happen in this season; (4) the ending lands because of the season, not just during it; (5) I can say in one line what the season makes happen that could not happen in January. Give me the score out of 5 and the verdict: 0–1 is a costume, 2–3 is halfway, 4–5 is a real seasonal book. If 3 or below, propose three structural changes that make the season cause something, usually by giving it a deadline. I pick.
D. Banned-names check on any NEW character names. Characters from a draft I am continuing keep their names.
Stop. Wait for my corrections and my "go."

STEP 2 — After I say go, write the premise.
Act as a fiction development editor. Write a one- to two-paragraph premise that carries all five elements naturally, matches my tone and heat, and would survive as back-cover copy. No dates, no clock times, no banned words. Then run the five checks and answer each yes or no: all five elements present; my voice, not generic; hook specific; stakes concrete; a reader would click buy. If any is no, offer one refinement (sharpen the hook, raise the stakes, tune the emotional core, or recalibrate tone) and wait.

Deliver the approved Brief as [WORKING TITLE]_Brief.md containing the 5 Core Elements, the Story Promise, the Costume Test answer, and the premise.
```

## Prompt 05 — The romance at a glance

*Pairs with Worksheet 05 · Class 1 · Builds: [WORKING TITLE]_Codex.md*

Phase 3, novella-light. Your story map on Worksheet 05 (wants, fears, what keeps them apart, the summer deadline, the middle choice, the final payoff) becomes a two-page story bible that Claude reads before every drafting session. The Codex holds the plan. The Story State Ledger (Prompts 09 and 14) holds what actually got written. Keep them separate.

**Bring from the worksheet:** all six fields of Worksheet 05, plus the Brief from Prompt 04 in the Project.

**Prompt 05 — Codex**

```text
Build the Codex (story bible) for [WORKING TITLE] from my Brief and Worksheet 05. House rules apply. Keep it to about two pages; I will read this before every drafting session.

My Worksheet 05 answers:
- Lead A: wants ___; fears ___; needs to learn or choose ___: [paste]
- Lead B: wants ___; fears ___; needs to learn or choose ___: [paste]
- What brings them together, and what truly keeps them apart: [paste]
- The summer deadline, tradition, or obligation that adds pressure: [paste]
- A middle choice that brings a consequence they cannot ignore: [paste]
- The final choice and romantic payoff, what has changed: [paste]

Before you write: check any NEW character names against the banned list (existing characters from a draft I am continuing keep theirs), and ask me for any name, place, or fact you would otherwise have to invent. Fill nothing in silently.

Write [WORKING TITLE]_Codex.md with these sections:
1. Tone and voice: POV ([POV]), tense, narration personality, humor register, and how heat sits in the prose at [HEAT]/5. Point to my voice source in the Project rather than describing a generic style.
2. Setting and season: where and when; the sensory signature of this place at the height of summer (what the reader smells, hears, and touches in every scene); and the Season Rules: the specific deadline, tradition, or obligation that presses on the plot, how this town or family does summer, and what the weather can and cannot do. Season markers only, no calendar dates.
3. Main characters: for each lead, name, role, internal conflict (the wound, the lie they believe, the fear), external conflict (what forces their hand), goal / fear / need, one telling detail, and the nameable failure state (what they lose if this goes wrong).
4. Supporting cast: six or fewer named. Each has a plot or theme job; flag anyone who does not.
5. Rules and boundaries: heat ceiling [HEAT]/5 and what is on or off the page, my content limits, realism limits (travel, closures, storms), and anything the story must never do.
6. Tropes and themes: the five-or-fewer stack from the Brief, the recurring theme (home, second chances, being chosen), and how the season makes the tropes work harder.
7. Continuity notes: series ties if any, open loops to set up for a future book, and a line on what the middle choice costs, taken from my Worksheet 05, so the outline cannot skip it.
End with a one-paragraph north star: how this Codex keeps tone and character consistent when drafting drifts.

Then evaluate it against six checks and answer each honestly: emotional continuity; market fit for my readers; a different writer could draft from it in my voice; no contradictions; no banned names; heat matches [HEAT]/5. Fix anything that fails before you deliver.
```

## Prompt 06 — Plan for your actual week

*Pairs with Worksheet 06 · Class 1 (Step 1) and your first work block between classes (Steps 2 and 3) · Builds: [WORKING TITLE]_Outline.md, the corrected outline, one chapter prompt per chapter, the progress tracker, an empty Story State Ledger*

Phases 4 and 5 of the planner, scaled to a novella. Worksheet 06 gives you a word target and the work blocks you can protect. The outline becomes your work plan: about one chapter per pair of blocks. Three gated steps: outline, plot-hole check (Claude checks its own outline and you decide the fixes), then one short prompt per chapter. Each chapter prompt becomes one drafting chat.

**The novella scale.** The novel-length outline in Jessica's planner runs 20 to 26 chapters. This pack compresses the same beats to a novella of 6 to 16 chapters at roughly 2,000 to 3,000 words each. Adjust the chapter count if your chapters run shorter or longer. The ending can be an HEA (happily ever after) or an HFN (happy for now); a novella earns either.

| Target words | Chapters | Act I ends | Midpoint shift | Dark moment | Ending |
| --- | --- | --- | --- | --- | --- |
| 15,000 | 6 | Ch 1–2 | Ch 3 | Ch 5 | Ch 6 |
| 20,000 | 8 | Ch 2 | Ch 4 | Ch 6 | Ch 8 |
| 30,000 | 12 | Ch 3 | Ch 6 | Ch 9 | Ch 12 |
| 40,000 | 16 | Ch 4 | Ch 8 | Ch 12 | Ch 16 |

Beat placement by percentage: collision open (Chapter 1) · trope locked and seasonal pressure named by 25% · first kiss or near-kiss 30–35% · midpoint irreversible shift at 50% · first on-page heat 45–55% only at heat 3 or above · second heat 65–75% only at heat 4 or above · dark moment 75–80%, one chapter at most · declaration 85–92% · HEA or HFN on or around the heart of summer 92–100% · optional short epilogue.

**Bring from the worksheet:** target length, words or scenes already written, the number and length of work blocks you can protect through April 7.

**Prompt 06 — Outline, plot-hole check, chapter prompts**

```text
Outline [WORKING TITLE] to fit my actual plan, then check it, then cut it into chapter prompts. House rules apply. Three steps; stop after each one.

From Worksheet 06: target [TARGET LENGTH] words; words or scenes already written: [paste]; work blocks I can protect through April 7: [paste number and length]. Read the Brief and the Codex in the Project first.

STEP 1 — The outline, saved as [WORKING TITLE]_Outline.md.
- Chapter count: my target divided by roughly 2,500 words, between 6 and 16. Tell me the count and the per-chapter target.
- Structure, compressed for a novella. Act I (first 25%): open on a collision already in motion, lock the trope and name the seasonal pressure, forced proximity or arrangement in place by the end of the act. Act II-A (to 50%): the trope creates scenes, banter and intimacy grow, and the midpoint is an irreversible shift ("this isn't pretend anymore"). Act II-B (to 75–80%): both know they are falling, external pressure tightens, and the dark moment lands in one chapter at most, from fear, misunderstanding, or a genuine obstacle, never cruelty between the leads. Act III: a vulnerable or public move, resolution through communication, an HEA or HFN that lands on or around the heart of summer, optional short epilogue.
- Chapter 1 opens on a hook: a problem already moving, a charged collision, my lead doing something under pressure. Not telling, not backstory, not a calm ordinary morning, not snow. A hostile critic must read past paragraph two.
- Each chapter: POV ([POV], one per chapter) · Goal · Conflict · Outcome · five beats at most, written as instructions, not prose · Seasonal pressure (how the season presses on this chapter's choice, or "none" if it truly does not) · the open question the reader carries into the next chapter.
- Maps: romantic escalation (first touch, first real conversation, first kiss or near-kiss around 30–35%, midpoint at 50%, dark moment at 75–80%, declaration at 85–92%, HEA or HFN); heat map at [HEAT]/5 (first on-page heat 45–55% only if my heat is 3 or above; flag anything that would land hotter than my ceiling); seasonal pressure map (how the deadline tightens, shown through scene markers, never dates).
- Engagement pass: confirm a specific open question is live in every chapter, mark each planned reversal with the earlier chapter that plants its setup, and make each Outcome open the next chapter's loop so no seam resolves clean.
- Then the work-block map: chapters laid against my protected blocks through April 7, about one chapter per pair of blocks. If it does not fit, say so and name the one cut that makes it fit. This is a planning check, not a quota.
Stop and show me.

STEP 2 — After I approve, run the plot-hole check on your own outline. Check: cause and effect between chapters; character knowledge (no one acts on what they have not learned); timeline and travel plausibility, including weather and closures; motivation against the Codex; both leads end somewhere new and the change is earned; my lead keeps agency throughout; sagging middle and rushed beats; stakes build to the climax; tension in every chapter; genre beats present (meet, midpoint shift, dark moment, resolution); heat consistent at [HEAT]/5; every chosen trope delivered in scenes, not just named; dark moment earned and short; the five-point Costume Test on the outline (name the chapter that satisfies each of points 1 to 4: the plot breaks without the season, the season creates the pressure or deadline, a scene that could only happen in this season, an ending that lands because of the season; if you cannot name them, the outline fails); every reversal has an upstream setup; scan for any narrated countdown, date, or "days later" beat and replace it with a scene marker; banned words and names; dangling threads; an earned ending. Deliver as CRITICAL / RECOMMENDED / OPTIONAL. Then wait for my fix directive and re-output the corrected outline in full.

STEP 3 — After I approve the corrected outline, create one short chapter prompt per chapter, each as its own file, [WORKING TITLE]_Ch01_prompt.md and so on. Each prompt holds: chapter number and POV · heat for this chapter · word target · a one-sentence scene goal · the five beats · required beats (one romantic, one seasonal-pressure, one emotional, one plot) · the open question this chapter sustains and any planned reversal with where its setup lives · continuity notes (where the last chapter left us, where the next picks up, what the POV character knows and does not know yet) · voice reminders pointing to my voice source · chapter ending: open loop, forward motion, no cliffhanger button, no wrap-up · DO NOT: foreshadow later beats, write toward resolution, use banned words or names, stamp any time or date. The Chapter 1 prompt also carries the opening-hook block from Step 1. Keep each prompt short; it points to the outline, it does not repeat it.

Finish by creating [WORKING TITLE]_progress.md (every chapter prompt-ready; next to draft: Ch 1) and an empty [WORKING TITLE]_StateLedger.md with these sections: Snapshot; Chapter Event Log; Character State (knows / does not know); Canon Facts; Scene-relative Timeline; Open Threads; Continuity Watch.
```

## Prompt 07 — Choose your novella. Begin.

*Pairs with Worksheet 07 · Class 1, Block 1 and Block 2, then every drafting chat after · Builds: [WORKING TITLE]_Ch[NN]_draft.md, plus tracker and Ledger updates*

The drafting engine. Open a fresh chat inside the Project, paste Prompt 07A, then paste the chapter prompt underneath it (or the matching beat sheet line, if you took the fast lane). One chat per chapter; rename the chat "[WORKING TITLE] Ch 1" when you finish. In Block 1, draft the opening interaction (07A) or co-write it (07B). After the block, run the quality check (07C) before you move on. Revising an existing passage for a clearer character want? Use Prompt 12 with the question "What does my character want here, and which sentence already shows it?"

**Bring from the worksheet:** your one small target and passage location.

**Prompt 07A — First draft, ghostwriter mode (Block 1)**

```text
Draft Chapter [N] of [WORKING TITLE]. Ghostwriter mode: you write the whole chapter, I edit. House rules apply.

Read first, every time: the house rules, my voice source and banned-words block, [WORKING TITLE]_Codex.md, [WORKING TITLE]_Outline.md, the Chapter [N] prompt (pasted below or in the Project), the previous drafted chapter if there is one, and the Story State Ledger in full. If the chapter prompt, the Codex, or the Outline is missing, stop and ask. Do not draft from a gap.

Draft to the chapter prompt, in my voice, at [HEAT]/5, about [per-chapter word target] words. Rules while you write:
- The prompt is the destination, not the itinerary. Order beats by dramatic pressure, never echo the prompt's wording, and never let a reader reverse-engineer the outline from the chapter.
- Open inside a moment. Chapter 1 opens on the hook in its prompt, no warm-up.
- Single POV. Sensory detail and bodily reaction over explanation. Characters rarely say exactly what they mean.
- Vary sentence openings and length: no "[Name] + verb" runs; at least one very short line and one long one in any weighty paragraph.
- Show, then stop. No sentence explaining a gesture that already landed. No "he could see," "she realized," "what he saw was."
- Keep emotion mixed. Let her want the wrong thing; leave ambivalence on the page. No life-lesson endings.
- Keep one specific unanswered question running at all times. Any reversal must be set up earlier and happen mid-scene, never as a last-line shock.
- The season does work in the scene: a tradition, a deadline, weather, a room mid-preparation. Decoration alone is a fail.
- No narrated clocks, dates, countdowns, or counted durations. No counting tic.
- End mid-scene or on forward motion. An open loop, not a cliff.
- A character knows only what the Ledger says they know. Every detail matches the Canon Facts. If you need a fact that is not in the files, leave a [BRACKETED PLACEHOLDER] and list it. Do not invent it.

Before you deliver, self-check and fix: banned names and hard-zero AI tells (search for them literally); crutch words; single POV; no time stamps; no counting tic; opening in motion; varied sentences; open-loop ending; engagement loop live; no cluster of three or more structural tells (prestige abstractions, "not X, it's Y" frames, question-then-tidy-answer, tidy triads, agentless sentences, sanded emotion, telegraphed theme, even sentence lengths, prompt echo, empty transitions); show-then-stop; told emotion rendered; only outlined content. Then run the Does-It-Fit gate against the Codex, the Outline, and the Ledger: cause and effect, motivation, no convenient props, capability paid for, genre and heat fit, knowledge access, and ripple on later chapters. Name every contradiction loudly. Never smooth one over.

Deliver as [WORKING TITLE]_Ch[NN]_draft.md with the header: "# [WORKING TITLE] — Chapter [N] · Pen name: [PEN NAME] | POV: [character] | Heat: [HEAT]/5 | Draft v1". Then update [WORKING TITLE]_progress.md (status: drafted; next to draft) and the Story State Ledger (event log row, character state, new canon facts, open threads, continuity watch). Then stop and report: word count, self-check status, placeholders and questions for me, and the handoff line "Ready for the editing pass on Chapter [N]."
```

**Prompt 07B — Co-write mode (Block 2, or any 20-minute block)**

```text
Co-write mode for Chapter [N] of [WORKING TITLE]. I lead. House rules and the Chapter [N] prompt apply.

Here is where we are and what the next beat needs to do: [paste your last paragraph or two, plus the emotional goal of the next beat].

Continue for one paragraph to one page at most, in my voice, then stop and hand it back. Stop at a natural beat, not a cliff. If I am stuck on a transition, offer two or three one-sentence options instead of writing it for me. If what I pasted is off-brand, off-outline, or pacing wrong, say so in one line before you continue past it. Do not rewrite my paragraphs unless I ask. Same banned list, heat, POV, and no-time-stamp rules as always.
```

**Prompt 07C — Quality check after the block (editing Pass 1)**

```text
Quality check Chapter [N] of [WORKING TITLE] against its chapter prompt, the Codex, and the Ledger. Answer each item yes or no with the exact line or passage, then revise what fails before you hand it back:
1. Natural prose: reads human, no AI-isms, no repeated words or phrases, no adverb crutch.
2. Tone and voice match my voice source at [HEAT]/5.
3. Outline adherence: this chapter's prompt only; nothing from later chapters, nothing resolved early, no speeding the book.
4. Arc consistency with the outline.
5. Romantic and emotional progression right for this point in the book.
6. Pacing and transitions earned, not rushed.
7. Show versus tell: flag every told emotion and render the ones that matter.
8. Ending: an open loop with forward motion; ends on the beat; no foreshadowing; no wrap-up.
9. Single POV, no head-hopping.
10. Heat at [HEAT]/5 and satisfying for my readers at that level.
11. Banned list: names, words, phrases, time stamps, counting tic.
Report honestly, including anything you left in on purpose and why.
```

**Prompt 07D — Batch mode (between classes, when the plan is solid)**

```text
Draft Chapters [N] through [M] of [WORKING TITLE] in sequence, ghostwriter mode, house rules apply. Before each chapter, read the chapter you just drafted and the freshly updated Story State Ledger. After each chapter, update the Ledger and the progress tracker before you start the next. If a chapter needs a fact that is not in the files, pause that chapter, log the question, and continue with the chapters that are not blocked. Stop after Chapter [M] and give me a batch report: each chapter's POV, heat, word count, and self-check status; every placeholder and question; and the handoff line for the editing pass.
```

## Prompt 08 — Make the season matter.

*Pairs with Worksheet 08 · Class 2 · Builds: a scene with a want, an obstacle, and a turn, plus a Ledger update*

Worksheet 08 asks for four things in one line: what the character wants, the obstacle, the seasonal pressure, and the resulting choice. Prompt 08 runs the Costume Test at scene level before anything is written, then drafts or strengthens the scene toward a turn the character chooses. Block 2's question, "what does the final paragraph make the reader expect next," is the re-hook check from the engagement loop, and the prompt makes Claude answer it in one sentence.

**Bring from the worksheet:** your want / obstacle / seasonal pressure / choice line, and the scene or scene segment if one exists.

**Prompt 08 — The scene turn**

```text
Make the season matter in this scene. House rules apply. Chapter [N], [WORKING TITLE].

My Worksheet 08 line: [Character] wants [___]; obstacle [___]; seasonal pressure [___]; resulting choice [___].
What exists: [paste the scene or scene segment, or "nothing yet; the chapter prompt is in the Project"].

Step 1, before you write: run Costume Test points 2 and 3 on this scene in two lines. Does the season create the pressure, the deadline, or the trap here, and could this scene only happen in this season? If the seasonal pressure were gone and the choice would still happen the same way, propose three ways the season could force the turn (a tradition that cannot be skipped, a deadline the town imposes, weather that closes a door, a family obligation that puts them in the same room). I pick one.

Step 2, in my voice: [draft the scene toward the turn / strengthen the motivation in my existing scene without changing my plot or my word choices unless you flag them]. The want must be visible in what the character does, the obstacle must cost something on the page, and the turn must be a choice the character makes, not something that happens to them. Single POV, heat at or below [HEAT]/5, the season working in the room, no narrated dates or countdowns.

Step 3, the final paragraph: tell me in one sentence what it makes the reader expect next. If the answer is "nothing in particular" or "a shock," the ending is wrong. End on unfinished business or forward motion with the next loop already open, and show me the revised last paragraph.

Then update the Ledger for this scene: event, what each character now knows, any new canon fact, open threads. Stop.
```

## Prompt 09 — Connect the middle.

*Pairs with Worksheet 09 · Class 3 · Builds: a rebuilt Story State Ledger, a plot-hole report, the repaired link, a remaining-work list*

Worksheet 09's chain, "Because ___ happened, my character chooses ___, so ___ follows," is a cause-and-effect test. Prompt 09 is the continuity pass from the ghostwriter and the plot-hole checker from the editing workflow, run together. First Claude rebuilds the Ledger from the actual pages, so it knows what each character has learned and what was planted. Then it runs the Does-It-Fit gate on your chain and the drafted chapters, repairs the one link you brought using only what the pages already support, and prices out the remaining work against your blocks.

**Bring from the worksheet:** your Because / chooses / so chain, and the weakest transition or gap.

**Prompt 09 — Cause and effect, continuity, remaining work**

```text
Connect the middle of [WORKING TITLE]. House rules apply.

My Worksheet 09 chain: Because [___] happened, my character chooses [___], so [___] follows.
The weakest link or bottleneck I brought: [paste the transition, gap, or scene; or describe the missing connection].

Step 1 — Rebuild the Story State Ledger from the actual pages, not from the outline. Read every drafted chapter in the Project in order and fill: Snapshot; Chapter Event Log (what happened, where each chapter left off, the emotional shift); Character State for each lead (wants right now, knows, does not know, location, relationship temperature, last seen); Canon Facts established in prose, with the chapter number; scene-relative Timeline (order and felt elapsed time, how far the season has advanced, no dates); Open Threads with the chapter planted and the chapter they must pay off by; Continuity Watch. Show me the Snapshot and anything that contradicts the Codex or the Outline. Flag; do not smooth.

Step 2 — Run the Does-It-Fit gate and the plot-hole check on my chain and on the drafted chapters so far: cause and effect (every change of state traces to an on-page cause); motivation (the choice fits the character the Codex and the pages have built); convenience (no prop or coincidence exists only to enable the next beat); capability (nobody is made dumb to fit a beat); knowledge access (no one acts on what they have not learned; check the Ledger); setups logged and payoffs owed; introduced-but-dropped people, objects, or details; contradictions with earlier chapters; off-page logic that strains belief (travel, weather, closures, who could be where at the height of summer). Also the midpoint check: has the story crossed an irreversible shift, or is it still pretending? Deliver as [PLOT HOLE] / [SETUP LOGGED] / [PAYOFF CHECK] / [WATCH], each with chapter and passage.

Step 3 — Repair. For the link I brought, write the missing consequence or transition in my voice, or propose the one-line motivation or continuity fix, using only what the pages already support. Do not invent new facts to patch a hole. If the hole needs a new fact, ask me and leave a [PLACEHOLDER].

Step 4 — Remaining work, in order: 1 ___ 2 ___ 3 ___, each with the scene or fix, roughly how many words or minutes, and whether it is a gap, a repair, or new drafting. Then a one-line fit check against my remaining work blocks through April 7. If it does not fit, name the simplification, not extra homework. Update the progress tracker. Stop.
```

## Prompt 10 — Move toward the ending.

*Pairs with Worksheet 10 · Class 4 · Builds: ending chapters or a focused revision, plus the short quality-check list*

Worksheet 10 starts with one question: what must the reader understand or feel by the end? Prompt 10 holds the ending rules from the planner's outline (a short dark moment from fear, never cruelty; resolution through the two leads talking; an HEA that lands on the heart of summer and pays every planted thread) while Claude drafts the next missing scene or runs one focused pass on a complete draft. It ends with the short quality-check list you leave class with.

**Bring from the worksheet:** your answer to "what must the reader understand or feel," and which scenes are still missing.

**Prompt 10 — Ending chapters and the short quality check**

```text
Move [WORKING TITLE] toward its ending. House rules apply.

What the reader must understand or feel by the last page: [paste your Worksheet 10 answer].
Where the draft stands: [complete / these scenes still missing: ___]. Read the progress tracker, the outline's final chapters, and the Ledger first.

If scenes are missing, draft the next one I name, using the first-draft rules, and hold these ending rules:
- The dark moment is one chapter at most and comes from fear, misunderstanding, or a genuine obstacle. Never cruelty or betrayal between the leads. It resolves through the two of them talking and choosing, not a third-party rescue or a convenient reveal.
- The declaration is a vulnerable or public move that costs the character something they have avoided all book. It pays the Open Threads in the Ledger; check every planted setup and name any you cannot pay.
- The HEA or HFN lands on or around the heart of summer and answers the Story Promise's payoff in the Brief. Warm, specific, earned. Costume Test point 4 applies: the ending lands because of the season, not just during it. The season does its last piece of work in the scene itself: the tradition kept, the door reopened, the thing that could not happen in January.
- No epilogue unless the outline has one. If it does, keep it short, low stakes, and anchored in a scene, never "one year later."
- The last chapter still ends on an image or a want, not a stated moral or a tidy theme.

If the draft is complete, run one focused pass instead: [name it: quality check on Chapter N / motivation in the dark moment / cause and effect across Chapters N to M / seasonal payoff]. Diagnose first, quote the passage, then revise only what I approve.

Then give me the short quality-check list for the ending chapters: motivation visible in action; cause and effect unbroken from the midpoint; each lead ends somewhere new and earned; my lead keeps agency; heat consistent at [HEAT]/5; seasonal payoff on the page; no time stamps; banned list clean; open threads paid. Mark each pass or fail with the passage. List scenes still needed, if any. Update the tracker and the Ledger. Stop.
```

## Prompt 11 — Review. Strengthen. Plan.

*Pairs with Worksheet 11 · Class 5 and every chapter after the draft · Builds: edited chapters, an arc check, a manuscript audit list*

The editing passes. Each pass looks for one thing. Run them in order, in one session per chapter, so the voice stays consistent from the first pass to the last. Claude flags with the exact line, revises what fails, and shows the before and after. The read-aloud pass belongs to you; no prompt replaces it. Use 11A on one chapter in class, 11B when the romance feels fast or slow across chapters, and 11C once the draft is complete.

**Bring from the worksheet:** whether the draft is complete, and the passage or missing scene that would help most today.

**Prompt 11A — Full edit sequence, one chapter**

```text
Full edit sequence on Chapter [N] of [WORKING TITLE]. House rules apply. Run the passes one at a time, in this order, in this one session. Each pass looks for one thing. Flag every issue with the exact line or passage, revise what fails, and show me before and after. Do not just list problems. Confirm my heat level ([HEAT]/5) and my voice source before you start.

Pass 1 — Quality check, eleven points: natural prose, tone, outline adherence, arc, romantic and emotional progression, pacing, show versus tell, an open-loop ending with no foreshadowing, single POV, heat, banned list.
Pass 2 — Plot holes: cause and effect, setups logged, payoffs owed, character knowledge, in-character decisions, dropped elements, contradictions with earlier chapters, off-page logic. Check against the Ledger.
Pass 3 — Timeline: scene duration, sequence against the previous chapter, travel and logistics, season, weather and light, fatigue and recovery, references to earlier events, and how far the season has advanced. Keep a scene-relative timeline log; nothing in the prose gets a date or a clock.
Pass 4 — Line edit: echoes within two or three paragraphs (eyes, heart, breath, chest), filter words (felt, noticed, realized, seemed, watched), weak verbs and "began to," adverb crutches, dialogue tags trimmed to said or an action beat, sentence variety, overwriting, filler, body-language inventory, rhythm read aloud.
Pass 11 — Present-moment pass: catch "she would later realize," "she had no idea," "little did she know," outcome leaks, and narrator drift into hindsight. Recast within what the scene already contains; never add a new fact. Protect legitimate woulds (habitual past, conditionals, dialogue, a character's in-the-moment fear). Mark ambiguous ones [WOULD, CONFIRM] and ask me.
Pass 12 — Structural de-AI sweep: prestige abstractions, "not X, it's Y" frames, question-then-tidy-answer, tidy triads, agentless sentences, sanded emotion, telegraphed theme, even sentence lengths, outline echo, empty transitions. Flag the cluster (three or more), not the stray; log defensible single uses.
Pass 5 — Dialogue: subtext, distinct voices with the names covered, banter rhythm, exposition dumps, tag and action-beat balance, contractions, trailing off, pet phrases.
Pass 6 — Heat scene edit, only if this chapter has intimacy, calibrated to [HEAT]/5: emotion over mechanics, five senses, build and push-pull, my voice intact, verb variety, vocabulary matched to my level, emotional aftermath, consent and power intact. Skip for a closed-door chapter and say so.
Pass 7 — Developmental: scene purpose, motivation clarity, conflict on every page, stakes legible, voice drift, pacing drag, setups and payoffs, romantic push-pull right for this point, the question the reader asks at the end, genre expectation at this beat.
Pass 8 — Voice audit against my voice source: does this sound like [PEN NAME] from the first page to the last? Humor, warmth, interiority, sentence rhythm, seasonal texture without greeting-card cheese.
Pass 9 — Engagement: stakes legible on the page, a specific open question live by the midpoint, reversals set up (no gotchas), turns mid-scene rather than end-buttons, a seam that re-hooks instead of resolving clean, no over-hooking.

After the passes: update the Ledger and the progress tracker (status: edited), then list what you changed, what you left alone on purpose, and anything for me to decide. The read-aloud pass is mine; do not call the chapter finished.
```

**Prompt 11B — Arc pacing check across chapters (editing Pass 10)**

```text
Arc pacing check across Chapters [N] to [M] of [WORKING TITLE]. Use the Ledger and the chapters in the Project. For each lead and for the relationship give me: trajectory (where they started, where they are now); pacing verdict (on pace / rushed / stalled / uneven) with the chapter where the problem starts; beat check (meet, building awareness, first vulnerability, midpoint shift, dark moment, resolution: hit / early / late / missing / not yet due); balance (is one lead doing all the opening up, and is that intentional); emotional capital (any payoff bigger than what the pages have banked, including whether the romance is credible for the actual story time a seasonal novella covers); and heat versus emotion sync at [HEAT]/5. Diagnose; do not invent plot. Log each chapter's emotional state in the Ledger and tell me what you logged. The fix is mine.
```

**Prompt 11C — Manuscript audit, complete draft**

```text
Manuscript audit of [WORKING TITLE], full draft in the Project. House rules apply. Run the plot-hole and timeline checks at manuscript level first, then review: arc completion and whether each change is earned; motivation consistency; voice drift from Chapter 1 to the end; whether every named character earns a place; sagging middle and rush points; scene-and-sequel balance; chapter length outliers; tension throughline; stakes escalation; dark moment earned; what the book is about beneath the plot and whether the season carries it; genre beats; ending satisfaction; setting and atmosphere consistency; repeated phrases and adverb density; cliché audit; readability; heat consistency at [HEAT]/5; genre promise delivered against the Story Promise in the Brief; and a specific unresolved question running unbroken across the book with no clean stopping point at any chapter seam. Deliver a prioritized list, CRITICAL / RECOMMENDED / OPTIONAL, each item with chapter and passage. Then draft one revision prompt per affected chapter for me to approve. Do not start revising.
```

## Prompt 12 — Optional coaching prep

*Pairs with Worksheet 12 · Before class or any time · Builds: a sharp read of one passage and the one question worth bringing to coaching*

Feedback mode: Claude reads as an editorial partner, not a cheerleader. Gut reaction, what is working, up to three issues, one concrete fix. You can reject any rewrite. Before you paste, do what the worksheet says: remove personal, client, or unrelated manuscript information, and choose a passage you are comfortable sharing with the tool.

**Bring from the worksheet:** the short passage, the effect you want, and your one specific question.

**Prompt 12 — Feedback mode**

```text
Feedback mode. Read this passage from [WORKING TITLE] as a sharp editorial partner, not a cheerleader. House rules apply. Do not rewrite the passage.

The effect I want the reader to feel or understand here: [paste from Worksheet 12].
My one specific question or sticking point: [paste].
Passage (short): [paste].

Give me:
1. Gut reaction, one sentence. Did it land or not.
2. What is working, specifically: name the sentence or move that already does the job.
3. What needs attention, one to three issues at most, each quoting the line.
4. One concrete fix: rewrite one problem sentence to show what you mean, in my voice. Only one.
If the scene is broken underneath (motivation, structure, point of view), say so plainly first; a polished sentence in a broken scene is wasted work. Then give me the one question worth bringing to coaching, in a single line I can read aloud.
```

## Prompt 13 — When the writing gets stuck

*Pairs with Worksheet 13 · Any block · Builds: one small move and a place to start*

Five small moves, one for each option on Worksheet 13. Each one is sized to the minutes on the worksheet and ends with a breadcrumb so the next block has a starting point. You do not have to solve the whole novella to make useful progress.

**Prompt 13A — Blank page (5 minutes)**

```text
Blank-page start, co-write mode. Chapter [N], [WORKING TITLE]. My character wants [___], but [___], so they choose [___]. Write only the next exchange: two to six lines of dialogue with the minimum action beats, in my voice, single POV, heat at or below [HEAT]/5. Leave [RESEARCH] placeholders for anything we do not know. Then stop and give me one line to start from.
```

**Prompt 13B — Stalled middle (5 minutes)**

```text
Stalled middle. Here is the last choice my character made: [paste or describe]. List three possible consequences, one sentence each, that follow from the Ledger and the Codex without inventing new facts. Mark which one tightens the seasonal pressure. I pick one; then write only its first paragraph and stop.
```

**Prompt 13C — Revision fog (10 minutes)**

```text
Revision fog. Keep my original exactly as pasted. Read this paragraph and mark, with the exact words, where the meaning or the emotion blurs: [paste one paragraph]. Then revise only that marked passage, in my voice, changing nothing else. Show the original and the revision side by side so I can keep mine if I prefer it.
```

**Prompt 13D — Low-energy day (5 minutes)**

```text
Low-energy block. Give me three scene beats for the next scene in Chapter [N], one line each, pulled from the chapter prompt and the Ledger, in the order of dramatic pressure. No prose. Or: here is a paragraph I dictated; fix only punctuation, capitalization, and obvious transcription errors, and keep every word choice and every sentence as mine: [paste].
```

**Prompt 13E — Missed class or interrupted week**

```text
I missed Class [N] / my week got interrupted. Read the progress tracker and the Ledger. Give me one 20-minute work block that moves the novella, with the exact starting point, and a smaller version if 20 minutes is too much. No doubled homework, no catching up on everything at once. Then adjust the work-block map in the outline file to what is actually left through April 7 and tell me what changed.
```

## Prompt 14 — My work-block log

*Pairs with Worksheet 14 · After every work block, one minute · Builds: an updated progress tracker and Story State Ledger*

The tracker is status: what is drafted, edited, approved, and what comes next. The Ledger is memory: what actually happened on the page, who knows what, which facts are locked, which threads are open. Both get updated after every block so the next session knows where to start without you re-explaining anything. The optional progress post is written only from what you logged.

**Bring from the worksheet:** date and minutes, your small target, what changed, your next starting point.

**Prompt 14 — Log the block**

```text
Log this work block for [WORKING TITLE]. Date / minutes: [___]. My small target was: [___]. What changed: [words written, passage revised, decision made, or cut]. Next starting point: [___ or "you tell me"].

Update [WORKING TITLE]_progress.md: chapter status (prompt-ready / drafted / edited / approved), the "next to draft" line, flags and open questions. If I wrote or revised prose, update the Story State Ledger from those pages: event log, character state (knows / does not know), canon facts, timeline order, open threads, continuity watch. Then re-read the new pages against the Ledger and flag any contradiction; do not smooth it.

Report in four lines: what you logged; the next starting point; a pace note (actual output against my estimate from Worksheet 06, as a planning check, not a verdict); and anything you are unsure about. If I ask for a progress post, write it only from this log: "I worked on ___. I wrote, revised, or decided ___. My next small step is ___, during ___."
```

## Prompt 15 — My next clear commitment

*Pairs with Worksheet 15 · After any class and at the end of the course · Builds: the remaining work in priority order and one next task with a "done" definition*

Prompt 15 reads the tracker, the Ledger, and the outline and gives you an honest picture of what is left, without new plot or promised outcomes. If you are still drafting after April 7, it names the missing scenes and builds a completion date instead of a rushed release.

**Bring from the worksheet:** your current stage and the blocks you can protect.

**Prompt 15 — Remaining work and the next task**

```text
Help me set my next clear commitment for [WORKING TITLE]. Read the progress tracker, the Ledger, and the outline. Current stage: [still drafting / revising / editing / production]. My available blocks: [___].

Give me: what is already working and worth keeping (quote the tracker; no flattery); the remaining manuscript work in priority order, each line a scene or fix with a "done" definition; my very next task and exactly what done looks like; a realistic date for it given my blocks; and a fallback if that block falls through. If I am still drafting after April 7, name the missing scenes, protect the next achievable block, and propose a completion date. An unfinished draft needs a plan, not a rushed release. No new plot. Do not promise outcomes you cannot see.
```

## Prompt 16 — Choose your release runway

*Pairs with Worksheet 16 · After the draft · Builds: the stage list with "done" definitions and durations, worked back from your tentative date*

Your release date is yours, chosen after the draft, with time for revision, editing, proofreading, formatting, cover work, and platform review. The Seasonal Trope Workbook's market note still applies as context: Summer readers shop from mid May to mid August, with the launch sweet spot from mid May to the first days of June. A draft finished on April 7 leaves about six weeks for editing and production before the late-May sweet spot. If that does not fit, aim for a July release inside the window, or decide on purpose that this is next year's summer book. Both are fine. Prompt 16 lists the stages in the worksheet's order (finish, revise, edit, proofread, cover and details, format and check the files again, platform review) and marks every duration as an estimate. Check your platform's current review times yourself. Worksheet 16 holds the result on its own; if you have the Seasonal Marketing Planner (part of the Premium toolkit), you can carry the dates into it for a week-by-week calendar.

**Bring from the worksheet:** your tentative release date or the date you will decide by, and the outside help you need to confirm.

**Prompt 16 — Release runway**

```text
Build my release runway for [WORKING TITLE] from where the draft actually stands (read the tracker). My tentative release date, or the date I will decide by: [___]. Outside help I need to confirm (editor, proofreader, cover, formatter): [___].

List the stages in order, each with a "done" definition and a realistic duration range for a novella of about [TARGET LENGTH] words: finish draft; structural revision from the manuscript audit list; editing passes per chapter (the full sequence, one chapter at a time, plus my read-aloud pass); proofreading; cover and book details (title, subtitle, description, categories, keywords from my trope stack); formatting and file checks, with one more read of the formatted file before upload; platform review time plus a buffer for corrections. Work backward from my tentative date and say plainly whether it fits. If it does not, give me the date that does. Then say where that date lands against the Summer & Beach Read buy window (from mid May to mid August, sweet spot from mid May to the first days of June): inside it, late in it, or after it. If after, say plainly that this becomes next year's summer book unless I choose a late-window release, and that both are fine when decided on purpose. Mark every duration as an estimate; I will check my platform's current review times myself. Do not invent prices, vendors, or guarantees. Output as a table I can copy into Worksheet 16.
```

## Prompt 17 — A simple marketing plan

*Pairs with Worksheet 17 · After the draft, kept separate from manuscript blocks · Builds: your trope stack translated the way the Seasonal Trope Workbook does it (search phrases, seven KDP keyword slots, subtitle line, hashtags, positioning line, hook skeleton), plus a one-sentence description and three actions*

This is the Seasonal Trope Workbook's "Your Seasonal Stack, Translated" step, run against the finished book. Everything comes from the Brief, the trope stack, and the manuscript in the Project. Claude writes nothing about a book it has not read, promises no scene that is not on the page, and invents no quotes, sales claims, or comparisons. Season-speak is the language readers type into a search bar: your wrapper's search phrase plus your core tropes plus your shelf word.

**Bring from the worksheet:** your time and budget limit, and the promotion you will skip.

**Prompt 17 — Reader-facing promise**

```text
Translate my seasonal trope stack into reader-facing copy for [WORKING TITLE], the way the Seasonal Trope Workbook does it. Use the Brief (Story Promise, stack, emotional core), my trope stack entry, and the drafted manuscript in the Project. Use only what is actually in the book. If a scene or trope is not on the page, do not promise it. If you are unsure, ask.

Home base: genre shelf [GENRE SHELF]; heat band [HEAT BAND]; wrapper [WRAPPER] with its search phrase [WRAPPER SEARCH]; core tropes [CORE TROPES].

Give me, in this order:
1. Search phrases readers type: four short phrases built from the wrapper's search phrase, my core tropes in lowercase, the word summer, and my shelf word (for example "beach house small town romance," "grumpy sunshine summer romance"). Put "clean" in front of one if my heat band is clean.
2. Seven KDP keyword slots, one phrase per slot, 50 characters or fewer, longest tail first, no duplicates: wrapper + summer + shelf; first trope + summer + shelf; second trope + wrapper + shelf; first and second trope + beach read book; third trope + summer story; (clean) summer + shelf + first trope; beach read + shelf + standalone or series. Flag any slot over 50 characters and trim it.
3. Subtitle line in title case: "A [Wrapper] Summer [Shelf]," without saying Summer twice if the wrapper already carries it.
4. Hashtag set: #BeachRead #SummerRomance #SummerReads #VacationRomance, one tag per core trope, and the heat tags (#CleanRomance #SweetRomance for clean, #ContemporaryRomance #RomanceReader for warm, #SpicyRomance #BookTok for spicy). With no romance thread use #BeachReads #SummerReads #VacationReads #BookishCommunity #BookishCommunity instead.
5. Positioning line, one sentence, for the subtitle field, ad copy, and a pinned post: "A [wrapper] [shelf] with [core tropes], for readers who want sun-warmed escape and [a kiss worth waiting for / slow-burn heat / plenty of spice]." This is Worksheet 17's reader-facing promise.
6. Hook skeleton with the blanks filled from the manuscript, not polished: "Your setup: [wrapper]. When [lead] [what drops them into it], they are stuck with the one person they swore they were done with until [the summer deadline], and they have that long to [what they must decide or fix]. Why now: [what the season makes happen]." Leave any blank the book does not answer yet as [___].
7. A one-sentence description that is plain, specific, and true to the story, at [HEAT]/5. No "little did she know," no clichés, no spoilers past the midpoint.
8. One useful action before release, one for release week, and one after, each with a "ready when" line and sized to my limit: [time and budget limit from Worksheet 17]. Name the promotion I will skip.
Do not invent review quotes, sales claims, or comparisons to real books I did not give you. Keep the whole thing under a page.
```

## Prompt 18 — Scene workbench

*Pairs with Worksheet 18 · Any class or outside block · Builds: one scene, in the mode you choose, with a breadcrumb for next time*

The reusable page. Name the scene and the target, give the want, the obstacle, and the choice or turn, and pick a mode: ghostwrite it, co-write it, explore three ways it could turn, or revise your draft. It ends with a breadcrumb so your next block starts moving instead of warming up.

**Bring from the worksheet:** scene and target, want + obstacle + choice or turn, and your draft if you have one.

**Prompt 18 — One scene, any block**

```text
Scene workbench for [WORKING TITLE]. House rules apply. Scene and target: [___]. Want + obstacle + choice or turn: [___]. Mode: [ghostwrite: draft the scene / co-write: I start, you continue a paragraph to a page and stop / explore: give me three ways this scene could turn, one line each / revise: here is my draft, flag first, then fix only what I approve].

Read the chapter prompt if one exists, the Codex, and the Ledger. Single POV, heat at or below [HEAT]/5, the season doing work in the room, no narrated time stamps, banned list clean, open inside a moment, end on forward motion. If you need a fact that is not in the files, leave a [PLACEHOLDER].

Finish with a breadcrumb: the next line, action, or question I can start from in my next block. Then update the Ledger if new prose exists, and stop.
```

---

© 2027 Clark Publishing House LLC · The Invisible Pen · Your story. Your pace. Your release date.
