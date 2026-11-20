# SPYKES — Master Specification

**Temporal Intelligence System**
Version 2.0 · 20 November 2026 · Olusehinde Elijah Kolawole (Strixformes)

This document supersedes and absorbs the twelve documents of v1.0. It is the single
place where Spykes is defined. Nothing is built that is not here; nothing is here that
cannot be built.

---

## 0. Status of the sources this was built from

Twelve documents were read in full before a word of this was written. They do not all
carry the same authority, and that distinction matters more than anything else in this
section.

| Source | Words | Standing |
|---|---:|---|
| Spykes Category Definition | 412 | **Canon.** Declares itself final. |
| Spykes Category System v1.0 | 525 | **Canon.** |
| Spykes Product Architecture v1.0 | 401 | **Canon, but truncated** — see §0.2 |
| Scoring System and Signal Confidence v1.0 | 451 | **Canon.** |
| Interface Layers and UX Logic v1.0 | 446 | **Canon.** |
| Language and Naming System v1.0 | 428 | **Canon.** |
| Data Sources and Ingestion Ethics v1.0 | 554 | **Canon.** |
| Governance and Trust Framework v1.0 | 433 | **Canon.** |
| Monetization Logic and Value Exchange v1.0 | 352 | **Canon.** |
| API Exposure and Developer Interface v1.0 | 466 | **Canon.** |
| Roadmap Phases and System Evolution | **0** | **Unreadable** — see §0.3 |
| Spykes guide (1) | 3,290 | **Not canon.** A build spec that contradicts the canon — see Part Four |

### 0.1 The finding that matters most

The canon is coherent, deliberate and unusually clear. The philosophy was not lost in the
documents. **It was lost between the documents and the build.**

The "Spykes guide" — the longest document, eight times the length of any canonical one,
and almost certainly the one the developers actually worked from — describes a product
the canon explicitly forbids. Part Four sets this out line by line. That is the answer to
"I'm not sure they understood it."

### 0.2 The Product Architecture document is incomplete

It ends mid-sentence inside the signal lifecycle:

> Stage 4. Stable
> Velocity slows but persistence remains

There is no Stage 5, no decay/archive definition, and no close. The five layers are
named and four are described. **§6 of this document completes it** — and every completion
is marked, so you can see exactly what was yours and what was reconstructed.

### 0.3 The Roadmap document could not be read

`Roadmap Phases and System Evolution.pdf` is one page and contains **zero extractable
text** — it is an image or a scan. Its content is not in this document and is not
guessed at. §17 is written from the logic of the system, not from that file.
**Send it as text and §17 gets replaced.**

---

# PART ONE · ORIGIN — What Spykes is

## 1. The thesis

**Time is change.**

Not a metaphor and not a tagline. It is the axiom the entire system computes on. If
nothing changes, no time has passed in any sense Spykes cares about. If a great deal
changes, a great deal of time has passed, however few hours are on the clock.

Everything downstream follows from taking that literally:

- A score is not popularity. It is **resistance to disappearance**.
- A timeline is not a chart. It is **the shape of change**.
- Search is not retrieval. It is **observation**.
- A time window is not a filter. It is **the unit of the question**.

## 2. The two points of view

This is the part no previous document captured, and it is the centre of the product.

### 2.1 From the user's side — time kept moving without them

A person is live. Playing. Working. Inside Comfort talking to someone. Their attention is
wholly in one place, and **outside that place the world kept changing.** When they come
back up, a great deal has happened. Too much to read. Too much to catch up on. The
ordinary response is to scroll until the guilt subsides and still not know what happened.

Spykes exists for that exact moment.

The user asks for what they want — the gist, a trend, a topic, a person, an argument —
and **Spykes freezes that thing to their point of view** so they can read it and be
inside that time rather than behind it.

Not a summary. Not a digest email. A **held state**: the thing, as it stands, stopped,
while they look at it. They are not catching up. They are standing in it.

### 2.2 From the system's side — it has all already happened

