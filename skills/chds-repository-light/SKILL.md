---
name: chds-repository-light
description: >
  The default way to enter a decision-science article into the CHDS
  repository: one Word document with everything the repository needs
  (citation, description, brief description, abstract, correct taxonomy
  tags with evidence, backend fields, CSV row) plus a short background
  and a methods-at-a-glance block, built from one targeted read of the
  paper with no extended summary. Use whenever someone asks to add,
  enter, tag, describe, or prepare an article (or a batch of articles)
  for the CHDS repository, or asks for a "light", "quick", or
  "repository version." Use chds-paper-summary only when a faculty
  member explicitly asks for the full extended summary.
---

# CHDS Repository Entry (Light, the default)

**Audience: staff supervised by faculty.** Whoever enters resources into
the CHDS repository runs this skill. It produces a single Word document
and one CSV row per resource, and is sized so that a staff member on a
standard Claude plan can run a normal week's batch without hitting usage
limits.

**Status: trial, 2026-12-05.** Built from Sue's 2026-12-04 meeting with
Jacob: the full route (extended summary, then repository entry, with a
re-read of the source) costs too much time and model effort for routine
articles, and produces more review work than staff need. This skill
replaces the full route as the default. The full route
(`chds-paper-summary` → `chds-repository-entry`) stays available when
Sue or Jacob ask for it, usually for building teaching materials.

Read `references/chds-context.md` first. These rules still hold:
**evidence or flag, never guess**; controlled vocabulary only; one paper
per clean context; never work from an abstract alone; every human-facing
output is a .docx.

## What "light" changes

| | Full route | Light route (this skill) |
|---|---|---|
| Extended summary | 1,500–3,500+ words, saved as `Summary_*.docx` | **None written, none saved** |
| Reading | Whole paper for the summary, then a second read for the entry | **One targeted read** (Step 1); the methods are read in full |
| Output | Two Word docs (Summary + Repository) | **One Word doc** (Repository) + CSV row |
| Extra content | Full Background, Methods, Results, Strengths, Limitations | Short **Background** and **Methods at a Glance** blocks only |
| Tags, Evidence and Flags | Yes | Yes, same rules and format |

The cut is to reading depth and to the summary. Tags must stay as
accurate as the full route. They depend on the methods (model type,
primary vs secondary data, CEA vs BCA vs cost analysis), so the methods
are never skimmed.

## Files to read (and only these)

- `references/chds-context.md`
- `references/taxonomy.md`
- `references/evidence-and-flags.md`
- `references/description-rules.md`
- `references/citation-format.md`
- `references/backend-fields.md`
- `references/repository-template.md`, the
  **Website** section only, and only when Step 2 item 10 applies.

Do **not** load the `chds-paper-summary` references or exemplars; the
light route does not need them. Where this skill and
`description-rules.md` disagree (paragraph count, length), **this skill
wins** for light entries.

To get the paper's text from a PDF in Claude Code, use
`pdftotext -layout` one page range at a time, so two-column text does
not interleave.

## Workflow

### Step 0: Identify the resource

1. Confirm it is a single article or short paper. If it is a long report
   (WHO, World Bank, a commission) or a book, say so: the light read may
   miss its structure, so flag that a faculty member should decide on
   the full route.
2. Classify the **paper type**: Analysis, Guideline/Best Practice,
   Review, Perspective, Primer/Tutorial, Study Protocol, or
   Framework/Methods. A Synthesis or Landmark Report is handled like a
   long report (item 1). Do not load `paper-types.md`.
3. Decide **general vs teaching resource** (the two RESOURCE TYPE trees
   in the taxonomy).

### Step 1: Targeted read (one pass)

Read **in full**:
- Title, author list with affiliations, abstract.
- Introduction: enough to state the problem and why this paper exists
  (usually the first and last paragraphs).
