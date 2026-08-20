"""register_scan.py — measure academic-register violations before editing (don't eyeball).

Rule-based, high-precision trigger scan for the academic-register skill. Reports, per file and
by severity, the concrete phrases that read as (A) too informal or (B) AI-written/inflated, plus
the both-pole "AI-slop" intersection (em-dash density, buzzwords, tricolons, filler). Pairs with
prose-readability's density.py (which measures em-dash/sentence length); this one names the words.

Usage:
    python3 register_scan.py FILE [FILE ...]        # .tex / .md / .txt
    python3 register_scan.py --raw FILE             # skip LaTeX/markdown stripping
    python3 register_scan.py --demo                 # self-check

Output is a signal, not a verdict: every hit is a CANDIDATE. Humans use these words too (esp. in
quotations, threats-to-validity framing, and established scholarly phrasals). Read each in context;
the skill's Do-NOT list says what to keep. High counts = look; zero = probably fine.

RECALL LIMIT (read this): the scan is high-precision but LOW-RECALL on open-ended dramatic voice
and idiom (R5/R10) — it cannot lexicon "we are gods", "the reviewer's reflex", "on top throughout".
Dogfooding on a real paper, it caught only 1 of 5 such tells. **A clean scan does NOT mean clean
register.** The scan finds the lexicon-able tells (contractions, buzzwords, vague words, boosters);
the human R5/R10 detect pass finds the creative ones. Always run both.
"""
import re
import sys

# ---- trigger lexicons (kept tight for precision; extend in references/register-catalog.md) ----
S1 = {  # decisive: one hit usually warrants a fix
    "contraction": r"\b(can|do|does|did|is|are|was|were|has|have|had|would|could|should|will|"
                   r"won|isn|aren|wasn|weren|hasn|haven|didn|doesn|don|wouldn|couldn|shouldn)"
                   r"'(t|s|re|ve|ll|d|m)\b|\bit's\b|\bthey're\b|\bwe're\b|\bwe've\b|\bwe'll\b",
    "vague_attribution": r"\b(studies show|research shows|experts say|it is well known|"
                         r"scientists believe|many believe|it is widely known)\b",
    "flippant_booster": r"\b(clearly|obviously|evidently|undoubtedly|needless to say|"
                        r"of course|it is evident that|without a doubt)\b",
    "hype": r"\b(groundbreaking|revolutionary|cutting-edge|state-of-the-art breakthrough|"
            r"game-chang\w+|unprecedented|remarkable(ly)?|stunning(ly)?)\b",
    "chatbot_residue": r"\b(as an ai language model|in this (article|section) we will explore|"
                       r"it is worth mentioning that|let's dive in|in today's world)\b",
}
S2 = {  # strong: fix when repeated
    "vague_quantifier": r"\b(a lot of|lots of|tons of|a bit|a little bit|sort of|kind of|"
                        r"plenty of|a couple of)\b|\b(big|huge)\b",
    "vague_word": r"\b(get|gets|got|getting|thing|things|stuff|nice|okay|ok)\b",
    "empty_intensifier": r"\b(very|really|quite|pretty|somewhat rather|so much|extremely)\b",
    "phrasal_idiom": r"\b(look at|go up|go down|cut down|find out|come up with|figure out|"
                     r"deal with|bring about|point out|carry over)\b",
    "open_list": r"\b(etc\.?|and so on|and so forth|among others)\b",
    "hedge_cluster": r"\b(may|might|could|possibly|perhaps|it (seems|appears)|arguably|"
                     r"to some extent|in a sense)\b",
    # non-exhaustive: common dramatic/idiom phrases. Open-ended by nature -- the human R5/R10
    # pass is the real net; these are just the frequent ones dogfooding surfaced.
    "dramatic_idiom": r"\b(on top throughout|earns? its keep|no reason to (win|expect)|"
                      r"at the end of the day|the name of the game|bread and butter|"
                      r"a far cry|hand in hand|the elephant in the room|low-hanging fruit|"
                      r"a double-edged sword|drags? in|cannot be gamed|when it comes to|"
                      r"a whole new|game[- ]chang\w+)\b",
}
SLOP = {  # both-pole AI-tell intersection (reads as informal AND AI-written)
    "ai_buzzword": r"\b(delv\w+|underscore\w*|showcas\w+|tapestr\w+|pivotal|intricat\w+|"
                   r"seamless\w*|multifacet\w+|realm|boasts?|garner\w*|myriad|leverag\w+|"
                   r"robust(ly)?|profound\w*|vibrant|nuanced|holistic)\b",
    "slop_phrase": r"\b(not only\b.{0,40}\bbut also|it is (worth|important) (noting|to note)|"
                   r"plays? a (vital|crucial|pivotal|key|significant) role|a testament to|"
                   r"ever-(evolving|changing)|shed(s|ding)? light on|in the realm of|"
                   r"navigat\w+ the (complex|landscape)|at the intersection of)\b",
    "promotional_verb": r"\b(revolutioniz\w+|transform\w+ the|empower\w+|unlock\w+|"
                        r"harness\w+|elevat\w+|foster\w+ a)\b",
}
# structural (counted as density, reported separately)
EMDASH = r"---|—"
TRICOLON = r"\b\w+, \w+,? and \w+\b"           # candidate rule-of-three (over-counts real lists)