Spykes does not fetch, discover or break news. From where Spykes stands, **everything
already exists.** Every post, reaction, conversation and shift is already in the field.
Nothing is new to Spykes; it is only unobserved by the user.

So Spykes does not go and find. It **reaches into what already exists, takes hold of one
thing, and freezes it to the user's point of view.** If they want more of it, it brings
more. If they want to move along it, it moves.

That is the whole mechanic. A time machine that has access to everything and whose only
job is to make a chosen part of it stand still, in the user's frame, for as long as they
are looking.

> **The reconciliation.** The user experiences time slowing. The system experiences
> nothing slowing at all — it is simply collapsing a dimension it was always holding.
> Both statements are true at once, and the product is the place they meet.

### 2.3 Why this is not what the previous build made

The old guide's home page is *"a live feed of the highest-scoring signals from around the
world"* with *"viral alert banners"* and a *"TikTok-style vertical feed."*

That is the world continuing to move at full speed in front of someone who came to make
it stop. It is the problem, rendered.

## 3. The category

**Spykes is a Temporal Intelligence System.** The canon declares this final, and it
stands.

> A Temporal Intelligence System observes the internet continuously, records signals as
> they form, and allows humans to collapse time into insight through deliberate
> observation.

## 4. What Spykes is not

From the canon, unchanged, and now enforceable because Part Four shows what happens when
it is not:

- Not social media analytics
- Not trend tracking
- Not monitoring software
- Not content discovery
- Not data visualisation

> Those systems amplify activity. Spykes reduces it.

**Add one, from §2:** Spykes is not a feed. A feed is the refusal to stop.

## 5. The Freeze — the core mechanic, defined

The canon calls this "Query Collapse." That name describes what the machine does. **The
Freeze** describes what the user gets, and the product should be built around the second.

### 5.1 Definition

A **Freeze** is a held, addressable, non-updating observation of one signal, bounded by a
time window, rendered in the requesting user's frame.

### 5.2 Properties — all five are requirements

1. **It stops.** A Freeze does not update while being read. Live updating is the thing the
   user came to escape. Change is shown on return, never during.
2. **It is whole.** It carries the signal's state, its shape over the window, where it
   lives and what it is made of — enough to stand in, not a headline.
3. **It is expandable.** "If they want more, it does." Expansion deepens the same Freeze;
   it never replaces it with a feed.
4. **It is addressable.** A Freeze has a URL and can be returned to, shared, and compared
   against a later Freeze of the same signal.
5. **It is honest about being frozen.** It always states what it is holding and when it
   was taken. A stale state presented as live is the one unforgivable failure.

### 5.3 The return — what makes it a time machine rather than a screenshot

When a user comes back to a Freeze, Spykes shows **the difference**, not a refreshed page:
what changed, how much, which direction, and whether the change was enough to matter.

This is where the canon's **Personal Time Anchors** belong, promoted from a saved
bookmark to the mechanism of the whole product:

> Anchors do not update. They preserve observation.
> Let users compare past perception to present reality.

**Freeze → live again → Freeze again → compare.** That is the loop. Everything else is in
service of it.

### 5.4 Resolution, not access

The Freeze is also where money attaches, and the canon already got this right:

> You never pay to see noise. You pay to slow it down.

Free Freezes are coarse and delayed. Paid Freezes are sharper, nearer to now, longer in
window, and comparable against each other. **You are not buying data. You are buying
resolution in time.**

---

# PART TWO · RELATION — How it works

## 6. System layers

Five layers, irreversible, each feeding the next. Layers 1–4 are the canon's. **Layer 5
and the lifecycle close are completed here** (§0.2).

### 6.1 Observation — capture motion

Ingests signals from public sources. Stores **fingerprints of motion**, not content.

> Raw content is transient. Metadata is permanent.

### 6.2 Signal Extraction — noise into candidates

Groups observations and asks one question: **"Is this repetition or emergence?"** A
signal exists only above a minimum coherence threshold. No emotion. No sentiment. Only
structure and recurrence.

### 6.3 Temporal Scoring — understand time

> Time is density of change.

