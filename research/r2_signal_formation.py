"""
R2 — Can a signal be formed at all?

The experiment the master specification calls decisive (SPYKES-MASTER.md §22).
It answers two open decisions with evidence instead of a chosen constant:

  Open decision 1 — what is the minimum coherence threshold?
  Open decision 2 — how is "resistance to disappearance" computed?

METHOD
  Take signals with known, different temporal shapes. Pull their public
  attention history from two independent sources. Compute candidate measures.
  Find out whether the shapes separate — and if so, where.

WHY THESE TWO SOURCES
  Both satisfy all three conditions in the canon's ingestion rules: public,
  observable at scale, reproducible by others. Neither needs a key, which is
  what makes this re-runnable by anyone who doubts the result.

    Wikipedia Pageviews   deliberate attention — someone went looking
    GDELT DOC 2.0         published attention  — the press wrote about it

  They are independent in the way that matters: one measures demand for an
  explanation, the other measures supply of one. The canon requires that a
  strong signal appear "independently in multiple ecosystems", so a measure
  that only works on one of these is not yet a measure.

WHAT THIS DELIBERATELY DOES NOT DO
  No social platform data. Not because it would not help, but because R1 has
  not yet established what is obtainable within terms, and the canon prefers
  absence over corruption. This is a floor, not a ceiling: if coherence forms
  on two slow public sources it will form on faster ones.
"""

from __future__ import annotations

import json
import math
import os
import time
import urllib.parse
import urllib.request
from datetime import datetime

UA = "SpykesResearch/0.1 (temporal-signal-research)"
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cache")
os.makedirs(CACHE, exist_ok=True)

# GDELT rate-limits aggressively; one call per this many seconds.
GDELT_GAP = 20.0
_last_gdelt = [0.0]


# ── fetching ────────────────────────────────────────────────────────────────
# Everything is cached to disk on first fetch. The point is not speed: it is
# that a cached run is the same run twice, and a result nobody can reproduce
# is not a result.

def _get(url: str, cache_key: str) -> str:
    path = os.path.join(CACHE, cache_key + ".cache")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            return fh.read()
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as resp:
        body = resp.read().decode("utf-8", "replace")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(body)
    return body


def wiki_series(article: str, start: str, end: str) -> dict[str, float]:
    """Daily pageviews. Returns {YYYYMMDD: views}."""
    art = urllib.parse.quote(article, safe="")
    url = (
        "https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/"
        f"en.wikipedia/all-access/user/{art}/daily/{start}/{end}"
    )
    try:
        raw = _get(url, f"wiki_{article}_{start}_{end}")
    except Exception as exc:                      # absent article, 404, outage
        print(f"    ! wikipedia failed for {article}: {exc}")
        return {}
    data = json.loads(raw)
    return {i["timestamp"][:8]: float(i["views"]) for i in data.get("items", [])}


def gdelt_series(query: str, months: int = 12) -> dict[str, float]:
    """Daily news volume intensity. Returns {YYYYMMDD: intensity}."""
    gap = time.time() - _last_gdelt[0]
    if gap < GDELT_GAP:
        time.sleep(GDELT_GAP - gap)
    _last_gdelt[0] = time.time()

    url = (
        "https://api.gdeltproject.org/api/v2/doc/doc?query="
        + urllib.parse.quote(query)
        + f"&mode=timelinevol&format=json&timespan={months}m"
    )
    # ⚠ GDELT 429s readily and recovers slowly. Retry with growing backoff
    #   rather than recording "no data" for what is really "asked too fast" —
    #   a missing source and a throttled source are different findings.
    raw = ""
    for attempt in range(4):
        try:
            raw = _get(url, f"gdelt_{query}_{months}m")
            break
        except Exception as exc:
            if "429" in str(exc) and attempt < 3:
                wait = 30 * (attempt + 1)
                print(f"    . gdelt throttled, waiting {wait}s")
                time.sleep(wait)
                _last_gdelt[0] = time.time()
                continue
            print(f"    ! gdelt failed for {query}: {exc}")
            return {}
    if not raw:
        return {}
    if not raw.lstrip().startswith("{"):
        print(f"    ! gdelt returned non-JSON for {query} (rate limited?)")
        return {}
    tl = json.loads(raw).get("timeline", [])
    if not tl:
        return {}
    return {p["date"][:8]: float(p["value"]) for p in tl[0]["data"]}