def strip_markup(text):
    """Best-effort LaTeX/markdown removal so counts reflect prose, not commands/keys."""
    text = re.sub(r"(?<!\\)%.*", "", text)                       # LaTeX line comments
    for cmd in ("citep", "citet", "cite", "citealp", "ref", "eqref", "label", "input",
                "includegraphics", "num\\w*", "cref", "autoref"):
        text = re.sub(r"\\" + cmd + r"\*?(\[[^\]]*\])?\{[^}]*\}", " ", text)   # drop cmd+arg
    text = re.sub(r"\$[^$]*\$", " ", text)                       # inline math
    text = re.sub(r"\\[a-zA-Z]+\*?", " ", text)                 # remaining \commands
    text = re.sub(r"[{}\\]", " ", text)                          # stray braces/backslashes
    text = re.sub(r"`{1,3}|\*{1,2}|_{1,2}|#+", " ", text)       # markdown emphasis/headers
    return text


def scan(text):
    words = max(1, len(re.findall(r"\b\w+\b", text)))
    out = {"words": words, "groups": {}, "structural": {}}
    for tier_name, tier in (("S1", S1), ("S2", S2), ("SLOP", SLOP)):
        for cat, pat in tier.items():
            hits = re.findall(pat, text, flags=re.IGNORECASE)
            n = len(hits)
            if n:
                out["groups"][f"{tier_name}:{cat}"] = n
    em = len(re.findall(EMDASH, text))
    tri = len(re.findall(TRICOLON, text))
    out["structural"] = {"em_dash": em, "em_per_1k": round(1000 * em / words, 1),
                         "tricolon_candidates": tri}
    return out


def examples(text, limit=3):
    """Return a few matched snippets per category so the user sees what to fix."""
    found = {}
    for tier in (S1, S2, SLOP):
        for cat, pat in tier.items():
            ms = [m.group(0) for m in re.finditer(pat, text, flags=re.IGNORECASE)][:limit]
            if ms:
                found[cat] = ms
    return found


def report(path, raw=False):
    text = open(path, encoding="utf-8", errors="replace").read()
    if not raw:
        text = strip_markup(text)
    r = scan(text)
    print(f"\n== {path}  ({r['words']} words) ==")
    st = r["structural"]
    print(f"   em-dash: {st['em_dash']} ({st['em_per_1k']}/1k)   "
          f"tricolon candidates: {st['tricolon_candidates']}")
    if not r["groups"]:
        print("   no trigger words matched.")
    else:
        for k in sorted(r["groups"], key=lambda k: (-r["groups"][k], k)):
            print(f"   {k:<28} {r['groups'][k]}")
    ex = examples(text)
    if ex:
        print("   e.g. " + " | ".join(f"{c}: {', '.join(v)}" for c, v in list(ex.items())[:6]))
    return r


def _demo():
    bad = ("We are gods here: it's clearly a groundbreaking result. Studies show a lot of "
           "robust, nuanced, and multifaceted insights --- not only novel but also pivotal. "
           "We look at the data and figure out the thing, etc.")
    r = scan(bad)
    assert r["groups"].get("S1:contraction"), "should catch it's"
    assert r["groups"].get("S1:flippant_booster"), "should catch clearly"
    assert r["groups"].get("SLOP:ai_buzzword", 0) >= 3, "should catch robust/nuanced/multifaceted/pivotal"
    assert r["structural"]["em_dash"] == 1, "should count one em-dash"
    assert r["groups"].get("S2:vague_word"), "should catch thing/figure out"
    good = "We evaluate the estimator on held-out tables and report the mean rank."
    assert not scan(good)["groups"], f"clean prose should not trigger: {scan(good)['groups']}"
    print("demo OK:", {k: v for k, v in r["groups"].items()})


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args or args[0] == "--demo":
        _demo() if args[:1] == ["--demo"] or not args else None
        if not args:
            print(__doc__)
        sys.exit(0)
    raw = "--raw" in args
    for p in [a for a in args if not a.startswith("--")]:
        report(p, raw=raw)