Velocity, acceleration, persistence, decay. Global score is **resistance to
disappearance**. A high score means the signal refuses to vanish.

### 6.4 Query Collapse — slow time

Collapses the time dimension around the user's query. Past, present and active motion
compressed into one observable state.

> This is why two users see the same truth. Observation precedes personalisation.

**This is the engine of the Freeze (§5).** Note the constraint carefully: *observation
precedes personalisation.* The Freeze is rendered in the user's frame — their window,
their locale, their language, their depth — but **the observed state underneath is the
same for everyone.** Personalisation chooses the lens, never the facts.

### 6.5 Presentation — render clarity

> This layer never invents data. It only visualises collapsed time. UI is calm by design.
> Urgency is removed. The user is not rushed.

### 6.6 Signal lifecycle — completed

| Stage | State | Behaviour |
|---|---|---|
| 1 | **Dormant** | Scattered observations, no coherence. Not surfaced. |
| 2 | **Emerging** | Velocity rising, coherence forming, score becomes visible. |
| 3 | **Active** | Sustained motion, high resistance to decay. On the live board. |
| 4 | **Stable** | Velocity slows, persistence remains. *(canon ends here)* |
| 5 | **Decaying** | ⚠ *completed* — persistence falls; drops out of active surfaces, remains fully addressable and freezable. |
| 6 | **Dormant (returned)** | ⚠ *completed* — below threshold. **Not deleted.** Re-entry to Emerging is itself a signal, and one of the most valuable the system can produce. |

The loop back to Dormant is deliberate. A signal that returns has told you something a
signal that merely rose never could.

## 7. Signal classes and temporal priority

Six classes. **Categories are lenses, not labels** — a signal can hold several at once,
and *time decides which dominates now.*

| Class | Shape | Role |
|---|---|---|
| **Macro** | Wide impact, slow buildup, high persistence | Anchors context; explains why micro signals exist |
| **Micro** | Fast emergence, sharp peak, short persistence | Reveals early change; often precedes macro |
| **Event** | Clear start, high velocity, rapid decay | Temporal catalyst; explains spikes |
| **Narrative** | Medium velocity, high coherence, long memory | Explains persistence beyond events |
| **Actor** | Identity-based, context-dependent | Amplifies or dampens other signals |
| **Systemic** | Invisible at surface, pattern-detected | Explains why visibility changed |

**Priority when time collapses:** Event > Micro in active windows · Narrative > Event
after decay · Macro > Narrative during persistence · Systemic > all on pattern anomaly ·
**Actor never dominates alone** — it exists only in relation to another class.

**Transitions are themselves signals.** Micro→Narrative, Event→Narrative,
Narrative→Macro. Record them. They are often the most valuable object in the system.

**Never categorised:** emotion, sentiment, morality. Those belong to interpretation.
Spykes remains observational.

## 8. The scoring family

Five measures and a composite. **No single number explains a signal.**

| Measure | Answers | Scale |
|---|---|---|
| **Strength** | How powerful is this right now | 0–100 · >70 dominant · <30 weak/dying |
| **Confidence** | How sure is Spykes | Low / Medium / High — *no numeric illusion of certainty* |
| **Momentum** | Early or late | Emerging · Surging · Topping · Fading |
| **Saturation** | How much of the audience has seen it | Exposure ratio — high saturation means low novelty, not low value |
| **Manipulation Risk** | Is this being gamed | Low / Elevated / High — **labelled, never removed.** *Truth includes distortion.* |

**Composite Rank** balances all five. No input dominates. Recalculated continuously. **No
manual overrides.**

**Transparency law:** always show why a score exists, what moved it last, what could
change it. Never show hidden weights, artificial boosts, or paid influence.

**Guardrail copy, required:** high score ≠ success. Low score ≠ failure. Confidence ≠
certainty. *Spykes shows signals. Users decide meaning.*

## 9. Language law

Language is an instrument of time control. **Spykes names to reduce urgency.**

