# Evidence and Flags — the shared section format

One format, used **identically** in the `chds-paper-summary` Tags section and
the `chds-repository-entry` Word template (Sue + Jacob, 2026-10-08: "there's no
reason why they should be different"). The section is always titled **Evidence
and Flags** — not "Evidence & Flags", not "Tag flags", not a per-skill variant.
Both skills point here; do not restate or fork this format in a skill file.

This section is **content-facing**: it shows Sue/Jacob how the tagging
decisions were made. Administrative items (import conventions, open-access
verification, affiliation checks) never appear here — in the repository entry
they go in the separate **Administrative Evidence and Flags** section.

## The three sub-parts, in order

### 1. Evidence

One line per **non-obvious** tag that was assigned: the tag, a short supporting
quote, and its location in the source.

> - **Microsimulation:** "we used an individual-level state-transition model
>   with 1,000,000 simulated patients" (Methods, p. 4)
> - **Health Systems:** "we estimated aggregate treatment costs borne by state
>   Medicaid programs" (Methods, p. 6)

Obvious tags (a CEA tagged `Cost-Effectiveness Analysis` when the title says
cost-effectiveness analysis) need no line. When in doubt, give the line.

### 2. Considered but not included

The tags that were weighed and ruled out, each with a one-line rationale. This
is the part Sue flagged as the most useful ("it's so good that I can see what
it's thinking") — it shows the reviewer the decisions they might have made
differently, so write it for a reader deciding whether to overrule.

> - **Decision Analysis:** describes a costing framework; no decision model or
>   comparison of strategies.
> - **Chronic Disease/Risk:** sequelae are mentioned but are not a prominent
>   focus of the analysis.

Keep it honest and brief: the genuine near-misses, not every tag in the
taxonomy.

### 3. Flags

Content judgment calls awaiting a human: suspected-but-unsupported tags,
borderline use-vs-about calls, internal inconsistencies in the paper's own
numbers, unresolved taxonomy scope questions.

> - **Evidence Synthesis:** the paper reviews costing methods but conducts no
>   formal synthesis — on the fence; taxonomy scope of this tag is unresolved.
> - Paper reports both "26" and "29" communities (Abstract vs. Methods);
>   descriptions avoid the number.

A flag states **what is uncertain and what would resolve it** — never a silent
fix, never an asserted guess.

## Language rules

Same register as the rest of the deliverable: neutral, specific, complete
sentences or clean fragments; quotes verbatim with locations; no hedging
filler ("it seems possible that perhaps…"). Every line should let the reviewer
act — confirm, overrule, or look it up — without opening the paper first.
