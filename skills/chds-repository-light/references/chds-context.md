# CHDS Context — Shared Background for All Skills

This file is shared background for the CHDS skills (`chds-paper-summary`,
`chds-repository-entry`, `chds-synthesis`, `chds-teaching-module`). Read it
before doing any CHDS work.

## Who and what

The Center for Health Decision Science (CHDS) at the Harvard T.H. Chan School of
Public Health, directed by Professor Sue Goldie, develops teaching and reference
materials in **decision science**: probability, structuring decision problems
(decision trees, influence diagrams), Bayes' theorem, diagnostic testing,
utilities and preferences, heuristics and biases, and economic evaluation
(cost-effectiveness and benefit-cost analysis), plus advanced topics in
simulation modeling.

Two active efforts consume the outputs of these skills:

1. **The Intro to Decision Science learning laboratory / textbook** — new
   instructional materials built by Sue Goldie and Jacob Jameson, taught roughly
   in the order: introduction to decision science → structuring the decision
   problem (trees, influence diagrams) → Bayes (with probability basics folded
   in) → diagnostic testing (simple dichotomous tests → more complex tests →
   conditional independence). Papers get summarized so they can be *used* —
   pulled into chapters, worked examples, "see an applied example" pull-out
   pages — without anyone re-reading the full paper.

2. **The CHDS repository** — a public, permanently-linked collection of curated
   resources. It is deliberately **not Medline**: it prioritizes open-access
   materials, guidelines and best-practice statements, tutorials, and the big
   organizational reports (WHO, World Bank) that never surface in a literature
   search. Its value is curation — collecting in one place the things teachers
   and practitioners otherwise hunt for organization by organization.

## Who consumes each output

| Output | Consumer | What "good" means |
|---|---|---|
| Extended summary | Sue and Jacob, building teaching materials | Comprehensive enough that they never open the PDF; faithful; captures methods and results precisely |
| Repository description | Public repository visitors | Readable multi-paragraph prose, length set by the resource; salient points only; makes the resource findable and its value obvious |
| Two-liner / four-liner | Annotated bibliographies and reading lists | Citation plus the essence: what it argues, why it's on the list |
| Teaching-utility triage | Sue and Jacob choosing example papers | Answers: is there a tutorial or usable worked example in here, and for which topic/model/disease area? |
| Repository entry (citation, ~200-word description, taxonomy tags, and all backend metadata fields; delivered as a review Word doc + a backend-import CSV row) | Christina, who files/imports but does not judge content | Every tag defensible with a quote; uncertain tags and fields flagged, never guessed; ready to bulk-import |
| Comparative synthesis | Sue preparing a talk, chapter, or meeting | Built only from extended summaries; organized by agreement/difference/unique contribution; ends with implications for the stated purpose |

## Non-negotiable working rules

1. **One paper at a time.** Never load several papers into one working context
   and summarize them together — quality drops sharply. Read one paper with a
   clean context, finish its summary, then move to the next (in Claude Code:
   one subagent per paper; in claude.ai chat: one paper per upload/turn).
   Cross-paper work (synthesis) happens afterward, **from the finished extended
   summaries, never from the raw PDFs together**.

2. **The extended summary is the durable intermediate artifact.** An abstract
   is not a usable input for anything downstream. Work from either the full
   paper or a finished extended summary. Once an extended summary exists, all
   shorter forms (description, four-liner, two-liner) and all syntheses are
   derived from it — the paper does not need to be re-read.

3. **Classify before summarizing.** The first step with any paper is deciding
   what *kind* of paper it is (analysis, guideline, review, perspective,
   primer/tutorial, synthesis report, case). The type determines what the
   summary emphasizes. A CEA has model structure and ICERs; a perspective piece
   has an argument and a framework; forcing one template onto both produces
   summaries that "look fine" but are useless.

4. **Faithfulness over polish.** These summaries substitute for reading the
   paper. Never pad, never invent, never smooth over what the paper actually
   says. Report the paper's own limitations and its stated numbers (with
   denominators and years). If something material is unclear in the source,
   say so rather than guessing.

5. **Respect the filing system.** Christina Fasano maintains file naming and
   placement across the CHDS folders. Never rename or move existing files.
   New outputs go where the user directs (default: the current working
   folder), named per the conventions in each skill.

6. **Every human-facing deliverable is a Word document (.docx).** Sue and
   her staff work in Word — they will never open a markdown file. Markdown
   is allowed only as a temporary intermediate (e.g., before a pandoc
   conversion), and the intermediate must be deleted once the .docx is
   verified. Anything a person will read, review, or file — summaries, tag
   blocks, syntheses, notes, guides — ships as .docx.
