# CHDS Citation Format

Transcribed from the Toolshed `CHDS_Guide_Citations` (Christina Fasano). The
repository uses this house format, which differs from standard journal style —
use it for the `citation` field, not the citation style in a paper's extended
summary. No italics, bold, or underline (except URL hyperlinks and pack titles).

## Overarching rules

- **Authors:** 1 → `Smith JL.` · 2–3 → `Smith JL, Jones BK, Apples M.` · 4+ →
  `Smith JL, Jones BK, Apples M et al.` Editors add `, ed.` / `, eds.`
- **Title:** AP-style **title case** (capitalize words of 4+ letters); use the
  title verbatim.
- **Organizations:** full names, separated by commas, no "and"
  (`United Nations Children's Fund, World Health Organization`). Nuances:
  abbreviate **BMJ** and **NEJM**; write **PLoS** (not PLOS); capitalize the E in
  **PharmacoEconomics**.
- **URL:** prefer the DOI URL; if no URL, use the bare DOI number. Link to the
  splash page (else the PDF). Strip tracking (`?`/`#` tails). No trailing period
  on URLs.
- **Year:** the publication year in the cited source; add the revision year if
  revised after publication.
- **Pages:** complete numbers, not abbreviated (`104-106`, not `104-6`).
- **Spacing:** spaces between year, volume/issue, pages
  (`2015; 372: 104-106`, not `2015;372:104-106`).
- **Open access:** if not open access, add `Not open access.` on a new line after
  the citation (this pairs with the `open_access = 0` backend field).

## Format by resource type

- **Article (print/online):**
  `Author. ArticleTitle. Journal Year; Volume(Issue): Pages. DOI/SplashURL`
  Example: `Irons MB, Nora LM. Maintenance of Certification 2.0 – Strong Start,
  Continued Evolution. NEJM 2015; 372: 104-106. http://www.nejm.org/doi/full/10.1056/NEJMp1409923`
- **Working paper / preprint (not yet published):**
  `Author. Title. Host/Series Year (working paper). URL` — use the host or series
  as the source (e.g., NBER, SSRN, an institutional working-paper series, or the
  target society such as INFORMS). If the manuscript carries only a **placeholder
  DOI** (e.g., `10.1287/xxxx.0000.0000`) or placeholder pagination (`000-000`),
  **omit it** and note "DOI/pages pending" — never print a placeholder. Working
  papers are usually not open access; add the "Not open access." line unless a
  free public copy (SSRN/institutional) exists.
- **Report / Book / full journal issue:**
  `Author. Title. Publisher Year. URL`
  (Book chapter, different authors per chapter: list the chapter author first,
  then `Chapter N: Title. Editors, eds. BookTitle, Edition. Publisher Year:
  Pages. URL`.)
- **Brief / Fact Sheet:** `Title. Identifier (if any). PublishingOrg Year. URL`
  (may append "brief"/"fact sheet" after the title for clarity).
- **News release (web, no author):** `Title. PubOrOrg Year; Mon Day. URL`
- **Newspaper article:** `Author. ArticleTitle. NewsOrg Year; Mon Day. URL`
- **Blog:** `Author (or Title). Title. PubOrOrg Year; Mon Day. URL`
- **Video / Podcast:** `Title. PubOrOrg Year; Mon Day. URL` (append
  "Video"/"Podcast"; if CHDS-made, use CHDS as the org).
- **Infographic / interactive:** `Title. ReportTitle. Org Year. URL` (append
  "Infographic"/"Map").
- **Organization / website:** `Name of Organization. URL` (no year for orgs/web
  portals that update regularly; see the guide's dated exceptions).
- **Data portal:** `DataSetOrPortalTitle. Org Year. URL` (year only if the data
  is for a specific year).
- **Teaching Pack key tile:** `Teaching Pack: Name. Org Year. CollectionURL`
  (italicize the pack name). **Component:** `Title. Teaching Pack: Name. Org
  Year. TileURL`. Resource Packs follow the same pattern with `Resource Pack:`.

## Abbreviations for `source` and `abbreviated_title`

`abbreviated_title` uses the file-naming pattern
`Year_Author_TitleAbbrev_Journal/OrgAbbrev_Type_#pages` (reports/data drop the
author). **Type codes:** A=Article, B=Book, Br=Brief, Bib=Bibliography,
C=Commentary, Ch=Chapter, CS=Case Study, D=Data, Ed=Editorial, ES=Exec Summary,
F=Fact Sheet, G=Guidelines, GL=Glossary, IG=Infographic/Figure, J=Journal,
M=Module, MS=Manuscript, N=News, O=Organization, PPT=PowerPoint, P=Primer,
R=Report, Rv=Review, S=Summary, TOC=Table of Contents, V=Video, WP=Working Paper.

**Common journal/org abbreviations** (from the CHDS filename guide): Annals of
Internal Medicine→`Annal`; Medical Decision Making→`MDM`; Value in Health→`ViH`;
Health Affairs→`HlthAff`; Health Policy and Planning→`HPP`; Health Economics→
`Hlth Econ`; Cost Effectiveness and Resource Allocation→`CEAlloc`; Implementation
Science→`ImpliSci`; PharmacoEconomics→`PharmEcon`; JAMA→`JAMA`; BMJ (any subset)→
`BMJ`; PLOS (any subset)→`PLOS`; Vaccine→`Vax`; Annual Review of Public Health→
`AnnRev`; Disease Control Priorities 3rd ed→`DCP3`; National Academies Press→
`NAP`; INFORMS→`INFORMS`; World Bank Group→`WB`; Center for Health Decision
Science→`CHDS`; Harvard T.H. Chan School of Public Health→`HSPH`.

When a journal is not listed here, use the journal's own standard abbreviation
(the full list lives in the Toolshed `CHDS_Guide_Journals-All`) and flag if
unsure. Note the `source` field usually takes the **journal's fuller name**
(e.g., `PLoS Med`, `BMJ Glob Health`, `Annals of Internal Medicine`), while the
short codes above are for `abbreviated_title`.

## When the DOI is not in the source

Look it up, include it, and append `(DOI externally sourced — verify)` in the
Administrative Evidence and Flags section — never silently assert or drop it.