- **Methods, every word.** This is where the tags come from. Capture:
  design; model type, quoted exactly (decision tree, Markov/state-
  transition, microsimulation, dynamic transmission, optimization; for
  a purely statistical paper, name the statistical method and say "no
  decision-analytic or simulation model"); where the data came from,
  stated plainly: collected for this study (primary), existing data
  (secondary), or the in-between case "secondary analysis of the study
  team's own earlier data"; and the main data sources; population and setting;
  comparators/strategies; for economic evaluations, the perspective,
  time horizon, discount rate, and outcome measure (QALYs, DALYs, net
  benefit, costs only); how uncertainty was handled.
- Conclusion, the first paragraph of the Discussion, and the
  limitations paragraph.

**Skim** (headings, the first sentence of each paragraph, every table
and figure title):
- Results. Take only the one or two headline numbers the description
  needs.
- The rest of the Discussion.

**Note but do not read:** any supplementary appendix, technical
appendix, or online-only material (it goes on the download list in the
document).

**Review articles:** "Methods" means the search and inclusion approach
and the final number of included studies. Do not list the methods of
the included studies.

**Perspective, framework, or guideline papers:** read the argument or
recommendations section in full instead of Results; there may be no
Methods section, which is fine.

If a tag would depend on a section you only skimmed, go back and read
that section, or flag the tag. Never tag from the abstract.

### Step 2: Write the entry

Write in this order, then lay the sections out as in **Document layout**
below.

1. **Citation**: `citation-format.md`. Look up a missing DOI or landing
   URL once; if you cannot confirm open-access status, flag it.
2. **Description**: `description-rules.md`, with one light-route change:
   **three paragraphs** (Sue, 2026-12-05: "in general will be two to
   three"):
   1. What the study did, standing alone (one or two sentences, never
      "The objective was…").
   2. Motivation and background.
   3. The methods sentence, the main finding with a flavor of its size,
      and the implication.
   Usually 200 to 300 words. Every number must come from the paper.
3. **Brief description**: condense the description to about half its
   length, one paragraph.
4. **Abstract**: verbatim, or "No abstract in source."
5. **Background to the problem**: 2 to 4 sentences of context a teacher
   would need to place the paper (disease or policy context, why the
   question matters). Plain prose, no citations.
6. **Methods at a Glance**: the labeled lines in **Document layout**,
   filled from the methods read. Write "Not reported" when the paper
   does not say; never infer. For reviews, perspectives, and guidelines,
   use the alternative lines.
7. **Key findings**: 3 to 5 one-line bullets, each with its number and
   unit where the paper gives one.
8. **Tags**: work through every dimension of `taxonomy.md`, applying
   the **model-subtype rule**, the **scope rule** (purely statistical or
   econometric papers do not get `Mathematical Models`), and the
   **use-vs-about rule**. Methods at a Glance and the tags must agree.
9. **Evidence and Flags**: the shared format exactly (Evidence;
   Considered but not included; Flags). Quote from the sections you
   read, with locations.
10. **Website block**: draft it when any author lists a CHDS or Harvard
    Chan affiliation (40 to 55 words; see the Website section of
    `repository-template.md`). Papers state affiliations, not faculty
    rank, so always add an admin flag: "Confirm <name> is CHDS/Chan
    faculty before publishing." Omit the block when no author lists
    either affiliation.
11. **Supplementary materials**: list every appendix, supplement, data
    file, or code repository the paper mentions, with its link if one is
    given, so staff know what to download. Write "None mentioned" if
    there are none.
12. **Backend metadata** and **Administrative Evidence and Flags**: as
    in `backend-fields.md`. Admin flags are only things staff act on.
13. **CSV row**: the exact header in `backend-fields.md`. The CSV
    `description` is the three-paragraph description, one `<p>…</p>`
    per paragraph.

## Document layout

```
Repository Entry: <FirstAuthor> (<Year>), <short title>          [H1]

Resource type: <general/teaching> (<specific type>) · Paper type: <type>
Light entry (chds-repository-light, 2026-12-05 trial); no extended summary.

Citation                                                         [H2]
Description                                                      [H2]
Brief Description                                                [H2]
Abstract (reference)                                             [H2]
Website (Approaches page)                                        [H2]  only if faculty-authored

Background to the Problem                                        [H2]
Methods at a Glance                                              [H2]
  Analysis:  Design · Model type · Data (primary/secondary; main sources)
             · Population and setting · Comparators · Perspective and time
             horizon (economic evaluations) · Outcome measures
             · Uncertainty analysis
  Review:    Question · Review type and synthesis method (name any
             pooling or statistical model) · Search and inclusion
             · Studies included (N) · How they distribute (methods,
             regions, topics)
  Perspective / Framework / Guideline: Central argument or charge
             · Framework or recommendations (named elements)
             · What it rests on (evidence, experience, issuing body)
Key Findings                                                     [H2]

Tags                                                             [H2]
  RESOURCE TYPE: … · FORMAT: …
  LEARNER LEVEL: … · EDUCATIONAL SETTING: … · TEACHING TOPIC: …   ("—" if not teaching)
  TOPIC: …
  FOCUS: …
  SECTOR: …
  REGION: …
Evidence and Flags                                               [H2]

Supplementary Materials (download list)                          [H2]
Backend Metadata                                                 [H2]
Administrative Evidence and Flags                                [H2]
  (first line: "Generated by chds-repository-light (2026-12-05 trial);
   taxonomy revised 2026-10-08.")
```

Target length: about 2,000 to 2,500 words in total, much of it the
verbatim abstract and the backend fields. The part a reviewer reads
(Background, Methods at a Glance, Key Findings) should stay under about
500 words; if it runs longer it has turned into a summary, so cut it
back.

## Save outputs

- Word: `Repository_<FirstAuthor>_<Year>_<Short_Title>.docx`. Use the
  first author's last name only; add the second author only for
  two-author papers; ASCII-fold diacritics (Schünemann → Schunemann);
  the short title is 3 to 6 words from the paper's title, joined by
  underscores. This matches the full route, so a later full summary
  shares the stem. In Claude Code: write the markdown in this paper's own scratch
  subfolder (`<scratch>/<paper-stem>/`), convert with
  `pandoc <stem>.md --reference-doc="$HOME/chds_reference.docx" -o
  <stem>.docx`, check
  `unzip -p "<stem>.docx" word/document.xml | grep -q 'w:val="Heading2"'`,
  then delete the `.md`. In claude.ai: build the .docx directly with real
  Heading 1/2 styles.
- CSV: one row. A single resource is appended to
  `Repository_Import_<date>.csv`.
- **No `Summary_*` file.**

## Delivery note (short)

Up to three lines per resource: the paper type and resource type, the
tags you are least sure of, and anything else flagged (open access,
supplementary files to download, missing DOI). Do not repeat the
document in chat.

## Batch mode

One subagent per paper, each in its own scratch subfolder, each writing
its CSV row to `<scratch>/<paper-stem>/csv_row.csv` and never to the
shared CSV. The parent merges the rows into
`Repository_Import_<date>.csv` in a stable order, greps each description
for the other papers' distinctive terms to catch cross-contamination,
and reports the combined flags. (Same rules as
`../chds-repository-entry/SKILL.md` → Batch mode.) In claude.ai, do one
paper per turn.

## Quality bar

- No extended summary written or saved; the document says "Light entry."
- Methods read in full; the model type in Methods at a Glance matches
  the TOPIC tags (model-subtype rule applied, or consciously ruled out
  in Considered but not included).
- Primary vs secondary data stated; review articles identified as
  reviews, with no methods breakdown of the included studies.
- Description: three paragraphs, opener alone, methods sentence, no
  banned adverbs, numbers only from the paper. Brief description about
  half its length.
- Supplementary materials section present (items or "None mentioned").
- Every backend field filled or flagged; CSV header exact; tag strings
  verbatim from `taxonomy.md`.
- About 2,000 to 2,500 words, with the reviewer-facing blocks under
  about 500; a real heading outline.
