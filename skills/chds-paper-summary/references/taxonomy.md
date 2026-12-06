# CHDS Repository Taxonomy (Controlled Vocabulary)

Transcribed from `CHDS_Summary_Taxonomy.docx` (last updated by Christina
Fasano, Nov 21 2023), **revised 2026-10-08 from the Sue+Jacob taxonomy
meeting** (decisions logged in `CHDS/Documentation/Taxonomy_Decisions`).
Sue and Jacob own this taxonomy; they are the review channel for changes.
`*` = tag exists but is not visible on the repository front-end. Items marked
**[confirm with Sue]** are still awaiting her call.

Use tags exactly as written. Multiple tags per dimension are normal.

---

## RESOURCE TYPE

**Priority note:** This dimension defines what the repository *is*. It
favors the things a Medline search won't surface: guidelines, reviews,
organizational reports, tools. Articles are allowed but the repository must
not become a general article index.

General Resources:
- Review
- Guidelines
- Organization (sub: Society*, Academic*, Foundation*)
- Journal*
- Report
- Data
- Book
- Article
- Working Paper
- Editorial
- News
- Tool
- Fact Sheet*
- Brief

**Gap [confirm with Sue]:** `Brief/Perspective` exists only under Teaching
Resources, so a perspective/commentary *journal article* has no dedicated
tag under General Resources — `Article` (or `Editorial`) is the only fit.
Tag `Article` and flag until Sue decides whether to add a General
`Perspective` type.

Teaching Resources:
- Tools/Models
- Lesson/Module
- Online Learning
- Brief/Perspective
- Resource Portal
- Tutorial/Primer
- Resource Pack (sub: Resource Collection)
- Teaching Pack
- Teaching Material* (sub: Instructor Note*, Student Note*, Glossary*,
  Exercise*, Bibliography*, Slides*, Video*)
- Working Paper

## FORMAT

- Publication
- Interactive
- Web Portal
- Multimedia
- Podcast
- Video
- Graphics*

## LEARNER LEVEL (teaching resources only)

Middle School · High School · College · Graduate · Doctoral · Professional

**[confirm with Sue]** — possibly one of the underused dimensions; keep
tagging (it costs nothing) but don't agonize over borderline calls.

## TEACHING TOPIC (teaching resources only)

Critical Thinking/Analysis · Conceptual Mapping · Decision
Making/Leadership · Graphics/Visualization · Policy Translation ·
Quantitative Literacy · Instructional Design · Pedagogy · Assessment*

**[confirm with Sue]** — likely underused; same guidance as Learner Level.

## EDUCATIONAL SETTING* (all hidden)

Classroom* · Online* · Hybrid*

**[confirm with Sue]** — candidate for removal ("you can use anything for
everything"). Skip unless clearly stated in the material.

## TOPIC — the decision-science content. HIGHEST PRIORITY DIMENSION.

Theory and Concepts:
- Decision Theory
- Decision Psychology
- Probability/Bayes
- Preferences/Values
- Priority Setting/Ethics

Models and Tools:
- Mathematical Models          ← never sufficient alone for a paper using a model
- State-Transition             ← Markov cohort models
- Dynamic Transmission         ← infection-spread models with force of infection
- Microsimulation              ← individual-level simulation
- Optimization Models          ← mathematical programming (linear/integer
                                 programming, constrained optimization — e.g., a
                                 benefits-package optimization); usually pairs
                                 with `Operations Research`. Added 2026-10-08
                                 (Jiao gap); wording is Jacob's to refine.
- Calibration/Validation       ← papers about, or with substantial, calibration/validation work
- Dynamic Simulation           ← **[confirm with Sue]** undefined vs. Dynamic
                                 Transmission (system dynamics? non-infectious
                                 dynamic models?); flag rather than use until defined

**The model-subtype rule:** any paper *using* a model gets `Mathematical
Models` *plus* the specific subtype(s), quoted from the methods. This is
the tag failure Sue called out explicitly: "If a model was a dynamic
transmission model, the paper should be labeled that. Then if the teacher's
trying to find examples of that, they can find it. No one's tagging them
the right way." Papers *about* modeling (reviews of modeling practice,
modeling guidelines) get `Mathematical Models` without a subtype unless
they focus on one.

**Scope — decision-analytic/simulation models only (decided 2026-10-08).**
`Mathematical Models` and its subtypes are for *decision-science* models:
decision trees, state-transition/Markov, microsimulation, dynamic transmission,
optimization/mathematical-programming models — **including simple static
models** (Sue: the generic description is made for simple models; a simple
multiplication model still counts). A paper whose quantitative machinery is
**purely statistical/econometric** (regression, instrumental variables/2SLS,
difference-in-differences, Bayesian meta-analysis, other estimation methods)
does **not** get `Mathematical Models` — e.g., a regression valuation study
(Al Rabayah), an observational regression analysis (Thompson), or a Bayesian
meta-analysis (Swartwood). Flag only genuine hybrids (a paper that embeds a
statistical model inside a decision model), noting why.

Methods and Metrics:
- Costing Methods              ← papers about HOW to cost (methods, frameworks,
                                 costing guidance) — not every paper that
                                 reports costs
