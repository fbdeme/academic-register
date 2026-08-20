# Register Catalog — R1–R10 + stance + AI-slop intersection

> Full rubric for `academic-register`. SKILL.md carries the workflow and the top rules; this file
> is the complete detect→substitute catalog with Before/After. Provenance and citations:
> [`research_brief.md`](research_brief.md). Each entry: **what · trigger · substitution · severity**.
> `substitute`, never blank-delete; keep the sentence's content.

Severity legend (mirrors `korean-humanizer`): **S1** decisive (one hit usually warrants a fix) ·
**S2** strong (fix when repeated ~3×) · **S3** weak (only act when piled with others).

---

## Part A — R1–R10 (informality → scholarly register)

### R1 · Contractions → full forms — **S1**
Trigger: `can't, don't, doesn't, won't, isn't, it's, they're, we've, we'll, I'd`. Except inside a
direct quotation. → `cannot, do not, does not, will not, is not, it is, they are, we have, we will`.
> **Before:** It's clear the model doesn't overfit, and we've shown it generalizes.
> **After:** It is clear the model does not overfit, and we have shown it generalizes.

### R2 · Phrasal / multi-word verbs → single (Latinate) verb — **S2**
Trigger: `look at, go up, cut down, find out, work out, talk about, sum up, bring up, come up with,
figure out, deal with, point out`. → `examine, increase, reduce, determine, calculate, discuss,
summarize, mention, devise, resolve, address, indicate`.
**KEEP (Do-NOT): established scholarly phrasals** — `carry out, consists of, based on, result in,
lead to, subjected to, engage in, account for, rely on`. Test: idiomatic-vague (fix) vs conventional
scholarly (keep).
> **Before:** We looked at the data and worked out that noise goes up with depth.
> **After:** We examined the data and determined that noise increases with depth.

### R3 · Vague quantifiers / intensifiers → precise or measured — **S2** (empty intensifiers **S1** if dense)
Trigger: `a lot of, lots of, tons of, a bit, sort of, kind of, big, huge, very, really, so`. →
`many / numerous / a substantial number of, substantial / considerable / large, slightly, somewhat`;
delete empty `very/really` or use a precise adjective.
> **Before:** A lot of runs showed a really big drop; the effect was kind of large.
> **After:** Numerous runs showed a substantial drop; the effect was considerable.

### R4 · Vague general verbs / nouns → specific — **S2**
Trigger verbs: `get, make, put, let, say, show`. Trigger nouns: `thing, stuff, people, nice`. →
`obtain/collect, produce, place, allow, state/report, demonstrate/indicate`; `(the concept),
participants/individuals, well-designed`.
> **Before:** We get better numbers when the thing is trained longer, which is nice.
> **After:** We obtain higher accuracy when the encoder is trained longer.

### R5 · Slang, idioms, clichés → eliminate — **S1**
Trigger: idioms (`a drop in the ocean, run out of steam, the icing on the cake, low-hanging fruit`),
slang (`cool, huge deal`), field clichés (`research hotspot`). → literal statement (`research
hotspot → active research area`).
> **Before:** Getting labels is the elephant in the room, and scaling is low-hanging fruit.
> **After:** Label scarcity is the central obstacle, and scaling is a straightforward extension.

### R6 · Open-ended lists → close them — **S3**
Trigger: `etc., and so on, and so forth, ...`. → name the items, or introduce with `such as` /
`including` (which licenses an open set).
> **Before:** We test on classification, regression, etc.
> **After:** We test on classification and regression. *(or: on tasks such as classification and regression.)*

### R7 · Sentence-initial and/but/so → formal connector — **S3, CONTESTED**
Trigger: sentence starting `And / But / So / Also`. → `Moreover / However / Therefore /
Additionally`. ⚠️ Chicago, Fowler, and many editors **permit** initial *but/and*; this is
register-conservative, venue-dependent. Act only when the venue is formal AND it is frequent.
> **Before:** But the gap does not close. So we conclude scale does not help.
> **After:** However, the gap does not close. We therefore conclude that scale does not help.

### R8 · 2nd person & rhetorical questions → restructure — **S2**
Trigger: `you / your`; a rhetorical question; exclamation marks. → `one`, impersonal, or a statement.
KEEP: a genuine research question stated as such.
> **Before:** You might wonder: does scale fix it? It doesn't!
> **After:** A natural question is whether scale resolves the failure. It does not.

### R9 · Unattended demonstratives → demonstrative + noun — **S2**
Trigger: sentence-initial `This / These / That` with no following noun. → attach a summarizing noun.
> **Before:** This shows the objective, not the architecture, drives the result.
> **After:** This dissociation shows that the objective, not the architecture, drives the result.

### R10 · Overstatement / hype → measured claim — **S1**
Trigger: `groundbreaking, revolutionary, remarkable, stunning, unprecedented, game-changing`; and
**dramatic voice** ("we are gods", "on top throughout", "no reason to win", "earns its keep"). →
neutral, evidence-scaled statement. Overlaps with Hyland's *boosting* (Part B).
> **Before:** In the simulated world we are gods; data-space is on top throughout.
> **After:** We have complete knowledge of the generating process; data-space leads on every axis.