**Three names per signal:** canonical (lowercase, immutable, e.g. `naira dollar`) ·
display (title case, ≤5 words, no verbs) · contextual descriptor (optional, neutral,
never alone).

**Forbidden:** Breaking · Now · Just in · Happening · Urgent · Hot · Trending now ·
Exploding · Winning · Losing · Dominating · Falling off · Top influencer · Biggest voice
· Better · Worse · Beating · Outperforming

**Required instead:** Active · Emerging · Stable · Historical · Rising · Persisting ·
Stabilizing · Decaying · Signal amplifier · High alignment · Higher velocity · Longer
persistence

**The one test every string must pass:** *Does this sentence slow the reader down?* If it
accelerates emotion, it fails.

**Naming stability:** once a canonical name exists it is never deleted. If meaning
changes, a **new signal** is created. History is preserved.

**AI output obeys all of the above** — no prediction verbs, no certainty claims, no
emotional framing. *AI describes what exists, never what might happen.*

## 10. Data sources and ethics

> Spykes does not spy. It observes what is already public. If a signal requires deception
> to obtain, Spykes rejects it.

**Three conditions, all required:** public · observable at scale · reproducible by others.

**Allowed:** public posts and visible metrics on X, TikTok, Instagram, YouTube ·
aggregated search/trend data · RSS and public news APIs · public forums respecting
robots.txt · public influencer metrics.

**Forbidden, permanently:** private messages · private or closed groups · leaked
databases · purchased user data · individual location data · biometrics · device
tracking · cookies or fingerprinting.

> If a dataset identifies a human beyond their public voice, it is rejected.

**Five ethical constraints:** Non-interference (observation must not alter reality) ·
Time integrity (history is never rewritten; corrections logged, not erased) ·
Transparency (no black boxes) · Reversibility (prefer absence over corruption) ·
Minimalism (*less data slows time better than more data*).

**On people:** influencers are signals, not targets. **Spykes does not score people.** It
scores amplification patterns.

**The red line:** the moment Spykes would need to deceive to observe, it stops.

## 11. Spykes inside Comfort

New requirement, not present in any v1.0 document.

### 11.1 The relationship

**Comfort is where attention goes. Spykes is what hands the time back.**

The reference point given is Grok to X — an intelligence layer living inside a social
product. The structural difference is that Grok answers questions about a feed, while
**Spykes stops one.** Comfort is the strongest possible host precisely because of what
people do there: they are live, in rooms, playing, in experiences — the exact state
described in §2.1, fully absorbed while the world moves.

### 11.2 Where it appears

- **On return.** Someone leaves a long live session. Spykes offers the Freeze of what
  changed in the things they follow — bounded by the length of their absence, which is
  the only honest window.
- **In place.** Anywhere a topic, person or event is referenced inside Comfort, it can be
  frozen and read without leaving the moment they are in.
- **Before going in.** Entering an experience or room, a single frozen state of what it
  relates to, so they enter oriented rather than behind.

### 11.3 Hard boundaries

1. **Comfort's private data never enters the signal engine.** Not messages, not rooms,
   not who was with whom, not who paid whom. §10 is not relaxed for the host product.
2. **Spykes may use a Comfort user's stated interests to choose the lens. Never to alter
   the observed state.** §6.4 holds: observation precedes personalisation.
3. **Spykes never makes Comfort more urgent.** If an integration increases time spent
   rather than returning time, it is the wrong integration and is removed.
4. **Spykes must remain whole when detached.** Everything in §11.2 is a surface onto the
   standalone system. Nothing is built in Comfort that cannot be addressed at
   `spykes.world`.

## 12. Standalone and embedded — one system

| | Standalone | Inside Comfort |
|---|---|---|
| Entry | Query | Return, reference, or threshold |
| Window | User chooses | Defaults to absence length |
| Identity | Spykes account | Comfort identity, scoped |
| Surface | Full four layers (§13) | Freeze + expand only |
| Data | §10 only | §10 only — **never Comfort's private data** |

Same engine. Same scores. Same canonical names. **The same Freeze of the same signal must
be identical in both places** — that is the test that they are one system and not two.

