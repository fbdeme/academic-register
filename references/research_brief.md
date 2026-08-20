# Academic Register — Research Brief

> Foundation for the `academic-register` skill. Compiled 2026-08-20 from three parallel web
> surveys (problem/community · prescriptive rubrics · existing tools). Every claim carries a
> source URL; unverified items are flagged. This is the *why*; `SKILL.md` is the *how*.

Sibling skills this one is built to pair with: **`korean-humanizer`** (the CJK analog — mirror its
S1/S2/S3 severity tiers, iron laws, and pattern catalog) and **`prose-readability`** (measure with
`density.py` before editing; "fix by MOVING text, not adding hedges"). This skill is, in one line,
**the English scholarly-register counterpart of `korean-humanizer`.**

---

## 1. The core finding: two OPPOSITE failure modes

"My academic writing sounds wrong" is really two complaints pointing in opposite directions. A skill
that treats them as one — a single "make it more formal" pass — will push the writer from A straight
into B. This is the load-bearing design constraint.

| | **A — too informal / colloquial** | **B — sounds AI-written / inflated** |
|---|---|---|
| Symptoms | contractions, idioms, phrasal verbs, casual qualifiers ("really", "a lot", "stuff"), conversational openers ("Well,", "So"), rhetorical questions, 1st/2nd person, sentence fragments, "punchy" journalistic verbs | over-formal, promotional/"puffery", hedge-heavy, tricolons, "delve/underscore/showcase", "not only… but also", "it is worth noting", vague attribution |
| Who flags it | reviewers, advisors (the classic note) | reviewers/editors accusing you of AI — often with **no specific evidence**; overlaps with non-native-speaker suspicion |
| Era | perennial | 2024–2026, escalating |

