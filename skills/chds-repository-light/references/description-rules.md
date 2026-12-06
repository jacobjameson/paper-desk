# Repository Description Rules (canonical)

The public-facing repository **description** field. These rules are CHDS's own,
transcribed from the Toolshed `CHDS_Guide_ChatGPT` ("Generative AI Guide"). This
file is the single source of truth for the description; `chds-paper-summary`
defers to it.

Write from the resource's extended summary, but **verify against the source** —
never let a number or claim into the description that the source does not
support.

## Purpose (who reads this and why)

The repository's main users are **educators building teaching subsets** — pulling
together examples for a course or module. The description exists to let them
decide **"I want to include this"** or **"I want to take a closer look."** Anyone
who needs the full technical detail will go to the paper itself; the description
is the on-ramp, not a substitute.

So the description conveys **enough about the approach and the main findings to
make that judgment** — no more. Pull out, in order:

1. the **motivation** — why the paper exists, the problem it addresses;
2. the **objective(s) of the specific analysis** — what this study set out to do;
3. the **key background** needed to place it;
4. the **general methodologic approach** the authors took;
5. the **main findings**;
6. the **implications** of those findings.

## Form

- **Lead with what the study did (Sue, 2026-10-08).** Website visitors
  hovering over a tile see only the **first two to three sentences**, so the
  study's objective must land there — in the first sentence or two, before
  any background. This is a **placement rule, not a phrasing template**: keep
  the narrative register the descriptions have always had ("This study
  examined whether…", "The authors projected the health and economic
  consequences of…", "Using survey data from Jordan, the study identified…").
  Do **NOT** open with the formula "The objective of this analysis was to…" —
  it reads like a form, not a summary. Applies to **both** the technical
  description and the brief description.
- **The opener stands alone as its own first paragraph (Sue, 2026-10-08
  review of the rerun outputs — her Assebe edit).** In the **technical
  description**, the opening what-the-study-did sentence(s) form a short
  first paragraph by themselves; motivation and background start a **new
  paragraph**. This isolates the tile-visible line and is not a background
  section — the background content itself is unchanged. The **brief
  description** stays a single paragraph (no split).
- **Length follows the resource — never pad or truncate to hit a number.** Most
  descriptions run **~200–350 words**; a dense empirical study can be shorter, a
  broad reference work longer. Aim for "clear and complete," not a word count.
- **Break it into readable paragraphs** (usually three — see Structure). A single
  dense block is the main thing to avoid: real repository entries are paragraphed
  so a visitor can skim them.
- **Reference / multi-part works may use a short enumerated list** to lay out the
  resource's own structure or components (e.g., an encyclopedia's "Reader's
  Guide" of parts), when a list reads more clearly than prose. Otherwise prefer
  plain paragraphs; no section headings.
- **Neutral, descriptive tone.** No recommendations, no "should," no advocacy or
  evaluative phrasing ("a compelling case," "an important contribution").
- **Past tense, mostly active voice** ("The study evaluated…," "The review
  found…"). No first person.
- **Only information supported by the source.** Do not invent or infer. If the
  design, sample size, or effect sizes are not reported, say so explicitly
  ("The abstract does not report the sample size.").

## Banned words (minimal-adverb rule)

Avoid these and their kin: **significantly, highly, strongly, markedly,
importantly, notably, especially, extremely, very**. Strip intensifiers; let the
facts carry the weight.

## Required methods sentence

Include exactly one methods sentence in this structure:

> The authors used a **[design]** study using **[data]** from
> **[population/time frame]** and analyzed it with **[methods]**.

(Adapt lightly for non-empirical resources — see study-type specifics.)

## What to state

Follow the six-point skeleton in **Purpose**: motivation, the analysis's
objective, key background, the general methodologic approach, the main findings,
and the implications. State the main question and the population/setting concretely
enough to place the work.

## Numbers — flavor, not precision

Give the reader a **flavor of the effect size**, not a statistical readout. A
headline magnitude is exactly right — e.g., *"improved survival by about 35%,"*
*"roughly halved the cost per case,"* *"cut waiting times by a third."*

- **Drop** standard errors, p-values, confidence intervals, test statistics, and
  exhaustive point estimates. The educator deciding whether to include the paper
  does not need them; the reader who does will open the paper.
- **Keep** the one or two numbers that carry the main finding's magnitude, stated
  simply (round, approximate, "about"/"roughly" is fine).
- Never imply more precision than the source supports, and never invent a number.

## Structure

Four paragraphs is the workhorse shape — each its own paragraph, with a blank
line between (this is the readable, paragraphed form the repository uses):

1. **Paragraph 1 — what the study did, standing alone:** one or two narrative
   sentences conveying what this specific analysis did (the lead-with-the-study
   rule above — natural phrasing, never the "The objective was…" formula).
   Nothing else in this paragraph (Sue, 2026-10-08 review: the tile-visible
   opener is its own short paragraph).
2. **Paragraph 2 — motivation and background:** why the paper exists and the
   problem it addresses, with the key background needed to place it (concrete
   context — population, setting, issuing body, time frame).
3. **Paragraph 3 — approach and findings:** the methods sentence (above) giving
   the general methodologic approach, then the main findings — with a **flavor of
   the effect size** (see Numbers), not a statistical readout.
4. **Paragraph 4 — implications:** what the findings mean and the authors'
   conclusion; note a major limitation only when it changes how the takeaway
   should be read.

For a **reference work, book, or conceptual piece**, adapt: Paragraph 1 gives
scope, audience, and contributors; a middle block lays out the structure or
components (prose, or a short enumerated list when clearer); a closing note gives
the organization or how to use it.

## Study-type specifics

- **Trials / cohort / observational:** population, comparator (if any), and the
  main outcome with a flavor of its magnitude (e.g., "about a third lower risk"),
  plus follow-up or time frame.
- **Systematic reviews / meta-analyses:** the type and rough number of included
  studies and the direction/size of the main overall finding — not the pooled
  estimate with its interval.
- **Economic / cost-effectiveness analyses:** perspective and time horizon (if
  stated), and the main economic result as a magnitude an educator can grasp
  (e.g., "cost-effective at common thresholds," "roughly \$1,200 per case
  averted") rather than a precise ICER with its range.
- **Books / conceptual / framework pieces:** scope, target audience, and the
  central concepts or applications (the methods sentence becomes a scope
  sentence).

## Brief description (second, ~50%-shorter version)

After the technical description above, write a **brief description** — a condensed
version about **half the length** of the technical one (target ≈ 50% of its word
count). It is a length variant, not an audience or register change: keep the same
formal, neutral, past-tense voice and the same "flavor, not precision" rule for
numbers.

- **Lead with the study here too:** the brief description's first sentence
  conveys what the study did, in the same narrative style — never the
  "The objective was…" formula.
- **Keep the essential spine only:** the objective/motivation, the general
  approach in a phrase, the headline finding (with effect-size flavor), and the
  core implication. **Drop** secondary detail — extended background, sample
  specifics, secondary outcomes, caveats/limitations, and most numbers beyond the
  one or two that carry the main result.
- **Length:** about half the technical description. If the technical version ran
  ~300 words, the brief runs ~150. One paragraph is usually enough; two at most.
- **Register/numbers:** identical rules to the technical description — neutral,
  past tense, no banned adverbs, rounded effect-size magnitudes only.

### How to derive it

**Condense the technical description you just wrote** — cut it to ~50% while
preserving its spine (motivation/objective → general approach → headline finding
→ core implication). Work from the finished description, not the summary, so the
brief never drifts from the longer version's framing or numbers. Return it as a
single, unlabeled block.

(This "condense-from-the-description" method was chosen over drafting the brief
independently from the summary; it keeps the two descriptions perfectly
consistent.)

## Output

Return only the description text — no preface, no commentary, no label. When both
descriptions are requested, return the technical description first, then the
brief description, clearly separated.
