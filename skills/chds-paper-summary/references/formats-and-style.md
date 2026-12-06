# Output Formats and House Style

Four output formats plus one add-on. Everything except the teaching triage
derives from the extended summary.

---

## 1. Extended summary (the master artifact)

**Purpose:** lets Sue and Jacob use a paper — teach from it, cite it, pull it
into a chapter — without reading it. Comprehensive beats concise here.
Typical length 1,500–3,500 words depending on paper density.

**Skeleton** (adapt per paper type — see `paper-types.md`):

```
Paper Summary: <FirstAuthor> [& SecondAuthor | et al.] (<Year>)
  (two authors → "Shiffman & Smith"; three or more → "Hendrix et al.")
[Prepared for <purpose/audience> — only when a relevance lens applies]
Paper type: <classification from paper-types.md> — <one-sentence justification>

Citation
  Full citation, journal style: Authors. Title. Journal. Year;Vol(Issue):Pages. DOI.
  E-locator journals (BMJ Glob Health, PLOS, eClinMed): use the journal's
  own "to cite" block, e.g. 2022;7:e007392. If the PDF prints no DOI, look
  it up and append "(DOI externally sourced — verify)" rather than omitting
  or silently asserting it.

Objectives
  What the paper set out to do, as stated — usually 2–4 bullets.

Background
  The *state of the field* the paper enters: the problem and its context,
  definitions the paper introduces, theoretical or policy grounding. This is
  external context — what a reader needs to know regardless of the authors'
  intentions. Use bolded-lead-in bullets, grouped under short sub-headers
  when the material warrants it. Keep the authors' *reason for writing* out
  of here — that goes in Motivation.

Motivation
  Why *this* paper exists — the payload that answers "why write this paper,
  and what is it?" Distinct from both Objectives (what the paper set out to
  do) and Background (the external context). Capture:
  - the specific gap, tension, frustration, or opportunity the authors are
    responding to (what was missing or wrong that made the paper necessary);
  - what prompted it now, if the paper says (a workshop, a commission, a
    policy window, a recurring failure);
  - one crisp line naming what the paper fundamentally *is* — its genre and
    central move (a new framework, a call to action, a reframing, a
    synthesis, a warning, a reference case).
  Two to four bullets or a short paragraph. A reader should finish Motivation
  knowing the itch the authors were scratching and the contribution they
  claim, before reaching Methods. If the paper never states its motivation
  explicitly, infer it from the framing and say it is inferred — do not
  invent a backstory.

Methods
  Type-specific (see paper-types.md). Include the paper's own stated
  limitations of method here or in Limitations, not both.

Results
  The substance. Reproduce framework elements, factor lists, and key numbers
  faithfully. Sub-headers for major result clusters. This is normally the
  longest section.

Main Messages
  4–6 bullets: what the reader should retain. Not a restatement of results —
  the takeaways.

Strengths
  Honest assessment: contribution, rigor, data quality, transparency.

Limitations
  Equally honest: the paper's own acknowledged limits plus ones the authors
  did not acknowledge. Never omit this section to be polite.

Relevance to <X>          [only when requested]
  How the paper's findings/framework apply to the stated purpose or
  audience. Concrete and specific — actionable points, not "this may be
  relevant." When asked, add 2–3 examples of the same ideas applied in
  other fields.

Tags                      [always]
  CHDS controlled-vocabulary taxonomy tags — see "Tags section" below.
```

**Bullet style** — the signature CHDS pattern, used throughout Background /
Methods / Results / Strengths / Limitations:

> **Bolded lead-in phrase:** followed by one to three complete sentences of
> substance. The lead-in names the point; the sentences deliver it.

Example (from the gold-standard Shiffman & Smith summary):

> **Fragmented policy community:** Since the start of the initiative, the
> policy community has been divided over intervention strategy, which has
> affected its credibility. Debates between proponents of traditional birth
> attendants, skilled attendance, and emergency obstetric care became deeply
> personal and entrenched.

**Carry the paper's own citations under major blocks.** When a major block
of the summary rests on prior work that *the paper itself cites*, reproduce
those source citations immediately below the block, so the summary preserves
the trail to the primary literature (a downstream teaching resource or
chapter can then pull the original sources without re-reading the paper).

- **Where:** the load-bearing analytical blocks — key Background claims,
  the Methods' data/parameter sources, and Results attributed to prior
  literature. **Not** the paper's own new findings, definitions, or generic
  mentions. Restraint is the point: do not reproduce the whole bibliography
  or footnote every parenthetical — only the works a block genuinely rests
  on (usually 1–3).
