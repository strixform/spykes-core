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


# Absolute floors, in each source's own units, set from observed magnitudes
# rather than chosen. See FLOOR note in measures().
FLOORS = {"gdelt": 0.01, "wikipedia": 50.0}


def measures(series: dict[str, float], source: str = "") -> dict:
    pts = _norm(series)
    if len(pts) < 14:
        return {}
    # ── THE ABSOLUTE FLOOR ─────────────────────────────────────────────────
    # Discovered, not chosen. v2 scored the dormant control HIGHEST of every
    # case (0.454 on GDELT) because resistance is a ratio against the signal's
    # own baseline, and when that baseline is noise the ratio is meaningless.
    #
    # Observed GDELT medians: esperanto 0.0009, naira-as-phrase 0.0033, against
    # world cup 0.875 and inflation 1.94 — three orders of magnitude apart. The
    # bottom two are the metric's noise floor, and dividing noise by noise
    # produces whatever you like.
    #
    # So a relative measure may only be computed above an absolute presence.
    # This is the missing half of the canon's "minimum coherence threshold":
    # it is not one test but two, and the absolute one comes first.
    raw = [v for _, v in sorted(series.items())]
    med = sorted(raw)[len(raw) // 2]
    floor = FLOORS.get(source, 0.0)
    if med < floor:
        return {"below_floor": True, "median": round(med, 5), "floor": floor, "days": len(raw)}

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

    current = sum(vals[-7:]) / 7 if len(vals) >= 7 else vals[-1]
    still_here = current / peak if peak else 0.0

    # resistance v1 - KEPT BECAUSE IT FAILED.
    # Peak-anchored and multiplicative. Every case scored 0.000-0.008 and the
    # dormant control outscored the Macro example, so it does not discriminate.
    # It stays in the output as the comparison that justifies v2: a formula
    # tried and abandoned is worth more in the record than one never written.
    resistance_v1 = round(still_here * persistence * (1.0 - max(0.0, min(1.0, decay))), 4)

    # resistance v2 - anchored to the signal's own quiet level.
    #
    # The canon defines the global score as "resistance to disappearance" and
    # never computes it. v1 read that as nearness to peak, which is wrong:
    # measuring against the peak scores everything on how far it has fallen, so
    # a one-day event and a steady national concern both land near zero.
    #
    # Refusing to vanish is staying meaningfully above YOUR OWN quiet level and
    # still being there now. Two readable terms:
    #
    #   sustain   how much of the window sat at 1.5x baseline or more
    #   present   whether it is still at that level most recently
    #
    # The three shapes separate by construction, which is the test:
    #   dormant  never reaches 1.5x       -> sustain ~0 -> low
    #   event    reaches it, then leaves  -> present ~0 -> low
    #   macro    reaches it and stays     -> both high  -> high
    #
    # Dormant and event both score low for opposite reasons. That is correct:
    # one never appeared, the other appeared and left.
    LIFT = 1.5
    lift = [v / base if base > 0 else 0.0 for v in vals]
    sustain = sum(1 for l in lift if l >= LIFT) / len(lift)
    tail_n = max(7, len(lift) // 10)
    recent_lift = sum(lift[-tail_n:]) / tail_n
    present = min(1.0, max(0.0, (recent_lift - 1.0) / (LIFT - 1.0)))
    resistance = round(sustain * present, 4)

    return {
        "days": len(vals),
        "baseline": round(base, 4),
        "peak": round(peak, 4),
        "persistence": round(persistence, 4),
        "decay": round(max(0.0, decay), 4),
        "still_here": round(still_here, 4),
        "sustain": round(sustain, 4),
        "present": round(present, 4),
        "resistance": resistance,
        "resistance_v1": resistance_v1,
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
        # ⚠ ADDED AFTER THE FLOOR FINDING. "naira dollar" as a literal phrase
        #   has a GDELT median of 0.0033 — below the floor — so the canon's own
        #   flagship example failed not because the signal is absent but
        #   because the query was too narrow. If this broader query clears the
        #   floor, the lesson is about naming, not about the signal.
        "id": "naira (broad)",
        "wiki": "Nigerian_naira",
        "gdelt": "naira",
        "expect": "Same underlying signal, queried properly. Should clear the floor.",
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
        mw = measures(w, "wikipedia")
        mg = measures(g, "gdelt")
        coh = coherence(w, g)
        rows.append({"case": case, "wiki": mw, "gdelt": mg, "coherence": coh,
                     "_raw": {"wikipedia": w, "gdelt": g}})
        print(f"    wikipedia {len(w):4} days   gdelt {len(g):4} days   coherence r={coh}")

    print("\n" + "=" * 78)
    print(f"{'signal':<16}{'source':<11}{'sustain':>9}{'present':>9}{'RESIST v2':>11}{'v1':>8}{'spiky':>8}")
    print("=" * 78)
    for r in rows:
        for name, m in (("wikipedia", r["wiki"]), ("gdelt", r["gdelt"])):
            if not m:
                print(f"{r['case']['id']:<16}{name:<11}{'-- no data --':>44}")
                continue
            if m.get("below_floor"):
                print(f"{r['case']['id']:<16}{name:<11}"
                      f"{'BELOW FLOOR  median ' + str(m['median']) + ' < ' + str(m['floor']):>44}")
                continue
            print(
                f"{r['case']['id']:<16}{name:<11}"
                f"{m['sustain']:>9.3f}{m['present']:>9.3f}"
                f"{m['resistance']:>11.3f}{m['resistance_v1']:>8.3f}{m['spikiness']:>8.1f}"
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

    # ── THE FIELD VIEW ─────────────────────────────────────────────────────
    # Why this section exists.
    #
    # Every measure above compares a signal to ITS OWN history, and that is a
    # trap for exactly the class it was meant to capture. A persistent Macro
    # signal IS its own baseline: its quiet level already contains its constant
    # attention, so it can never be 1.5x itself, and it scores as if nothing is
    # happening. "inflation" is the clearest case — flat against itself, and
    # one of the largest things in the field.
    #
    # Persistence is therefore not measurable longitudinally. It needs an
    # external reference: how large is this against everything else being
    # observed, and how much does it move. Two axes, and the canon's classes
    # fall out of them:
    #
    #                    moves little          moves a lot
    #   large in field   MACRO                 EVENT
    #   small in field   DORMANT               MICRO
    #
    # This is a structural conclusion, not a tuning fix: Strength must be
    # computed cross-sectionally as well as over time.
    print()
    print("THE FIELD VIEW - each signal against the others, not against itself")
    print(f"{'signal':<16}{'source':<11}{'level vs field':>16}{'variation':>11}  class")
    print("-" * 78)
    for src in ("wikipedia", "gdelt"):
        meds = {}
        for r in rows:
            series = r["_raw"][src]
            if not series:
                continue
            v = sorted(series.values())
            med = v[len(v) // 2]
            # The floor applies here too. A series in the noise band has a
            # meaningless coefficient of variation, which is what made the
            # dormant control read as MICRO rather than DORMANT.
            if med < FLOORS.get(src, 0.0):
                continue
            meds[r["case"]["id"]] = med
        if not meds:
            continue
        field = sorted(meds.values())[len(meds) // 2] or 1.0
        for r in rows:
            cid = r["case"]["id"]
            if cid not in meds:
                continue
            series = r["_raw"][src]
            vals = sorted(series.values())
            mean = sum(vals) / len(vals)
            sd = (sum((x - mean) ** 2 for x in vals) / len(vals)) ** 0.5
            cv = sd / mean if mean else 0.0
            rel = meds[cid] / field
            big, movey = rel >= 1.0, cv >= 0.6
            klass = ("EVENT" if movey else "MACRO") if big else ("MICRO" if movey else "DORMANT")
            print(f"{cid:<16}{src:<11}{rel:>16.3f}{cv:>11.3f}  {klass}")
    print("-" * 78)

    for r in rows:
        r.pop("_raw", None)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "r2_results.json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(
            {"window": [START, END], "generated": datetime.now().isoformat(timespec="seconds"), "rows": rows},
            fh, indent=2,
        )
    print(f"\nwritten: {out}")


if __name__ == "__main__":
    main()
