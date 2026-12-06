---
name: chds-paper-summary
description: >
  Summarize academic papers, reports, and educational materials the CHDS way.
  Use whenever someone asks to summarize a paper (or a batch of papers) for
  CHDS teaching materials, the CHDS repository, a reading list, an annotated
  bibliography, or meeting/talk preparation. Produces the CHDS extended
  summary (the master artifact) and derives shorter forms from it: the
  repository description, the four-liner, the two-liner, and
  the teaching-utility triage. Also assigns the CHDS controlled-vocabulary
  taxonomy tags in the summary itself. Handles "relevance to X" add-on sections.
---

# CHDS Paper Summary

**Audience: trunk skill (both branches).** The extended summary is the
master artifact everything else derives from. Its derivative outputs split
by audience (Sue's 2026-09-22 rule): repository description and web
two-/four-liners are **administrative-facing** (staff can run and use them
independently); the **teaching-utility triage is faculty-facing** — produce
it only for Sue/Jacob, never as part of a staff-run batch, and never let
staff-facing documents mention it.

Read `references/chds-context.md` first for who consumes these outputs and the
non-negotiable working rules. The two that matter most here:

- **One paper at a time.** One paper per clean context, always.
- **Never work from an abstract.** Full paper in, or stop and say the full
  paper is needed.

## Workflow

### Step 0 — Establish the purpose

Ask (or infer from the request) two things before reading:

1. **Which output(s) are needed?** Extended summary, repository description,
   four-liner, two-liner, teaching triage — or several. Default when
   unspecified: extended summary (everything else derives from it).
2. **Is there a relevance lens?** A purpose or audience such as "relevance to
   our Bayes instructional materials," "relevance to Parkinson's disease,"
   "for a talk on the value of decision science." If yes, the extended
   summary gets a final *Relevance to [X]* section, and the user may also want
   2–3 examples of the same methods/ideas applied in other fields.

If the user asks only for a short form (e.g., "give me two-liners for these
five papers"), still produce each one from a full read of its paper — a
two-liner written from an abstract is exactly the failure this skill exists
to prevent. Offer to save the extended summaries produced along the way;
they are reusable assets.

### Step 1 — Classify the paper

Read the paper in full, then classify it using
`references/paper-types.md`. State the classification and one sentence of
justification **in the delivered document, on a line directly under the
title block** (it also drives taxonomy tagging if that skill runs next).
If the paper genuinely straddles two types (common: analysis + methods
tutorial), say so and blend the two lenses. The classification also drives the
taxonomy tagging in Step 2b.

### Step 2 — Write the extended summary

Follow `references/formats-and-style.md` for the section skeleton, bullet
style, and voice, and `references/exemplar-extended-summary.md` for the
target density and quality bar. Apply the type-specific emphasis from
`references/paper-types.md` — this is what makes a CEA summary and a
perspective-piece summary different even though the headers look similar.

When a major block rests on prior work the paper itself cites, reproduce
those source citations (full journal style, from the paper's own reference
list) as an indented sub-list directly under the block — see "Carry the
paper's own citations under major blocks" in `formats-and-style.md`. Major
blocks only; do not footnote every parenthetical.

Core skeleton (adapt per type; see formats file):

1. Title block — "Paper Summary: Author (Year)" + prepared-for line if a
   relevance lens applies
2. Citation
3. Objectives
4. Background
5. Motivation — why *this* paper exists (distinct from Background; see
   formats file)
6. Methods (→ Approach for perspectives; adapt per type)
7. Results
8. Main Messages
9. Strengths
10. Limitations
11. Relevance to [X] — only when a lens was requested
12. Tags — CHDS controlled-vocabulary taxonomy tags (always; see Step 2b)

Keep **Objectives**, **Background**, and **Motivation** distinct:
Objectives = *what* the paper set out to do; Background = the *state of the
field* / problem context (external to the authors); Motivation = *why the
authors wrote this paper* — the specific gap, tension, or opportunity they
are responding to, and in one line what the paper fundamentally *is*.

### Step 2b — Tag the paper (controlled vocabulary)

Assign the CHDS taxonomy tags in the summary itself, as a final **Tags**
section. Work dimension by dimension through `references/taxonomy.md` (the same
canonical vocabulary the repository skill uses): TOPIC (with the **model-subtype
rule** — any resource *using* a model gets `Mathematical Models` **plus** the
specific subtype), FOCUS, SECTOR, REGION, RESOURCE TYPE, FORMAT, and — for
teaching resources — LEARNER LEVEL, EDUCATIONAL SETTING, TEACHING TOPIC. Apply
the **use-vs-about rule** and **evidence-or-flag, never guess**: every non-obvious
tag needs a short supporting quote (with location); anything you suspect but
cannot support is flagged, never asserted. Render the Tags block in the same
one-line-per-dimension layout the repository entry uses, keeping the
teaching-only dimension lines (mark `—` for non-teaching resources), and follow
it with an **Evidence and Flags** section in the shared format of
`references/evidence-and-flags.md` (Evidence; Considered but not included;
Flags) — the **identical** section the repository entry carries, so the two
outputs never diverge.

These tags are the same ones `chds-repository-entry` needs; when that skill runs
next it **verifies and refines** them against a re-read of the source rather than
starting from scratch.

### Step 3 — Derive shorter forms (as requested)

From the finished extended summary — do not re-read the paper:

- **Repository description**: readable multi-paragraph prose, length set by the
  resource (typically ~200–350 words, not a hard count), per the canonical rules
  in `references/description-rules.md` (neutral tone,
  methods sentence, no banned adverbs). For a repository-bound resource, prefer
  running `chds-repository-entry`, which produces this plus the citation, tags,
  and backend fields.
- **Four-liner**: citation + ~3–5 sentences (Brief Guide register).
- **Two-liner**: citation + 2 sentences.
- **Teaching-utility triage**: the short structured form in
  `references/formats-and-style.md` — used when the question is "should this
  paper be a teaching example?", not "what does this paper say?".
  Exception to the derive-from-summary rule: triage needs page-level
  pointers ("worked example, pp. 4–6") that summaries don't carry, so write
  the triage **in the same session as the full read**. If only a summary is
  available later, produce the triage without page pointers and say so.

### Step 4 — Save outputs

- One file per paper: `Summary_<FirstAuthor>_<Year>_<Short_Title>.docx`.
  Naming rules: last name of the first author only; add the second author's
  name only for two-author papers (matching the existing
  `Summary_Shiffman_Smith_2007_Framework_Maternal_Mortality.docx`); three or
  more authors → first author alone. ASCII-fold diacritics in filenames
  (Schünemann → Schunemann). Short forms for the same paper go in the same
  file, after the extended summary, under clearly labeled headings — unless
  the user wants a combined reading-list document across papers.
- In Claude Code: write markdown with the **same filename stem** as the
  target docx, following the Word-structure rules in
  `references/formats-and-style.md` (title = `#`, sections = `##`,
  sub-clusters = `###`, bold lead-in bullets, blank lines around every
  heading and list). Convert with `pandoc <stem>.md -o <stem>.docx`, then
  **verify the outline rendered** — confirm the .docx has real Word heading
  styles (the `unzip … grep Heading2` check in formats-and-style.md), not a
  flat wall of body text. Only once the outline checks out, **delete the
  .md** — Sue and staff work only in Word, and stray markdown files clutter
  their folders. In claude.ai: create the .docx directly with real Word
  heading styles (Heading 1/2/3), never bold paragraphs standing in for
  headings.
- Tell the user the classification you chose and anything you were unsure
  about (a number you could not verify, a section of the PDF that was
  unreadable) — flags, not silent fixes.

## Batch mode (multiple papers)

Never summarize two papers in one context. In Claude Code, launch one
subagent per paper; each subagent reads this skill, reads its one PDF, and
writes its one summary file. The parent collects results and reports. In
claude.ai chat, do papers strictly one per turn, finishing each summary
before the next upload. After a batch, offer the `chds-synthesis` skill if a
cross-paper comparison would serve the user's purpose.

## Quality bar (check before delivering)

- Every section of the skeleton present (or consciously adapted per type).
- Numbers carry denominators, years, and units; no number appears that is
  not in the paper.
- Major blocks that rest on the paper's cited prior work carry those source
  citations (full journal style) as an indented sub-list beneath them — the
  citation trail is preserved without over-citing every parenthetical.
- Bullets have **bolded lead-in phrases** followed by a colon.
- The summary is self-contained: a reader who will never open the PDF can
  cite it, teach from it, and know its weaknesses.
- Repository description reads as multiple paragraphs (length set by the
  resource, not a hard count) with the methods sentence and no banned adverbs
  (per `references/description-rules.md`).
- A **Tags** section is present with controlled-vocabulary taxonomy tags across
  every dimension (model subtype included for any modeling resource), each
  non-obvious tag backed by an evidence quote and uncertain ones flagged, verbatim
  from `references/taxonomy.md`.
- The delivered .docx has a real heading outline (H1 title, H2 sections, H3
  sub-clusters) — an open-and-skim in Word shows structure, not a flat wall
  of bold text.
- Nothing invented, nothing smoothed over.