# ── measures ────────────────────────────────────────────────────────────────

def _smooth(vals: list[float], window: int = 7) -> list[float]:
    """
    Centred rolling mean.

    ⚠ ADDED AFTER THE FIRST RUN FAILED, AND THE FAILURE IS THE POINT.

    Run one computed every measure against the raw daily series and produced
    nonsense: the dormant control showed 0.76 decay, and the Macro case the
    canon names as its own example scored 0.000 resistance. Both were
    artefacts of the same two things.

    Daily attention has a weekday cycle — weekends are reliably quieter — so
    consecutive days differ by a third for reasons that have nothing to do
    with the signal. And a single outlier day was defining the peak that every
    other measure was expressed against, which made every series look like it
    spiked once and died.

    Seven days because that is exactly one cycle of the artefact being removed.
    """
    if len(vals) < window:
        return vals[:]
    half = window // 2
    out = []
    for i in range(len(vals)):
        lo, hi = max(0, i - half), min(len(vals), i + half + 1)
        out.append(sum(vals[lo:hi]) / (hi - lo))
    return out


def _norm(series: dict[str, float]) -> list[tuple[str, float]]:
    """Chronological, smoothed, scaled to its own peak so sources compare."""
    if not series:
        return []
    pts = sorted(series.items())
    dates = [d for d, _ in pts]
    vals = _smooth([v for _, v in pts])
    peak = max(vals) or 1.0
    return list(zip(dates, [v / peak for v in vals]))