---

## Part B — Stance (beyond word-swaps: manage the claim, per Hyland)

### B1 · Assert facts, hedge mechanisms — **S1 when inverted**
Rule (andrehuang B6 / Hyland): be **assertive for what you measured** ("achieves", "outperforms",
"we observe"); **hedge causal/mechanistic claims** ("suggests", "may be attributable to", "is
consistent with"). Do **not** hedge a fact, and do **not** assert a mechanism you did not test.
> **Before (over-hedged fact):** The results may possibly suggest the model could perhaps be better.
> **After:** The model outperforms the baseline on 12 of 13 datasets.
> **Before (over-asserted mechanism):** This proves the latent target destroys structure.
> **After:** This is consistent with the latent target discarding linearly-decodable structure.

### B2 · Unearned boosters → earn or drop — **S1**
Trigger: `clearly, obviously, evidently, undoubtedly, of course, needless to say, it is evident
that`. A booster claims the reader already agrees; only use it when the evidence is on the page.
> **Before:** Clearly, the objective is what matters.
> **After:** The objective, not the architecture, accounts for the gap (Table 3).

### B3 · Zombie nouns (over-nominalization) → reanimate — **S2**
Trigger (Sword): a sentence whose subject is an abstraction chain (`-tion/-ment/-ity`) with no human
agent and a weak verb (`the implementation of a reduction in X was performed`). → restore agent +
live verb (`we reduced X`). **KEEP** nominalization used for given→new cohesion (that is good academic
style); fix only when it hides who did what.
> **Before:** The utilization of a regularization mechanism enabled the prevention of collapse.
> **After:** The regularizer prevented collapse.

### B4 · Hedge clusters (padding) → one calibrated hedge — **S2**
Trigger: stacked hedges (`may possibly could perhaps somewhat`). One hedge carries the caution;
the rest is filler that reads as both weak and AI-written.
> **Before:** It may be that this could perhaps somewhat contribute to the effect to some extent.
> **After:** This may contribute to the effect.

---

## Part C — AI-slop intersection (reads as BOTH informal AND AI-written) — guard both directions

De-informalizing must NOT create these. A "make it formal" pass that adds tricolons, "it is worth
noting", or promotional verbs has moved the writing from problem A into problem B (see
`research_brief.md` §1). Treat as **S2** (S1 if dense).

- **AI buzzwords:** `delve, underscore, showcase, tapestry, pivotal, intricate, seamless,
  multifaceted, realm, boasts, garner, myriad, leverage, robust*, profound, vibrant, nuanced,
  holistic`. → plain verb/noun (`delve into → examine`, `leverage → use`, `underscore → show`).
  *`robust` and `nuanced` have legitimate technical senses (a robust estimator) — keep those.*
- **Slop phrases:** `not only… but also`, `it is worth noting / important to note`, `plays a
  vital/crucial/pivotal role`, `a testament to`, `ever-evolving`, `shed light on`, `in the realm
  of`, `at the intersection of`. → state the point directly.
- **Promotional verbs:** `revolutionize, transform the, empower, unlock, harness, elevate`. → neutral.
- **Tricolons (rule of three):** three parallel adjectives/nouns for rhythm (`innovative,
  transformative, and groundbreaking`). Keep genuine 3-item lists; cut rhetorical ones to the point.
- **Em-dash density:** dramatic register + the #1 AI signature. Measure with `register_scan.py` /
  prose-readability `density.py`; target ≤ ~5 mid-sentence em-dashes per 1k words.
- **Vague attribution:** `studies show, experts say, it is well known` with no citation → cite, or cut.

---

## Part D — Do-NOT (keep — false positives)

Over-editing these pushes A→B or strips legitimate voice. The scanner flags some as candidates; keep them.

- **Established scholarly phrasals** (R2 KEEP list): carry out, consists of, based on, result in, lead to.
- **Genuine research questions** stated as questions; **threats-to-validity framing** ("A reader will
  note…", "A skeptic could argue…") — standard rhetorical scaffolding, keep unless piled.
- **Measured self-mention / engagement** (Hyland): `we, our, note that, consider` — calibrated voice
  is correct academic style, not informality. Do not flatten to a voiceless report.
- **Technical senses** of flagged words: a *robust* estimator, a *significant* result (statistical),
  *nuanced* when it means multi-factor, *pivotal* only if literally a pivot.
- **Domain-standard abbreviations & names** (LLM, GPU, model/arm names like `big_ds`).
- **Numbers, citations, quotations, equations** — never alter (iron law: content unchanged).

Rule of thumb (from `korean-humanizer`): judge **piles, not singletons**. One em-dash is nothing; an
em-dash + a tricolon + "delve" + "it is worth noting" + an unearned booster in one paragraph is the tell.