---

# PART THREE · COMPLETION AND RETURN

## 13. Interface law

> The interface is an observation instrument. The user never chases data.

**Four layers of perception, never competing:**

1. **Surface Reality** — top composite signals, momentum state, time window selector. No
   raw feeds. **No infinite scroll.**
2. **Signal Decomposition** — each score isolated. No blended charts, no stacked
   confusion.
3. **Time Collapse View** — *the core experience.* Birth point, acceleration, peak,
   decline. Time is scrollable, left is past, right is approaching future. **No autoplay.
   The user controls movement.**
4. **Context Expansion** — platforms, formats, geography, language. **Hidden by default.**

**Three observation modes:** Scan (fast overview) · Focus (one signal, full depth) ·
Compare (2–5, time-aligned). *Switching requires intent.*

**Cognitive load controls — hard limits:**
- **No more than seven signals per view**
- **No notifications by default**
- **No gamified rewards**
- Alerts are opt-in and summarise change; they never interrupt focus

**Visual law:** neutral base, one accent per signal state, **only time movement
animates**, no decorative animation, no urgency cues. *The interface never shouts.*

**Exit experience:** leaving should feel complete. Summarise what changed, show affected
anchors, **no push to stay, no artificial retention.**

## 14. Governance and trust

> Trust is the product. Without trust, signals are noise.

Neutrality — no political alignment, no editorial interference, scores emerge from
systems not people. Integrity — every signal traceable, every score reproducible, every
change logged; **if a signal cannot be explained, it is rejected.** Anti-manipulation —
anomaly detection, burst suppression, cross-source verification; **artificial
amplification decays faster than organic.** Source trust is earned over time; **no source
starts trusted.**

**Humans review system behaviour. Humans do not edit scores.**

Three layers — System (automated rules) · Review (human oversight) · Ethics (independent
escalation). **No layer can override all others.**

**Conflict of interest:** no team member may promote or suppress a signal, or profit from
trend outcomes.

**Failure protocol:** flag, inform, log. **No silent fixes.**

**Users are observers, not products.** No data resale, no behavioural manipulation, no
dark patterns. **User actions do not influence global scores.**

## 15. Monetisation

> Observation is free at low resolution. Understanding costs money.

**Free:** delayed signals, low-resolution scores, limited windows, public signals. No
comparison, export or alerts. Its job is to prove the system tells the truth.

**Paid:** near-real-time, full scoring breakdown, comparison, longer windows, historical
replay.

**Plans:** Observer (individual) · Strategist (professional) · Institution (team, API,
bulk, priority ingestion).

**API pricing axes:** usage · time window · resolution. **Shorter windows cost more. Real
time costs more. No unlimited plans.**

**Never sold:** raw data, people, attention. **Sold:** insight, context, temporal clarity.

**Ads:** none. No banners, no sponsored trends. Any promotion is labelled, never alters
scores, and never enters the signal engine.

> If Spykes stops helping, people stop paying. This is intentional.

## 16. API

> The API exposes time. Every response is a collapsed observation.

**Tiers:** Public (read-only, delayed, low resolution) · Partner (near real-time, full
scoring, filters) · Internal (real-time ingestion, raw components, **never exposed**).

**Domains:** Signal (get, by slug, compare, timeline) · Trend (trending, emerging,
declining) · Influencer (contributors, impact, distribution — **no personal data**) ·
Context (platforms, formats, geography, language — optional by design).

**Time is first class. Every request requires a window. If time is missing, the request
fails.**

**Rate limits are cognitive, not technical:** no burst scraping, no recursive crawling,
no full history dumps.

**Never exposed:** private messages, personal identities, raw user-level content,
behavioural prediction of individuals.

> Spykes observes systems. Not people. Spykes APIs are instruments, not weapons.

## 17. Phases

⚠ **Written from the logic of the system, not from the Roadmap document, which could not
be read (§0.3). Replace this section when that file arrives as text.**

**Phase One — Observe.** Ingestion, fingerprints, extraction, coherence threshold.
Nothing user-facing. Proof: signals form without anyone looking.