**The genuine intersection** (reads as *both* non-academic *and* AI — the highest-value targets):
1. Rule-of-three / tricolons ("innovative, transformative, and groundbreaking")
2. Em-dash density (dramatic register **and** the #1 AI signature)
3. Negative parallelism ("not only… but also", "it's not X, it's Y")
4. Hedging clusters + filler ("it is worth noting", "it is important to note")
5. Journalistic/promotional verbs + punchy fragments ("boasts", "showcases", "underscores")
6. Vague attribution ("studies show", "experts say" with no citation) — informal *and* an AI-hallucination flag

### Sources (problem & AI-tells)
- Kobak, González-Márquez, Horvát, Lause, **"Delving into ChatGPT usage in academic writing through excess vocabulary,"** arXiv:2406.07016 (2024). ~280 "excess" style words spiked in 2024 PubMed abstracts (~66% verbs, ~18% adjectives); top markers **delves** (freq. ratio r≈25.2), **showcasing** (r≈9.2), **underscores** (r≈9.1); ≥10% of 2024 abstracts show LLM markers. https://arxiv.org/abs/2406.07016 (HTML https://arxiv.org/html/2406.07016v1)
- **Wikipedia:Signs of AI writing** (WikiProject AI Cleanup) — the canonical crowd taxonomy. Overused words: delve, boasts, crucial, intricate, interplay, landscape, meticulous, pivotal, underscore, tapestry, testament, vibrant, align, enhance, fostering, showcasing, robust, profound, groundbreaking; "stands as a testament", "plays a vital role", "evolving landscape"; negative parallelism; travel-guide register; tricolons; tacked-on "-ing" clauses. **Explicitly NOT a banned-word list — a pattern catalog, not proof** (build this caution in to avoid overcorrection). https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing
- FSU, **"Why Does ChatGPT 'Delve' So Much?"** (COLING 2025) — links RLHF/annotator dialect to the overuse. https://aclanthology.org/2025.coling-main.426.pdf
- medRxiv, **"A Surge in AI-Associated Words"** — "delve" rare → 2,500+ PubMed mentions by 2023. https://www.medrxiv.org/content/10.1101/2024.05.31.24308296.full.pdf
- SAGE for peer reviewers, **"AI detection… red flags"** (2025) — reviewer vocabulary: "repetitive phrasing", "over-explanation of obvious points", "generic filler", "lifeless prose", "absence of authorial voice". https://www.sagepub.com/explore-our-content/blogs/posts/sage-perspectives/2025/06/11/ai-detection-for-peer-reviewers-look-out-for-red-flags
- **Paul Graham** on the "hard-hitting journalistic style" AI tell (the punchy-register signature). https://x.com/paulg/status/2058844147092488401 — his inverse test "Would I say this to a friend?" is a useful balance pole.
- False-accusation / non-native-speaker harm: Dementia Researcher, "'Obviously ChatGPT'…" https://www.dementiaresearcher.nihr.ac.uk/obviously-chatgpt-reviewers-accused-me-of-scientific-fraud/ ; Vanderbilt disabled Turnitin's AI detector (disproportionate false flags on non-native/neurodivergent writers) — coverage https://tech.yahoo.com/ai/articles/falsely-accused-using-ai-wishes-100007497.html
- Retraction Watch running list of ChatGPT-fingerprint papers ("As an AI language model…"). https://retractionwatch.com/papers-and-peer-reviews-with-evidence-of-chatgpt-writing/
- OpenAI "fixed ChatGPT's em-dash problem" (Nov 2025) — em-dash-as-AI-tell is now mainstream. https://techcrunch.com/2025/11/14/openai-says-its-fixed-chatgpts-em-dash-problem/

> ⚠️ Honesty flag: Reddit (r/AskAcademia, r/PhD) and StackExchange threads are blocked to the crawler.
> The community complaints are real and documented via the analyses above (Warwick "Accused" study,
> Dementia Researcher, Anita Samuel Substack), but individual thread URLs were **not** fabricated.

---

## 2. The prescriptive rubric (R1–R10) — canonical, multi-source

These substitution classes appear consistently across independent writing centres (York, GMU, LetPub,
Writefull, Purdue OWL, Manchester), which is what makes them canonical rather than one site's opinion.
Each is a **detect → substitute** rule, not a delete rule.

- **R1 · Contractions → full forms.** can't→cannot, don't→do not, it's→it is, we've→we have. (Except inside a direct quotation.) *Sources: York, GMU, LetPub, Writefull.*
- **R2 · Phrasal verbs → single Latinate verb.** look at→examine, go up→increase, cut down→reduce, find out→determine, talk about→discuss, sum up→summarize. **Exception (all sources agree): keep established scholarly phrasals** — carry out, consists of, based on, result in, lead to, subjected to. Test: idiomatic-vague (fix) vs conventional scholarly (keep). *Writefull, LetPub, Enago.*
- **R3 · Vague quantifiers/intensifiers → precise/measured.** a lot of→many/numerous, big/huge→substantial/considerable, a bit→slightly, sort of/kind of→somewhat, very/really→(delete or use a precise adjective), good→positive/effective, bad→adverse. *Writefull, GMU, LetPub, York.*
- **R4 · Vague general verbs/nouns → specific.** get→obtain, make→produce, show→demonstrate/indicate, say→state/report; thing/stuff→(the concept), people→participants/individuals. *GMU, LetPub, Writefull.*
- **R5 · Slang, idioms, clichés → eliminate.** No "a drop in the ocean", "run out of steam", "the icing on the cake", "research hotspot"→"popular research topic". *Purdue OWL, LetPub, York, Manchester.*
- **R6 · Open-ended lists → close them.** "X, Y, etc." → "X, Y, and Z" or "such as X and Y" / "including…". *GMU, LetPub.*
- **R7 · Sentence-initial and/but/so → formal connector.** And→Moreover/In addition, But→However, So→Therefore. ⚠️ **CONTESTED** — Fowler, Chicago, and many editors allow initial *but/and*. Mark "register-conservative / venue-dependent", not an absolute error. *Writefull/GMU/LetPub prescribe; Chicago/Fowler dissent.*
- **R8 · 2nd person & rhetorical questions → restructure.** you→one or impersonal; rhetorical question→statement; no exclamation marks. (Genuine research questions are fine.) *GMU, Purdue OWL, Monash.*
- **R9 · Unattended demonstratives → demonstrative + noun.** "This shows…"→"This result shows…". *GMU; Williams' Style; Swales & Feak.*
- **R10 · Overstatement / hype → measured claim.** Drop terrible/awful/amazing/majestic and value-laden labels; shades into Hyland's boosting (below). *LetPub.*

### Scholarly frame (beyond word-swaps: manage stance)
- **Hyling — hedging vs boosting.** Hedge where evidence only suggests; **boosters** (clearly, obviously, it is evident) must be *earned*. Canonical hedges (Manchester "Being cautious"): may/might/could, is likely, "a possible explanation is", "this may be due to". → **Rubric rule: assert facts, hedge mechanisms/causal claims.** Hyland, *Hedging in Scientific Research Articles* https://benjamins.com/catalog/pbns.54 ; "Stance and engagement" (2005) https://journals.sagepub.com/doi/10.1177/1461445605050365 ; Manchester https://www.phrasebank.manchester.ac.uk/using-cautious-language/
- **Hyland — stance & engagement.** Academic prose is not truly impersonal; it projects a *controlled* stance (hedges + boosters + attitude markers + self-mention) and engages readers (we/our, "note that", appeals). Goal = *calibrated* voice: enough to own claims and be readable, without flippancy or unearned boosting.
- **Nominalization — two-sided (Swales & Feak; Helen Sword).** Nominalization is *expected* (packs info, creates given→new cohesion/"flow"). But **over-nominalization = "zombie nouns"** (strings of -tion/-ment/-ity that hide the agent and kill the verb). → **Rubric rule: nominalize for cohesion, not evasion; each sentence keeps a recoverable agent and a real verb.** Swales & Feak, *Academic Writing for Graduate Students* 3e https://press.umich.edu/Books/A/Academic-Writing-for-Graduate-Students-3rd-Edition2 ; Sword, "Zombie Nouns" https://ed.ted.com/lessons/beware-of-nominalizations-aka-zombie-nouns-helen-sword

### Where the line sits: engaging ≠ flippant (the balance clause)
- **Distill, "Research Debt"** — poor exposition is research debt; clarity is "creativity and deep understanding… just as much as novel research", **not** a trade-off against rigor. Mandate: clear, transformed, visual — never dumbed-down. https://distill.pub/2017/research-debt/
- **TMLR Acceptance Criteria** — Criterion 1 explicitly includes "the clarity of the narrative and arguments" and requires any claim–evidence gap be closed. Readability + calibrated claims are *gate conditions*, not polish. https://jmlr.org/tmlr/acceptance-criteria.html
- **Synthesized boundary (cross-source, not one quote):** even readable venues reject slang/idioms (R5), flippant asides, contractions (R1), unearned boosting/hype (R10 + Hyland), and hand-waving (get/thing/a lot, R3–R4). Permitted "engaging" moves: measured self-mention/engagement (Hyland), live verbs over zombie nouns (Sword), worked intuitions + figures (Distill), short declaratives. **The line: voice & readability YES; informality & overclaiming NO.**

### Source index (rubrics)
Manchester Phrasebank https://www.phrasebank.manchester.ac.uk/ · York "Formal language" https://subjectguides.york.ac.uk/academic-language/formal · GMU "Reducing Informality" https://writingcenter.gmu.edu/writing-resources/grammar-style/reducing-informality-in-academic-writing · Purdue OWL "Levels of Formality" https://owl.purdue.edu/owl/general_writing/academic_writing/using_appropriate_language/levels_of_formality.html · LetPub "Avoiding Informal Language in Scientific Manuscripts" https://www.letpub.com/Avoiding-Informal-Language-in-Scientific-Manuscripts · Writefull "Avoiding informal language" https://learn.writefull.com/

> ⚠️ Honesty flags carried from research: the Enago phrasal-verb table came back garbled by the page
> summarizer (e.g. "looked at → discovered") — use the clean York/GMU/LetPub/Writefull pairs above.
> Some GMU "substitution" rows are context-specific example rewrites, not dictionary swaps. Swales &
> Feak specifics confirmed via publisher page + free sample unit, not a full read. "Author-evacuated"
> = Geertz, *Works and Lives* (1988), verified via EAP secondary literature not the primary book.

---

## 3. Tool landscape & the gap this skill fills

**Two clean gaps across every tool and the whole NLP literature:**
1. **"Formal" ≠ academic register.** Formality style transfer (GYAFC) and every commercial tool treat
   *formal* as **standard, polite, contraction-free English** (a "well-written Yahoo Answers post"),
   not scholarly register (hedging calibration, nominalization, impersonal voice, citation integration).
   GYAFC's own analysis: "make formal" = capitalization (46%), paraphrase (47%), punctuation (40%),
   contraction expansion (12%); the formal target sits at mean +0.12 on a −3…+3 scale. **No widely-used
   "general → academic-scholarly register" parallel benchmark exists.**
2. **Nobody ships a *scored register rubric*.** Everything is either on-demand LLM rewrite (commercial)
   or a flat rule/word-list flagger (linters). The closest to encoded academic register is a *checklist*
   (`andrehuang/academic-writing-agents`); official `anthropics/skills` has **no** academic-register skill.

### Commercial (closed): who inline-FLAGS informality vs only REWRITES
- **Inline-flag with examples:** **Trinka.ai** (purpose-built academic; "kind of broad"→"relatively wide"; paid API), **Grammarly** (formality goal + tone detector; "Academic" domain, Premium).
- **Rewrite-only:** Paperpal ("Make Academic"; Editage, scholarly-trained), Writefull ("Academizer"; journal-trained), DeepL Write (`writing_style=academic`; **best public API** `/v2/write/rephrase`), Wordvice AI, InstaText, Jenni AI.
- **Clearest rule+ML hybrid:** ProWritingAid (25 heuristic reports incl. Clichés; public API + open SDKs).
- Takeaway: **no vendor publishes an open rule list or formality lexicon.** Purpose-built-for-academic = Paperpal/Writefull/Trinka/Wordvice; the rest bolt an "academic mode" onto a general tool.

### Open-source linters (rule-based; the word-lists are the reusable asset)
- **proselint** (BSD) https://github.com/amperser/proselint — strong on corporate-speak (synergy, circle back), chatspeak (lol, btw), clichés. **Weak on hedging/weasel** (flags only "very" + 3 phrases).
- **write-good** (MIT) https://github.com/btford/write-good — the canonical **weasel-word list** (many, various, fairly, several, quite) + adverbs, passive, "There is/are" openers.
- **retext** (MIT) https://github.com/retextjs — retext-intensify (weasels+hedges+fillers), retext-simplify (utilize→use), retext-passive.
- **RedPen** (Apache-2.0) https://github.com/redpen-cc/redpen — **best reusable dictionaries**: InvalidWordValidator (contractions + casual speech), WeakExpressionValidator (weasel/intensifier), a dedicated **ContractionValidator**, SuggestExpressionValidator (informal→preferred key/value). `.dat` files, permissive.
- **Vale** (MIT) https://vale.sh — engine + YAML rules; packaged styles proselint/write-good/alex/Microsoft/Google (doc guides, not academic).
- **LanguageTool** (LGPL) https://github.com/languagetool-org/languagetool — the one partial-ML tool; "picky mode" surfaces STYLE/REDUNDANCY (best neural rules Premium-gated).
- **Slopless** (MIT) https://github.com/berelevant-ai/slopless — 50+ textlint rules incl. an explicit **`academic-slop`** family (`academic-boilerplate.json`: "shed light on", "growing body of literature", "pivotal role", "complex interplay", "ever-evolving landscape"). **vale-deslop** (MIT) https://github.com/tjboudreaux/vale-deslop is the Vale port (`academic-boilerplate.yml`, `hedge-stacking.yml`, `formal-transition-density.yml`) — the strongest open "academic + formality" style, **but it targets AI-slop clichés, not register per se.**

### Prompt libraries / skills
- **`andrehuang/academic-writing-agents`** (MIT, ~163★) https://github.com/andrehuang/academic-writing-agents — strongest find. `principles/academic-writing.md` codifies: **B3 colloquial terms**, **B6 calibrated confidence** ("assertive for facts, hedged for causal claims; do not hedge facts or assert mechanisms"), **B8 AI-tell detection** (kill delve/leverage/tapestry, "not X but Y", Moreover chains). **A checklist, not a scored rubric.**
- `ahmetbersoz/chatgpt-prompts-for-academic-writing` (~4.9k★) — one-line "rewrite in academic voice" prompts, no rules.
- `celestialdust/humanize-prose` — opposite direction (de-AI-ify) but minable rules (cut em-dashes/semicolons/furthermore).
- Manchester Phrasebank has **no** repo turning it into an LLM prompt/skill — an unfilled niche.

### Formality style transfer (NLP research — adjacent, reusable for the "de-casualize" sub-problem only)
- **GYAFC** (Rao & Tetreault, NAACL 2018) https://aclanthology.org/N18-1012/ — canonical ~110K informal↔formal Yahoo-Answers corpus (double-gated access). **XFORMAL** multilingual https://aclanthology.org/2021.naacl-main.256/
- **Pavlick & Tetreault 2016** formality ratings, openly re-hosted https://huggingface.co/datasets/osyvokon/pavlick-formality-scores (genres = news/blogs/email/Q&A — **not** academic).
- **Scorer models** (open, HF): `s-nlp/roberta-base-formality-ranker` (ROC-AUC 0.978), `s-nlp/deberta-large-formality-ranker` — de-facto automatic "style strength" signal. https://github.com/s-nlp/formality
- SOTA method: Lai et al. ACL 2021 "Thank you BART!" https://aclanthology.org/2021.acl-short.62/ · Survey: Jin et al. 2022 https://aclanthology.org/2022.cl-1.6/

### Reusable open assets to lift (all permissive)
RedPen contraction/weak-expression `.dat` (Apache) · write-good weasels (MIT) · proselint corporate/chatspeak (BSD) · Slopless `academic-boilerplate.json` + vale-deslop (MIT) · Manchester Phrasebank (positive exemplars) · `s-nlp` formality-ranker (automatic score signal).

> ⚠️ Unverified (do not treat as fact): several vendor APIs/pricing (Grammarly/Wordvice/InstaText/Jenni/
> Paperpal public APIs; exact pricing for ProWritingAid/Writefull/Trinka); ProWritingAid formality-slider
> and Trinka discrete-slider claims; contents of `abilzerian/LLM-Prompt-Library`, `Imbad0202/academic-
> research-skills`, `joshzyj/open-scholar-skill`; author list of arXiv 2306.00539.

---

## 4. What THIS skill does differently (positioning)

1. **Targets true academic register, not generic formality** — the whole field conflates the two.
   Encode scholarly conventions: calibrated hedging (assert facts / hedge mechanisms), nominalization
   balance, impersonal-where-appropriate voice, citation integration.
2. **Is a scored rubric** (confirmed gap) — not an on-demand rewrite, not a flat word-list.
3. **Balances the two poles** — de-informalizing must not push prose into AI-slop (§1 intersection list
   is the guardrail). This is the insight no existing tool encodes.
4. **Mirrors `korean-humanizer`** (S1/S2/S3 severity, iron laws, catalog, quality grade) and **pairs with
   `prose-readability`** (measure first, fix by moving) — the English scholarly-register sibling.

### Proposed severity mapping (draft — finalized in SKILL.md)
- **S1 (decisive):** contractions in body (R1), slang/idioms (R5), "we are gods"-style flippancy/hype
  (R10), chatbot residue, unearned boosters, vague attribution ("studies show" w/o cite).
- **S2 (strong, fix if repeated):** vague quantifiers/verbs (R3/R4), phrasal-verb idioms (R2, non-scholarly),
  "folk/obvious suspect"-type informal nouns, open lists (R6), zombie-noun pileups, hedge clusters, tricolons.
- **S3 (weak, only in a pile):** sentence-initial and/but (R7 — contested), single em-dash, one punchy
  fragment, "a reader will note" (standard in threats-to-validity; keep unless piled).

### Do-NOT (keep — false positives)
Established scholarly phrasals (carry out, consists of, based on); genuine research questions;
"A reader/skeptic could…" framing in threats-to-validity; measured self-mention (we/our); technical
term precision; domain-standard abbreviations. Over-formalizing these = pushing A→B.