- Health Outcomes              ← **RESERVED (2026-10-08)** for papers whose
                                 reported outcomes are health outcomes ONLY (no
                                 costs) — e.g., a mortality-projection or
                                 health-impact paper. A CEA reports health and
                                 cost outcomes by construction and does NOT get
                                 this tag. Borderline (paper reports both but
                                 health outcomes are the point) → flag.
- Evidence Synthesis           ← **defined 2026-10-08:** the paper IS a
                                 synthesis — systematic review, meta-analysis,
                                 scoping review, or a major narrative review
                                 that synthesizes a literature, even without
                                 pooled calculations. A paper that merely CITES
                                 others' reviews and uses their numbers is not
                                 an evidence synthesis.
- Test Performance
- Value of Information

**Use-vs-about rule for all method tags:** tag a method only if the paper
is *about* it or uses it centrally and teachably. Routine incidental use
(a CEA that happens to use a GLM for cost extrapolation) earns no method
tag. Borderline → flag.

Approaches and Applications:
- Decision Analysis
- Risk Analysis
- Benefit-Cost Analysis
- Cost-Effectiveness Analysis
- Cost Analysis                ← **added 2026-10-08.** Cost-of-illness,
                                 burden-of-disease costing, budget-impact, and
                                 cost-offset analyses — the paper QUANTIFIES
                                 costs as its analysis (without the full CEA/BCA
                                 apparatus). Distinct from `Costing Methods`
                                 (how to cost). Examples: a national economic-
                                 burden study (Siebert COIN), an elimination
                                 campaign's cost offsets (Chhatwal HepC).
- Technology Assessment
- Operations Research

## FOCUS — the substantive application area. HIGH PRIORITY.

Infectious Diseases · Maternal/Reproductive Health · Child/Nutrition ·
Chronic Disease/Risk · Mental Health · Injuries/Accidents · Social
Determinants/Equity · Environmental Health · Health Systems ·
Policy/Regulation · Global Governance · Clinical Care

**Why it matters:** teachers use FOCUS to escape the default examples —
"let me get an example in maternal health, or in chronic disease" instead
of yet another HIV/TB/breast-cancer case.

**Social Determinants/Equity (renamed 2026-10-08, was `Social Determinants`):**
equity is in the name because the repository audience does not automatically
read "social determinants" as equity. Tag it for papers doing **stratified or
distributional analyses** — by income, wealth, geography, sex, or other
markers of advantage — and for equity-focused analyses (extended CEAs,
financial-risk-protection work, benefits-package equity cases like Assebe
Ethiopia). Many papers do this implicitly; look for the distributional
analysis, not the phrase "social determinants."

**Health Systems (expanded 2026-10-08).** A health system comprises its
**functions/building blocks** — workforce; facilities and infrastructure;
**financing**; stewardship/governance; information systems; medicines and
technologies — and its **objectives**: improving health and its distribution,
meeting people's needs and preferences for care, and providing financial risk
protection from catastrophic expenses. A paper about delivering or paying for
care **within a system** gets `Health Systems` — including system-level
financing and cost-of-disease work (e.g., the national cost of eliminating
hepatitis C). Sector-level framing (what a disease costs a payer or country)
is a Health Systems signal even when no clinic is in sight.

**Clinical Care vs Health Systems:** `Clinical Care` is for patient-level
decisions — what to do for this patient (treatment choice, testing strategy,
care pathways clinicians act on). The two co-occur legitimately: an analysis
of antidepressant choice is Clinical Care (doctors deciding for patients) and
may also be Health Systems if it aggregates system costs. A paper where no one
ever sees a patient (burden projections, system financing) is Health Systems
without Clinical Care.

**Scope rule for reviews/syntheses:** tag the resource's own subject
(e.g., `Health Systems` for a review of health-system economic
evaluations); add application areas of the *included* studies only when
they dominate the content enough that a teacher searching that area would
want the review (with evidence quote) — otherwise flag.

## SECTOR — reserved for true non-health examples (rule inverted 2026-10-08).

Business/Industry · Climate/Environment · Culture/Society ·
Economics/Finance · Energy/Engineering · Education/Labor ·
Food/Agriculture · Government/Law · Health/Medicine · Military/Defense ·
Science/Technology

**The rule:** SECTOR tags are **saved for true examples outside the health
sector** — the military decision-analysis paper, the school-feeding/education
analysis, the wildfire-evacuation example. That is what makes them findable
for teaching ("there's a lot of great decision science stuff that's not in
health"). **Do NOT tag health papers `Health/Medicine` by default** — the
repository is health-focused by definition, so the tag adds nothing and buries
the real sector examples.

**One exception:** `Economics/Finance` may be tagged on analyses **aimed at a
finance-ministry audience** — extended CEAs with financial-risk-protection
outcomes, benefits-package analyses for ministries of finance. The sector tag
here signals the audience. A paper merely including costs is NOT
Economics/Finance (that would be everything).

## REGION

Global · Sub-Saharan Africa · North America · Middle East & North Africa ·
Latin America & Caribbean · Europe · Asia & Pacific · Oceania

Tag by the setting of the analysis/content, not the authors' institutions.
**Tie-break rule:** settings spanning more than three regions (or an
explicitly global scope, e.g. "105 LMICs") → `Global` alone; three or
fewer regions → enumerate them. A brief in-text example (one paragraph on
Brazil) does not earn a region tag.