- **Form:** full journal citation taken from the paper's *own reference
  list*, matched by the in-text marker, in the same journal-abbreviated
  style used for the paper's Citation (Authors. Title. Journal.
  Year;Vol(Issue):Pages. DOI when the paper gives one). If a block leans on
  many works ("numerous studies [12–20]"), give the 2–3 most load-bearing
  and add "among others" rather than listing all.
- **Rendering:** nest the sources under the block as an indented sub-list so
  they read as subordinate, not as new body bullets:

> **Lower comparative severity:** Maternal deaths (estimated at 529,000
> annually for 2000) are far below deaths from HIV/AIDS (2.9M), tuberculosis
> (1.6M), and malaria (1M).
> - *Sources:* Hill K, Thomas K, AbouZahr C, et al. Estimates of maternal
>   mortality worldwide 1990–2005. Lancet. 2007;370(9595):1311–19.
> - WHO. The World Health Report 2005. Geneva: WHO; 2005.

In markdown, that is a nested (indented) bullet list under the block's
bullet; it renders as an indented sub-list in Word. If a citation appears in
the paper but is missing from its reference list, note "(reference not in
paper's list — verify)" rather than inventing the details.

**Tags section.** Close the extended summary with the CHDS controlled-vocabulary
tags, drawn dimension by dimension from `taxonomy.md` (the canonical
vocabulary shared with `chds-repository-entry`). Use the tag strings **exactly**
as written there. Render one dimension per line, keeping the teaching-only lines
(mark `—` for a non-teaching resource):

> TOPIC: <tags>  ·  FOCUS: <tags>  ·  SECTOR: <tags>  ·  REGION: <tags>
> RESOURCE TYPE: <general and/or teaching type>  ·  FORMAT: <tag>
> LEARNER LEVEL: <tags or —>  ·  EDUCATIONAL SETTING: <tags or —>  ·
> TEACHING TOPIC: <tags or —>

Rules: the **model-subtype rule** (any resource *using* a model gets
`Mathematical Models` **plus** the specific subtype, quoted from the methods);
the **use-vs-about rule** (tag a method only if the resource is *about* it or
uses it centrally); and **evidence or flag, never guess**.

**Directly beneath the tag block, add an "Evidence and Flags" section in the
shared format** — `evidence-and-flags.md` is the single source of
truth (Evidence: quote + location per non-obvious tag; Considered but not
included: ruled-out tags with one-line rationale; Flags: content judgment calls
for review). The repository entry uses the **identical** section, so getting it
right here saves that step downstream and the two outputs never diverge.

## 2. Repository description

**Purpose:** the public-facing entry in the CHDS repository.

**Canonical rules live in the `chds-repository-entry` skill**
(`references/description-rules.md`) — that skill owns the repository
description. Follow those rules here so the two never diverge:

