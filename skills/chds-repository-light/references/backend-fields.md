# Backend Import Fields (CSV schema)

The repository's bulk-import schema, transcribed from the Toolshed
`CHDS_Template_Backend Import.csv`. The CSV output must use this **exact header,
in this order**:

```
title,import_id,abbreviated_title,year,date,publication_date,source,pages,minutes,description,citation,abstract,notes,show_on_search,open_access,link_to_pdf,link_to_url,video_link,created_at,deleted_at,link_icon,format,general_resource_type,educational_resource_type,educational_level,educational_environment,educational_topic,regions,topics,foci,sectors
```

One row per resource. Quote any field containing a comma. Leave a field empty
(not "N/A") when it does not apply; record every *uncertain* field in the Word
doc's **Administrative Evidence and Flags** section (backend/import items live
there, not in the content-facing Evidence and Flags).

**Batch rule:** subagents never write to the shared import CSV — each writes
its single row (no header) to its own scratch subfolder
(`<scratch>/<paper-stem>/csv_row.csv`); the parent merges header + rows
sequentially after all subagents finish. See SKILL.md "Batch mode".

## Field-by-field

| Field | Fill from | Notes |
|---|---|---|
| `title` | source | Full title, verbatim (AP title case as it appears). Required. |
| `import_id` | — | **Leave blank; flag.** Backend/Christina assigns (e.g., `chds_3866`). |
| `abbreviated_title` | source | **Ambiguous — flag.** The one backend sample row uses a short **display title** (e.g., "The Ecosystem of Health Decision Making"), but the field name suggests the filename-style code (`Year_Author_TitleAbbrev_Journal_Type_#pp`, see citation-format.md). Default to a short **display title** and flag for Christina to confirm which she wants. Required. |
| `year` | source | Publication year. |
| `date` | — | Usually blank (admin timestamp). |
| `publication_date` | source | Full publication date if known. |
| `source` | source | Journal/organization (use CHDS abbreviation for the short forms). |
| `pages` | source | Complete page range. For **e-locator journals** (PLOS, BMJ Glob Health, eLife, etc.) there is no range — use the e-locator (e.g., `e1004155`, `e007392`). Working papers/preprints: leave blank and flag. |
| `minutes` | source | **Video/audio only.** Runtime. |
| `description` | summary + source | The **technical** description per `description-rules.md` (multi-paragraph, length set by the resource, methods sentence, no banned adverbs), drafted from the extended summary and verified against the source. The separate **brief** description (~50% shorter) is Word-only, not a CSV field (flag if CHDS wants it stored). |
| `citation` | source | Per `citation-format.md` (CHDS house style). |
| `abstract` | source | The source's abstract, verbatim; blank + flag if none. |
| `notes` | this skill | Carry the evidence/flag summary here (or leave for admin). |
| `show_on_search` | convention | Default `1` (**confirm value with Christina**). |
| `open_access` | source | `1` open / `0` closed. `0` → add "Not open access." to citation. |
| `link_to_pdf` | source | Direct PDF URL (tracking stripped). |
| `link_to_url` | source | Splash/landing URL. |
| `video_link` | source | Video URL if applicable. |
| `created_at` | — | Blank (admin). |
| `deleted_at` | — | Blank (admin). |
| `link_icon` | — | Blank unless specified (admin). |
| `format` | tags | One of: Publication, Interactive, Web Portal, Multimedia, Podcast, Video, Graphics. |
| `general_resource_type` | tags | RESOURCE TYPE (General tree) — e.g., Article, Review, Guidelines, Report, Book, Working Paper, Editorial, Tool, Brief, Data, News, Organization, Journal, Fact Sheet. |
| `educational_resource_type` | tags | RESOURCE TYPE (Teaching tree) — e.g., Tutorial/Primer, Lesson/Module, Tools/Models, Brief/Perspective, Resource/Teaching Pack, etc. **Teaching resources only.** |
| `educational_level` | tags | LEARNER LEVEL. Teaching resources only. |
| `educational_environment` | tags | EDUCATIONAL SETTING (Classroom/Online/Hybrid). Teaching resources only; often blank. |
| `educational_topic` | tags | TEACHING TOPIC. Teaching resources only. |
| `regions` | tags | REGION(s). |
| `topics` | tags | TOPIC(s) — include the model subtype for any modeling resource. |
| `foci` | tags | FOCUS area(s). |
| `sectors` | tags | SECTOR(s). |

## General vs teaching resource

Decide first (per `taxonomy.md`'s two RESOURCE TYPE trees). A **general resource**
(most journal articles, reports, reviews) fills `general_resource_type` and
leaves the four `educational_*` fields blank. A **teaching resource** (module,
tutorial, pack, slides, exercise) fills `educational_resource_type` and the
`educational_*` fields. A resource can be both (e.g., a tutorial article) — fill
both trees and flag the dual classification.

## Rich-text fields (HTML)

The backend stores `description` (and `citation`, `abstract`) as **HTML** — the
sample import row wraps paragraphs in `<p>…</p>`. So in the **CSV**, encode a
multi-paragraph description with one `<p>…</p>` per paragraph (not literal
newlines); a single-paragraph description is one `<p>…</p>`. Keep the **Word
doc** as plain readable paragraphs (that output is for human review, not import).
**OPEN FLAG — confirm with Christina** whether plain `<p>` paragraphs are the
expected markup for a standard resource import.

## Multi-value fields

`regions`, `topics`, `foci`, `sectors` (and occasionally the type fields) can
carry several tags. **OPEN FLAG — confirm the delimiter with Christina.** Until
confirmed, encode a multi-value field as a single quoted, **semicolon-separated**
list, e.g. `"Cost-Effectiveness Analysis; Dynamic Transmission; Mathematical Models"`,
and note the assumption in Administrative Evidence and Flags. Use tag strings **exactly** as
written in `taxonomy.md`.
