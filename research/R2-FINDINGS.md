# R2 — Signal formation: findings

Run 20 November 2026 · window 2025‑11‑01 to 2026‑11‑15 · sources: Wikipedia pageviews, GDELT DOC 2.0
Reproduce with `python research/r2_signal_formation.py` (cached; no keys required).

The master specification calls this the experiment that decides whether Spykes works
(§22). It ran. The premise survives, two of the canon's open definitions now have
evidence behind them, and one assumption did not survive at all.

---

## 1. The premise holds — coherence is real and measurable

Two independent public sources, asked whether they move together:

| Signal | r | Reading |
|---|---:|---|
| world cup | **0.977** | both ecosystems move together |
| naira (broad) | 0.257 | weak |
| inflation | 0.087 | none |
| naira dollar | 0.019 | none |
| esperanto *(dormant control)* | **−0.190** | correctly rejected |

A thing that is happening scores 0.98. The control that is not happening scores negative.
**Cross-source correlation works**, and it is the operational form of the canon's
"a signal only exists if it crosses a minimum coherence threshold."

## 2. But coherence only sees Events — and that is structural

`inflation` is one of the largest things in the news field and scores 0.087.

Correlation measures **co-movement**. A Macro signal is precisely the thing that does not
move — it sits elevated. So a single coherence threshold would admit a football
tournament and reject a national economic condition.

**Consequence:** the threshold must be class-aware. This is not a tuning problem. It is
the canon's own claim — categories are lenses, time decides which dominates — arriving
as an engineering requirement.

## 3. Raw daily data cannot be scored

The first run produced nonsense: the dormant control showed 0.76 decay, and the Macro
example scored 0.000. Two artefacts:

- **Weekday cycle.** Attention is reliably lower at weekends. Consecutive days differ by
  a third for reasons that have nothing to do with the signal.
- **Outlier peaks.** A single day was defining the peak that every other measure was
  expressed against, so everything looked like it spiked once and died.

Fixed with a 7-day centred mean — one full cycle of the artefact being removed.
**Anything built on raw dailies will measure the calendar, not the signal.**

## 4. "Resistance to disappearance" — v1 failed, v2 works above a floor

The canon defines the global score as resistance to disappearance and never computes it.

**v1 (peak-anchored, multiplicative) failed completely.** Every case scored 0.000–0.008
and the dormant control outscored the Macro example. Measuring against the peak scores
everything on how far it has fallen, so a one-day event and a steady national concern
both land at zero. *Kept in the output as the comparison that justifies v2.*

**v2 anchors to the signal's own quiet level** — how much of the window sat at 1.5× its
baseline, and is it still there now. The three shapes separate by construction: a dormant
signal never reaches the level, an event reaches it and leaves, a macro reaches it and
stays.

## 5. The absolute floor — discovered, not chosen

v2 then scored the **dormant control highest of every case (0.454)**.

Observed GDELT medians:

| | median |
|---|---:|
| esperanto | 0.0009 |
| naira (as the phrase "naira dollar") | 0.0033 |
| world cup | 0.875 |
| inflation | 1.942 |

The bottom two are three orders of magnitude below the top two. They are the metric's
noise floor, and **a ratio of noise to noise produces whatever you like.**

> **A relative measure may only be computed above an absolute presence.**
> The minimum coherence threshold is not one test but two, and the absolute one comes
> first. Floors used: GDELT 0.01, Wikipedia 50 daily views — set from observed
> magnitudes, in each source's own units.

Applying it, the control is correctly rejected rather than topping the table.

## 6. Persistence cannot be measured against a signal's own history

Even corrected, nearly everything scored ~0.000. The reason is conceptual, not numerical.

**A persistent signal IS its own baseline.** Its quiet level already contains its constant
attention, so it can never be 1.5× itself. The measure is self-defeating for exactly the
class it was built to capture. `inflation` — flat against itself, and 2.2× the field —
is the clearest case.

**Persistence needs an external reference.** Two axes, computed across the field rather
than across time, and the canon's classes fall out:

| | moves little | moves a lot |
|---|---|---|
| **large in field** | MACRO | EVENT |
| **small in field** | DORMANT | MICRO |

Result on GDELT, floor applied:

| Signal | level vs field | variation | class | expected |
|---|---:|---:|---|---|
| inflation | 2.220 | 0.227 | **MACRO** | Macro ✓ |
| world cup | 1.000 | 0.839 | **EVENT** | Event ✓ |
| naira (broad) | 0.025 | 0.408 | DORMANT | Macro ✗ — see §8 |

**This is a structural conclusion: Strength must be computed cross-sectionally as well as
over time.** The architecture currently implies only the second.

## 7. Query formulation decides whether a signal exists

`"naira dollar"` as a literal phrase: median 0.0033 — **below the floor, no signal**.
`"naira"`: clears the floor, coherence rises 0.019 → 0.257.

Same underlying reality. The canon's flagship example was invisible because of how it was
asked for. This is not a data problem; it is the Language and Naming System (§9 of the
master spec) turning out to have teeth: **the canonical name is an ingestion parameter,
not a label.** Getting it wrong deletes the signal.

## 8. The finding with the largest product consequence

Against global English news volume, **the Nigerian naira sits at 0.025 of the field** —
effectively invisible, classified DORMANT, while `inflation` sits at 2.2.

This is not a measurement error. GDELT's global English corpus barely covers it.

For a product whose canonical examples are *naira dollar*, *fuel subsidy* and Nigerian
public figures, **the global field is the wrong reference.** A Nigeria-relevant signal
will always look dormant beside world news, and the scoring will systematically bury
exactly what the product exists to surface.

**Required:** the field must be regionally scoped, or regionally weighted, before
anything is scored against it. This affects the architecture, not the tuning.

## 9. The two sources are not interchangeable

On Wikipedia, `esperanto` classifies as MACRO — it is a well-read article at 2,990× the
field level with low variation. It is also not happening.

**GDELT measures change. Wikipedia measures curiosity.** An encyclopedia article can be
permanently popular while nothing occurs. Wikipedia is a confirmation channel — useful
for the coherence test in §1 — and must not be used as a classifier.

---

## What this changes in the specification

| § | Change |
|---|---|
| §6.2 | Coherence threshold is two-part: absolute floor first, then relative test |
| §6.3 | Temporal scoring requires smoothing; raw dailies measure the calendar |
| §8 | Strength must be cross-sectional as well as longitudinal |
| §8 | "Resistance to disappearance" = sustain × present, baseline-anchored, above floor |
| §7 | Class assignment is computable from (level vs field) × (variation) |
| §9 | Canonical names are ingestion parameters — naming errors delete signals |
| §10 | **New:** the field must be regionally scoped. Open decision. |

## What R2 did not answer

- Whether coherence holds at **sub-daily** resolution. Both sources here are daily; the
  Freeze is supposed to work over hours. Untested.
- Whether a signal can be caught **early**. This measured whole histories after the fact.
  Detecting emergence in flight is a different and harder experiment.
- Anything about social platforms. R1 shows most are now paid or non-commercial only.

## Honest status

The premise survives: signals do form, measurably, from public data, without keys.
Two definitions the canon left as phrases now have working formulas and a floor set from
evidence. One assumption — that persistence is visible in a signal's own history — was
wrong, and the fix is architectural.

Nothing here justifies building the interface yet. It justifies building the engine.