- **Lead with what the study did (Sue, 2026-10-08):** website visitors
  hovering over a tile see only the first 2–3 sentences, so what the study
  did must land in the first sentence or two — in natural narrative phrasing
  ("This study examined…", "The authors projected…"), **never** the formula
  "The objective of this analysis was to…". Placement rule, not a template.
  Applies to **both** the technical description and the brief description.
  In the technical description the opener **stands alone as its own first
  paragraph** (Sue's 2026-10-08 review edit); the brief description stays a
  single paragraph.
- **Length follows the resource** (typically ~200–350 words) — not a hard count;
  never pad or truncate. Real repository entries are not capped at 200 words.
- **Readable multiple paragraphs**, not one dense block (usually four: the
  standalone opener; motivation/background; methods + findings;
  interpretation + limitations). Reference works
  may use a short enumerated list for their structure.
- **Neutral, descriptive, past tense, active voice.** No recommendations, no
  advocacy, no first person, no hype adjectives.
- **Minimal adverbs** — avoid *significantly, highly, strongly, markedly,
  importantly, notably, especially, extremely, very*.
- **Include the methods sentence:** "The authors used a [design] study using
  [data] from [population/time frame] and analyzed it with [methods]."
- State the question, population/setting, key findings (with numbers/units),
  and the main limitations. Flag anything the source does not report.

When a resource is headed for the repository, prefer running
`chds-repository-entry`, which produces this description plus the citation,
tags, and backend fields in one pass.

## 3. Four-liner (Brief Guide register)

**Purpose (per Sue, 2026-09-22):** the CHDS website — sections that feature
an article by a CHDS faculty member or affiliated faculty member — and any
other place an ultrashort description is needed. Keep them very simple:
*this is what was done*, in a few lines. It is fine to generate one for
every paper; where they get used (and who counts as "affiliated") is
decided by staff afterward.

**Not their job:** student-facing course materials. What Sue highlights in
a syllabus or lesson plan is different from a web liner — course-facing
annotations come from the separate, faculty-run annotated-bibliography
skill (`chds-annotated-bibliography`), which knows the course context.

**Form:** citation line, then ~3–5 sentences. The register of the CHDS
"Reading List — Quick Guide": first sentence says what the paper *is* (its
place in the literature), the middle delivers its key move or finding with
one memorable concrete detail, the last sentence says why it's on the list
or what it's essential background for. Sentence fragments acceptable in
the first sentence ("The paper that names the representativeness
heuristic..."). No bullets.

Example from the gold standard:

> **Judgment under Uncertainty: Heuristics and Biases**
> Tversky A, Kahneman D. *Science* 1974; 185: 1124–1131.
> The field's most-cited synthesis and the centerpiece of the module. Lays
> out three heuristics — representativeness, availability, and
> anchoring-and-adjustment — and the systematic errors each produces, from
> base-rate neglect to misjudged regression to the mean. Its lasting
> message: these are features of normal cognition, and experts show them too.

## 4. Two-liner

Same register, compressed to two sentences: what it is + why it matters.
Citation line still included.

## 5. Teaching-utility triage

**Purpose:** deciding whether a paper becomes a *teaching example* — used
when triaging a pile of candidate papers for a unit (e.g., "which of these
Bayes papers should we use?"). It is an assessment, not a summary.

**Form** (short — half a page maximum):

```
Teaching Triage: <FirstAuthor> (<Year>) — <short title>
Citation: ...
Paper type: <from paper-types.md>
Topic fit: <which unit/topic: Bayes, testing, trees, heuristics, CEA, ...>
Contains a tutorial?           Yes/No — <what and where, e.g. "step-by-step
                               worked example of test-threshold calculation,
                               pp. 4–6">
Usable worked example?         Yes/No — <disease area, data availability,
                               whether numbers are simple enough for class>
Model type (if any):           <exact term: decision tree, Markov cohort,
                               microsimulation, dynamic transmission, ...>
Disease area / sector:         <e.g., maternal health / health; wildfire
                               evacuation / climate>
Learner level:                 <college / graduate / doctoral / professional>
Verdict: <2–3 sentences: use it, skip it, or use one figure/example from
         it — and for what>
```

The disease-area line matters: CHDS actively seeks examples outside the
usual HIV/TB/breast-cancer set, and non-health sector examples are
explicitly welcome.

---

## House style (all formats)

- **Faithful numbers:** every figure carries its unit, denominator, and year
  as given in the paper. If the paper is ambiguous, flag it — don't resolve
  it silently.
- **Spelling:** follow the paper's spelling for quoted terms; otherwise
  American English.
- **Terms defined at first use** in plain language, especially in outputs
  that staff or students will read.
- **No invented content.** If a section of the skeleton has nothing real to
  fill it (a commentary with no methods), adapt the skeleton — never pad.
- **Citations:** journal-abbreviated style with volume/pages and DOI when
  available, matching the existing summary docs.

---

## Word document structure (making the .docx format correctly)

Every deliverable is a .docx Sue opens in Word, so it must have a real
**heading outline**, not a wall of bold body text. The Word formatting is
only as good as the markdown pandoc converts — author the markdown to these
rules so the outline survives conversion:

- **Title** (`Paper Summary: Author (Year)`) → a single `#` (Heading 1),
  once at the top.
- **Prepared-for line and Paper type line** → plain paragraphs directly
  under the title (no heading, no bullet).
- **Section headers** (Citation, Objectives, Background, Methods, Results,
  Main Messages, Strengths, Limitations, Relevance to X, Tags) → `##` (Heading 2).
- **Sub-cluster headers inside a section** (e.g., Results clusters like
  "Base-case cost-effectiveness", or the Background sub-headers shown italic
  in the exemplar) → `###` (Heading 3). Do **not** write these as bold or
  plain paragraphs — that is the most common regression and it flattens the
  outline (a sub-header that lands as body text is invisible in Word's
  navigation pane).
- **Bold lead-in bullets** → `- **Lead-in:** sentence.` (hyphen bullet,
  bold phrase, colon, then the sentences).
- **Blank line before and after every heading and every list** — pandoc
  silently drops heading/list formatting when this is missing.
- No manual numbering of headings; let Word's outline carry the structure.

**After converting, verify the outline rendered — not just that the file
exists:**

```
pandoc "<stem>.md" -o "<stem>.docx"
unzip -p "<stem>.docx" word/document.xml | grep -q 'w:val="Heading2"' \
  && echo "headings OK" || echo "NO HEADINGS — fix the markdown, reconvert"
```

If the check fails, or a section/sub-header you wrote landed as body text,
the markdown headings were malformed — fix them and reconvert **before**
deleting the .md. In claude.ai, apply the same structure with real Word
heading styles (Heading 1 / 2 / 3), never bold paragraphs standing in for
headings.
