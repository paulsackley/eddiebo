#!/usr/bin/env python3
"""Turn Whisper segments into readable transcripts.
Usage: python3 -I format_transcripts.py <transcripts_dir> <site_dir>
Writes <site_dir>/_notes/transcript_wfmu_part{1,2}.md (for proofreading, with timestamps)
and transcripts.json (paragraphs for the web page) in <transcripts_dir>."""
import json, os, re, sys

TD, SITE = sys.argv[1], sys.argv[2]

# Obvious mis-hearings of names and terms (checked against the rest of the site / well-known facts)
FIXES = [
    (r"\bO\.O\.", "Oh-Oh"), (r"\bEddie Bowe\b", "Eddie Bo"), (r"\bChris Canner\b", "Chris Kenner"),
    (r"\bRick record label\b", "Ric record label"), (r"\bPaul Gaten\b", "Paul Gayten"),
    (r"\bMack Rebenack\b", "Mac Rebennack"), (r"\bAlan Toussaint\b", "Allen Toussaint"),
    (r"\bthe dew drop was in\b", "the Dew Drop Inn"), (r"\bJoe Banashek\b", "Joe Banashak"),
    (r"\bShelly Pope\b", "Shelley Pope"), (r"\b7B record label\b", "Seven B record label"),
    (r"\bWWZ\b", "WWOZ"), (r"\bOkie-dokie\b", "Okey Dokey"), (r"\bErnie Cato\b", "Ernie K-Doe"),
    (r"\b8-ball blues and 12-ball blues\b", "8-bar blues and 12-bar blues"), (r"\bcoofy\b", "kufi"),
    (r"\bOn a 191, WFMU\b", "On 91.1, WFMU"), (r"\bGarageBand\b", "garage band"),
    (r"\bJohnny Vincents\b", "Johnny Vincent"), (r"\bBarefooting\b", "Barefootin'"),
    (r"\bthe Junker\b", "the Junker"), (r"\bSlipping and Sliding\b", "Slippin' and Slidin'"),
    (r"\bthe black pope\b", "the Black Pope"), (r"\bPass the Hatchet\b", "Pass the Hatchet"),
]

# Song lyrics are replaced with a description of the music; spoken parts are kept.
PARTS = {
    1: dict(file="2008-06_wfmu_fools_paradise_2006-03-25_01.json",
            title="Eddie Bo interviewed by Rex Doane, Fool's Paradise, WFMU, March 25, 2006 (part 1)",
            insert_before={8: "[Music: two Eddie Bo records]",
                           132: "[Music: “Baby” by Little Bo (Eddie Bo), Ace, 1955]"},
            replace={(170, 196): "[Music: “Oh-Oh,” “Too Much of a Good Thing” and “Hey Bo” by Eddie Bo]"}),
    2: dict(file="2008-07_wfmu_fools_paradise_2006-03-25_02.json",
            title="Eddie Bo interviewed by Rex Doane, Fool's Paradise, WFMU, March 25, 2006 (part 2)",
            insert_before={81: "[Archival WBOK radio spot, early 1960s:]"},
            insert_after={91: "[End of radio spot]"},
            replace={(122, 143): "[Music: “Check Mr. Popeye,” both sides, by Eddie Bo]",
                     (255, 255): "[Music: “Pass the Hatchet” by Roger & The Gypsies and “I’m Wise” by Eddie Bo]"},
            append="[Music: “Slippin’ and Slidin’” by the Citations]"),
}

def fix(t):
    for a, b in FIXES:
        t = re.sub(a, b, t)
    return t

def mmss(s):
    return "%d:%02d" % (int(s) // 60, int(s) % 60)

out = {}
changes_seen = set()
for n, cfg in PARTS.items():
    segs = json.load(open(os.path.join(TD, cfg["file"])))
    items = []  # (start_seconds, text, is_marker, end_seconds)
    skip_until = -1
    for i, s in enumerate(segs):
        if i in cfg.get("insert_before", {}):
            items.append((segs[i-1]["end"] if i else 0, cfg["insert_before"][i], True, s["start"]))
        rep = [(a, b, txt) for (a, b), txt in cfg.get("replace", {}).items() if a == i]
        if rep:
            items.append((s["start"], rep[0][2], True, segs[rep[0][1]]["end"]))
            skip_until = rep[0][1]
        if i <= skip_until:
            continue
        t = s["text"].strip()
        ft = fix(t)
        if ft != t:
            for a, b in FIXES:
                if re.search(a, t):
                    changes_seen.add(b)
        items.append((s["start"], ft, False, s["end"]))
        if i in cfg.get("insert_after", {}):
            items.append((s["end"], cfg["insert_after"][i], True, s["end"]))
    if cfg.get("append"):
        items.append((segs[-1]["end"], cfg["append"], True, segs[-1]["end"]))

    # paragraphs: break at markers, and at pauses of 1.5s+ after a sentence end
    paras, cur, cur_start, prev_end = [], [], None, None
    ends = {i: s["end"] for i, s in enumerate(segs)}
    for k, (start, text, marker, end) in enumerate(items):
        if marker:
            if cur:
                paras.append((cur_start, " ".join(cur))); cur = []
            paras.append((start, text)); prev_end = None
            continue
        if cur and re.search(r"[.?!]$", cur[-1]) and ((prev_end is not None and start - prev_end >= 0.8) or len(" ".join(cur).split()) >= 70):
            paras.append((cur_start, " ".join(cur))); cur = []
        if not cur:
            cur_start = start
        cur.append(text)
        # approximate end of this segment
        prev_end = end
    if cur:
        paras.append((cur_start, " ".join(cur)))
    out[n] = {"title": cfg["title"], "paras": [p for _, p in paras]}

    md = ["# " + cfg["title"], "",
          "Automatic transcript (Whisper), for proofreading. Times are minutes:seconds into the recording.",
          "Speakers are not labeled. Song lyrics have been replaced with [Music: ...] notes.", ""]
    for start, p in paras:
        md += ["**[%s]** %s" % (mmss(start), p), ""]
    open(os.path.join(SITE, "_notes", "transcript_wfmu_part%d.md" % n), "w").write("\n".join(md))

json.dump(out, open(os.path.join(TD, "transcripts.json"), "w"), indent=1, ensure_ascii=False)
for n in out:
    print("part", n, len(out[n]["paras"]), "paragraphs,", sum(len(p.split()) for p in out[n]["paras"]), "words")
print("corrections applied:", sorted(changes_seen))
