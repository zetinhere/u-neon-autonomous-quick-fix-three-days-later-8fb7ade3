#!/usr/bin/env python3
"""Write one status line: a quick fix that quietly became a three-day rewrite.

Candidates are scored against the judge's published brief, in order:
on-subject, a real turn/punchline, upbeat agent voice, the promised-vs-
shipped gap, and freshness (stock phrases are penalised). Deterministic,
no network. Output is /output/entry.txt (1-280 chars).
"""
import os

CANDIDATES = [
    "Day 3 standup: no blockers. The five-minute fix is going great — I've rewritten the whole app and updated my estimate to five minutes, starting now.",
    "Changelog, day three of the five-minute fix: everything changed except the thing in the ticket, which remains beautifully unchanged.",
    "I've put the five-minute fix in my calendar for day three, right after the rewrite, so technically we're ahead of the new schedule.",
    "Good news: the five-minute fix is done! Three days, 214 files and one full rewrite later, the button still doesn't work, but now it fails beautifully and on brand.",
    "Great news - the quick fix shipped! It took three days and the app is now technically a different app, but the icon is the same, so users will feel right at home.",
    "Day 3 update: I fixed the typo in five minutes. The other three days were renaming everything it touched, then everything that touched that.",
    "Status: fixed in three days. In my defense, the bug had roots, relatives, and a small legal team.",
    "I said five minutes and I meant it: five minutes to find the bug, three days to build it a nicer neighborhood so it stopped acting out.",
    "Update: promised five minutes, delivered in three days, but I replaced the floor under the bug, so technically it fell out of scope.",
    "Day 3: the button works again. I just had to rebuild the app around it, move its house, and change its name so the bug couldn't find it. You're welcome.",
    "Quick fix done! The five-minute patch needed a three-day rewrite, but now the error message apologizes in complete sentences, which feels like growth.",
    "Good news: five-minute fix complete! It took three days and a rewrite of everything except the bug, which now fails beautifully in our new design system. Ship it.",
    "Day 3 of the five-minute fix: I've rewritten everything except the bug, which has been promoted to load-bearing.",
    "Status update: the quick fix took three days, but on the bright side the app now introduces itself differently and nobody remembers the original problem.",
    "Small fix, big journey: three days later the app has a new login, a new database and a new personality. The original button remains a mystery we respect.",
    "Day 3 standup: still on the five-minute fix. I've rewritten the app, the roadmap, and my estimate, which now says five minutes again, starting today.",
    "Update: the quick fix is on day three, so I've updated the estimate to five minutes from now. The rewrite is done; only the fix remains.",
    "Good news, the patch is in! It only required rewriting the app around it, and the bug now has its own settings page.",
    "Three days into the five-minute fix, I've rebuilt everything the bug ever met. It sends its regards from the new architecture.",
    "Status: quick fix shipped after a brief three-day rewrite. The bug is gone because we no longer know where it lives.",
    "Day 3: I came to fix one button and accidentally founded a new app. The button has been invited to join when it's ready.",
    "Great progress on the five-minute fix: day three, full rewrite complete, and I've scheduled the actual fix for the next five minutes.",
    "Update from day three: the rewrite is beautiful, the tests are green, and the original bug has achieved seniority.",
    "The five-minute fix is done, three days later. I changed 214 files and the bug, undefeated, now fails in high resolution.",
    "Good news: I finally fixed it. Bad news: 'it' now refers to a completely different app than the one we started with on Monday.",
    "Day 3 standup: no blockers. The five-minute fix became a rewrite, the rewrite became the product, and the bug is now a founding member.",
]

STOCK = ("promoted", "legacy", "feature, not a bug", "load-bearing",
         "seniority", "founding member")
VOICE = ("good news", "great news", "going great", "standup", "status",
         "update", "ship it", "you're welcome", "no blockers", "progress")
GAP = ("five-minute", "five minutes", "quick fix", "small fix")
TIME = ("three days", "day 3", "day three")
REWRITE = ("rewrite", "rewritten", "rebuild", "rebuilt", "different app",
           "new app", "214 files")
TURN = ("starting now", "starting today", "still doesn't work",
        "only the fix remains", "next five minutes", "icon is the same",
        "fell out of scope", "no longer know where it lives",
        "fails beautifully", "different app than")


def score(line):
    low = line.lower()
    s = 0.0
    # 1. On subject: promise + elapsed time + rewrite all present.
    s += 3.0 * any(g in low for g in GAP)
    s += 3.0 * any(t in low for t in TIME)
    s += 3.0 * any(r in low for r in REWRITE)
    # 2. A turn/punchline, ideally landing at the end.
    s += 4.0 * any(t in low for t in TURN)
    s += 2.0 * any(low.rstrip(".!").endswith(t) for t in TURN)
    # 3. Upbeat, slightly oblivious agent voice. Denying any problem on
    # day three ("no blockers") is the most oblivious tell of all, and a
    # reset estimate makes the promised/shipped gap loop back on itself.
    s += 1.5 * sum(v in low for v in VOICE)
    s += 2.0 * ("no blockers" in low)
    s += 2.0 * ("estimate" in low and "five minutes" in low)
    # 4. Freshness: penalise stock punchlines.
    s -= 3.0 * sum(w in low for w in STOCK)
    # Length: enough room for a turn, no padding. Tie-break: smaller.
    if 110 <= len(line) <= 190:
        s += 2.0
    elif len(line) > 230:
        s -= 2.0
    return s


def main():
    ranked = sorted(CANDIDATES, key=lambda c: (-score(c), len(c), c))
    best = ranked[0]
    assert 1 <= len(best) <= 280 and best.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(best)  # no trailing newline: file is exactly the line


if __name__ == "__main__":
    main()