def _baseline(vals: list[float]) -> float:
    """
    The quiet level. Median of the lower half — deliberately not the mean,
    which a single spike drags upwards and then hides itself beneath.
    """
    if not vals:
        return 0.0
    lo = sorted(vals)[: max(1, len(vals) // 2)]
    return lo[len(lo) // 2]


def measures(series: dict[str, float]) -> dict:
    pts = _norm(series)
    if len(pts) < 14:
        return {}
    vals = [v for _, v in pts]
    base = _baseline(vals)
    peak = max(vals)
    peak_i = vals.index(peak)

    # Velocity: day-on-day change. Acceleration: change of that.
    vel = [vals[i] - vals[i - 1] for i in range(1, len(vals))]
    acc = [vel[i] - vel[i - 1] for i in range(1, len(vel))]

    # Persistence: how much of the window sits meaningfully above the quiet
    # level. "Meaningfully" is 2x baseline — chosen once, applied to every
    # case, and stated so it can be argued with.
    live = base * 2 if base > 0 else 0.05
    persistence = sum(1 for v in vals if v > live) / len(vals)

    # Decay: how fast it fell from the peak. A signal still near its peak at
    # the end of the window has not decayed, whatever its age.
    after = vals[peak_i:]
    if len(after) > 3:
        tail = sum(after[-max(3, len(after) // 10):]) / max(3, len(after) // 10)
        decay = 1.0 - (tail / peak if peak else 0)
    else:
        decay = 0.0

    # Resistance to disappearance — the canon's definition of the global score,
    # which it never computes. Three things have to be true at once for a
    # signal to be refusing to vanish:
    #
    #   it is still here          (current level against its own peak)
    #   it has been here a while  (persistence)
    #   it is not in free fall    (1 - decay)
    #
    # Multiplied rather than averaged, deliberately: an average lets a signal
    # score well on two terms while failing the third, and a thing that is
    # gone is gone however long it lasted or however high it got.
    current = sum(vals[-7:]) / 7 if len(vals) >= 7 else vals[-1]
    still_here = current / peak if peak else 0.0
    resistance = still_here * persistence * (1.0 - max(0.0, min(1.0, decay)))

    return {
        "days": len(vals),
        "baseline": round(base, 4),
        "peak": round(peak, 4),
        "persistence": round(persistence, 4),
        "decay": round(max(0.0, decay), 4),
        "still_here": round(still_here, 4),
        "resistance": round(resistance, 4),
        "max_velocity": round(max(vel) if vel else 0, 4),
        "max_acceleration": round(max(acc) if acc else 0, 4),
        "spikiness": round((peak / base) if base > 0 else float("inf"), 2),
    }


def coherence(a: dict[str, float], b: dict[str, float]) -> float | None:
    """
    Do the two independent sources agree about when this was happening?

    This is the operational reading of the canon's coherence threshold. A
    signal exists when more than one ecosystem moves together; correlation of
    the two normalised series on their shared dates is the cheapest honest
    test of that. Returns Pearson r, or None if there is not enough overlap.
    """
    shared = sorted(set(a) & set(b))
    if len(shared) < 14:
        return None
    pa = _norm({d: a[d] for d in shared})
    pb = _norm({d: b[d] for d in shared})
    xs = [v for _, v in pa]
    ys = [v for _, v in pb]
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    dx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    dy = math.sqrt(sum((y - my) ** 2 for y in ys))
    return round(num / (dx * dy), 4) if dx and dy else None


# ── the cases ───────────────────────────────────────────────────────────────
# Chosen for CONTRAST, not for interest. A measure that cannot tell these three
# shapes apart is not measuring time. Expectations are written down before the
# run so the result can disagree with them.

CASES = [
    {
        "id": "naira dollar",
        "wiki": "Nigerian_naira",
        "gdelt": "naira dollar",
        "expect": "Macro — persistent, high resistance. The canon's own example.",
    },
    {
        "id": "world cup",
        "wiki": "FIFA_World_Cup",
        "gdelt": "world cup",
        "expect": "Event — sharp peak, heavy decay, low resistance between editions.",
    },
    {
        "id": "inflation",
        "wiki": "Inflation",
        "gdelt": "inflation",
        "expect": "Macro/Narrative — high persistence, flat shape, low spikiness.",
    },
    {
        "id": "esperanto",
        "wiki": "Esperanto",
        "gdelt": "esperanto",
        "expect": "Dormant — steady low attention, no emergence. The control.",
    },
]

START, END = "20251101", "20261115"


def main() -> None:
    print("R2 — SIGNAL FORMATION")
    print(f"window {START} to {END}   sources: wikipedia pageviews + gdelt volume\n")

    rows = []
    for case in CASES:
        print(f"  {case['id']}")
        w = wiki_series(case["wiki"], START, END)
        g = gdelt_series(case["gdelt"])
        mw = measures(w)
        mg = measures(g)
        coh = coherence(w, g)
        rows.append({"case": case, "wiki": mw, "gdelt": mg, "coherence": coh})
        print(f"    wikipedia {len(w):4} days   gdelt {len(g):4} days   coherence r={coh}")

    print("\n" + "=" * 78)
    print(f"{'signal':<16}{'source':<11}{'persist':>9}{'decay':>8}{'still':>8}{'RESIST':>9}{'spiky':>8}")
    print("=" * 78)
    for r in rows:
        for name, m in (("wikipedia", r["wiki"]), ("gdelt", r["gdelt"])):
            if not m:
                print(f"{r['case']['id']:<16}{name:<11}{'— no data —':>42}")
                continue
            print(
                f"{r['case']['id']:<16}{name:<11}"
                f"{m['persistence']:>9.3f}{m['decay']:>8.3f}{m['still_here']:>8.3f}"
                f"{m['resistance']:>9.3f}{m['spikiness']:>8.1f}"
            )
    print("=" * 78)

    print("\nCOHERENCE BETWEEN INDEPENDENT SOURCES")
    for r in rows:
        c = r["coherence"]
        verdict = "— insufficient overlap" if c is None else (
            "signal: both ecosystems move together" if c >= 0.3
            else "no signal: sources disagree"
        )
        print(f"  {r['case']['id']:<16} r={str(c):<9} {verdict}")

    print("\nEXPECTATIONS, WRITTEN BEFORE THE RUN")
    for c in CASES:
        print(f"  {c['id']:<16} {c['expect']}")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "r2_results.json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(
            {"window": [START, END], "generated": datetime.now().isoformat(timespec="seconds"), "rows": rows},
            fh, indent=2,
        )
    print(f"\nwritten: {out}")


if __name__ == "__main__":
    main()