**Phase Two — Score.** The five measures and composite. Proof: a score can be explained,
reproduced, and defended against a hostile reading.

**Phase Three — Freeze.** Query collapse, the Freeze object, addressability, expansion.
**This is the first phase with a product in it.** Proof: a stranger can ask for something
and stand in it.

**Phase Four — Return.** Anchors, difference-on-return, comparison. Proof: the loop in
§5.3 closes.

**Phase Five — Host.** Comfort integration under §11. Proof: the same Freeze is identical
in both places.

**Phase Six — Open.** Public and Partner APIs, paid resolution tiers.

Each phase must satisfy its proof before the next begins. A phase that ships without its
proof is the mechanism by which v1.0 became a trend radar.

## 18. Build law — coherence

The organising structure of this build is internal. It shapes sequence, grouping and
proportion. **It is never stated in the product, never named in the interface, never
explained to a user, and never written into public copy, class names, metadata or API
responses.** It is experienced or it is nothing.

What that means in practice, and these are testable:

1. **Nothing exists without a stated relation.** Every signal, score, surface and
   endpoint declares what it relates to. An orphan is a defect.
2. **Origin, relation, completion — in that order.** Nothing is surfaced before what
   produced it exists. No score before extraction. No Freeze before scoring. No
   integration before the standalone whole.
3. **Every completion can reopen.** Dormant signals return (§6.6). Anchors are compared
   against present reality (§5.3). Nothing is final; everything is addressable.
4. **If it reduces clarity, it is removed.** The canon's own constraint, applied to
   features as well as categories: *if a category increases noise, it must not exist.*
5. **The same observation must be the same for everyone.** Personalisation selects the
   lens. It never touches the observed state.

---

# PART FOUR · THE AUDIT

## 19. Where the previous build contradicted the canon

Each row is the canon in its own words against the guide in its own words. This is why
the product that got built was not the product that was specified.

| The canon says | The guide specified | Verdict |
|---|---|---|
| "No gamified rewards" (Interface §7) | Coin economy, +5/+10/+50 payouts, withdrawals | **Direct contradiction** |
| "No gamified rewards" | Leaderboard, global ranking by coins earned | **Direct contradiction** |
| "No gamified rewards" | Badge system, 8+ achievement tiers | **Direct contradiction** |
| "No infinite scroll" (Interface §1) | "Reels mode — swipe through signals in a TikTok-style vertical feed" | **Direct contradiction** |
| "No notifications by default" (Interface §7) | Browser push notifications, live notification bars | **Direct contradiction** |
| Forbidden: "Breaking", "Urgent" (Language §4) | "Viral alert banners", "Breaking AI-generated insights" | **Direct contradiction** |
| "The interface never shouts" (Interface §6) | Virality thresholds triggering banner alerts | **Direct contradiction** |
| "No traditional ads. No banners." (Monetization §8) | Full ad management: banners, placement, targeting, impressions | **Direct contradiction** |
| "Comparison is contrast, not competition" (Language §7) | Sort by "Most viral"; "Winning" framing | **Contradiction** |
| "Spykes does not score people" (Ethics §5) | Influencer "authenticity score", audience demographics, profile ranking | **Contradiction** |
| "No inferred demographics" (Ethics §1.5) | "Audience demographics breakdown" | **Contradiction** |
| "AI describes what exists, never what might happen" (Language §9) | "Trend Prediction — forecast whether it will peak, sustain or decline" | **Contradiction** |
| "Users are observers, not products" (Governance §12) | Coin economy with withdrawal requests | **Contradiction** |
| "User actions do not influence global scores" (Governance §12) | Verification votes influence score and ranking | **Contradiction** |
| Time Collapse View is "the core Spykes experience" | **Absent.** No freeze, no collapse, no scrollable time | **The product's centre is missing** |
| Personal Time Anchors preserve observation | "Shortlist (Bookmarks)" — a saved-items list | **Mechanism reduced to a feature** |
| "Spykes reduces activity" (Category Definition) | Engagement loops, streak-adjacent rewards, viral surfacing | **Category inverted** |

**Summary.** The guide is a competent specification for a *social trend platform with an
engagement economy*. It is a faithful inversion of Spykes. Of the five canonical layers,
four appear in some form; **Query Collapse — the one the canon calls "Spykes' core
differentiator" — does not appear at all.**

This was not laziness. The guide is detailed and internally consistent. It is what
happens when the philosophy documents are treated as preamble and the build is specified
from familiar patterns instead. The counter-measure is §17's phase proofs: a phase cannot
ship without demonstrating the behaviour the canon requires.

## 20. Gaps in the canon

| Gap | Where | Action |
|---|---|---|
| Product Architecture truncated mid-lifecycle | §0.2 | Completed in §6.6, marked |
| Roadmap unreadable | §0.3 | §17 written from system logic; replace on receipt |
| No definition of the Freeze as a user-facing object | — | Defined, §5 |
| No Comfort integration | — | Written, §11 |
| No coherence/build law | — | Written, §18 |
| Coherence threshold (§6.2) never quantified | Architecture §2.2 | **Open — see §21** |
| "Resistance to disappearance" never given a formula | Architecture §2.3 | **Open — see §21** |
| Composite Rank weighting unspecified | Scoring §6 | **Open — see §21** |

## 21. Open decisions — these need you, not me

I will not invent these. Each changes what gets built.

1. **What is the minimum coherence threshold?** A signal exists above it and not below.
   Until it has a number and a method, extraction cannot be implemented or tested.
2. **How is "resistance to disappearance" computed?** It is the definition of the global
   score and currently a phrase. Needs a formula over velocity, persistence and decay.
3. **How is Composite Rank balanced?** The canon says no input dominates and balance is
   enforced — but not in what proportion.
4. **Does a Freeze expire?** If someone opens a Freeze from six months ago, do they see
   it as taken, or is it refused as too stale to stand in? §5.2 says it must be honest
   about its age; it does not say whether age ever disqualifies it.
5. **Default window for the Comfort return Freeze.** Absence length is proposed (§11.2).
   Confirm, or set a cap.
6. **Does Spykes keep its own accounts when embedded,** or is Comfort identity sufficient?
7. **Is `spykes.world` rebuilt in place or started clean?** The existing frontend is a
   Vite app with no version control.

## 22. Research — what we do first

Before any interface, three things have to be established, because every one of them
can invalidate the design.

**R1 — Source viability.** For each source in §10, establish what is actually obtainable
within terms and law in 2026: rate limits, cost, latency, what counts as a public metric
now. *X and Instagram in particular have moved substantially.* **Output:** a table of
source, obtainable fields, latency, cost, legal basis, and whether it survives §10. The
honest possibility this must be allowed to reach: some sources may be unusable, and §10
says prefer absence over corruption.

**R2 — Can a signal be formed at all?** Take one real case with a known history — `naira
dollar` is the canon's own example and is well documented — and attempt extraction from
archived public data. Does coherence form? Where? How early relative to when it became
obvious? **This is the experiment that decides whether Spykes works.** It answers open
questions 1 and 2 with evidence rather than a chosen constant.

**R3 — Does the Freeze hold a person?** A paper prototype, no engineering. Give someone
who has been offline a frozen state and a feed of the same material. Measure which leaves
them able to say what happened. **If the Freeze does not outperform the feed, the premise
is wrong and we should know before building it.**

**Sequence:** R1 and R3 can run concurrently. R2 depends on R1. No implementation begins
before R2 returns, because R2 can change the architecture.

---

## Document control

Version 2.0, 20 November 2026. Supersedes v1.0 (twelve documents).
Canonical philosophy is preserved verbatim where quoted. Every reconstruction, completion
and addition is marked.

**Change rule:** this document changes when the philosophy changes, and the philosophy
changes only deliberately. A feature that contradicts a section here does not get built;
either the section is amended first, with reasoning, or the feature does not exist.

That rule is the one thing that would have prevented v1.0.
