# Repository Entry Template (Word) + Website Block

The human-review deliverable. Mirrors the Toolshed `CHDS_Repos Template` /
`CHDS_Repos-Web Template` (the form staff and faculty read before import). Ship
as `.docx` with a real heading outline (see the Word-formatting rules at the
bottom).

**Section order is audience-ordered (Sue, 2026-10-08):** content material first
(description, tags, and the tag evidence — what Sue/Jacob read), administrative
material last (backend fields, import conventions, website checks — what staff
act on). Tag evidence sits directly after Tags, never buried behind the
metadata. Nothing tag-evidence-related may appear in the administrative
section, and nothing administrative may appear in Evidence and Flags.
**The Website (Approaches page) block is content, not admin** (Sue's
2026-10-08 review edit): it sits directly after the Abstract, before Tags —
not at the end of the document. Its review flag stays with it.

## Layout to produce

```
Repository Entry: <FirstAuthor> (<Year>) — <short title>      [H1]

Resource type: <general or teaching> — <the specific type>   [plain line]

Citation                                                     [H2]
  <CHDS-format citation; "Not open access." on its own line if closed>

Description                                                  [H2]
  <multi-paragraph technical description per description-rules.md. The first
   1–2 sentences convey what the study did, in narrative phrasing — never
   the "The objective of this analysis was to…" formula — and stand ALONE as
   their own first paragraph (Sue, 2026-10-08 review); background starts a
   new paragraph. Length set by the resource; readable paragraphs, not one
   block>

Brief Description                                            [H2]
  <~50% the length of the technical Description; same register; essential spine
   only; condensed FROM the Description — per description-rules.md "Brief
   description". It also leads with what the study did, same narrative style.>

Abstract (reference)                                         [H2]
  <source abstract verbatim, or "No abstract in source.">

Website (Approaches page)                                    [H2]  (optional)
  Add to web pages: <checked options> — only if CHDS-faculty-authored
  Web blurb (40–55 words): <the short Approaches-page summary>

Tags                                                         [H2]
  RESOURCE TYPE: <general/educational type> · FORMAT: <tag>
  LEARNER LEVEL: <tags or "—"> · EDUCATIONAL SETTING: <or "—"> · TEACHING TOPIC: <or "—">
  TOPIC:  <tags, exactly as in taxonomy.md>
  FOCUS:  <tags>
  SECTOR: <tags>
  REGION: <tags>

Evidence and Flags                                           [H2]
  <content evidence for the tags, in the EXACT shared format of
   evidence-and-flags.md — identical to the Summary's section:
   Evidence (quote + location per non-obvious tag), Considered but not
   included (ruled-out tags with one-line rationale), Flags (content
   judgment calls awaiting human review). CONTENT ONLY — no import
   conventions, no open-access/website items here.>

Backend Metadata                                             [H2]
  <the non-tag backend fields as a short list: title, abbreviated_title,
   year, publication_date, source, pages, minutes, open_access,
   link_to_pdf, link_to_url, video_link, show_on_search — each filled or
   marked "[flag]">

Administrative Evidence and Flags                            [H2]
  <everything a staff member (Christina) acts on, none of it tag evidence:
   open-access/citation verification, import_id pending, multi-value
   delimiter assumption, DOI-sourced notes, <p>-wrapping convention,
   faculty-affiliation checks for the website block, and any other
   backend conventions to confirm>
```

## Tags section

Render tags the reviewer can transfer mechanically. Use the controlled
vocabulary in `taxonomy.md` **exactly**. **Compact layout (Sue's
2026-10-08 review edit):** the housekeeping dimensions come first, condensed
onto two lines joined with "·" — `RESOURCE TYPE: … · FORMAT: …` and
`LEARNER LEVEL: … · EDUCATIONAL SETTING: … · TEACHING TOPIC: …` (mark `—`
for non-teaching resources; keep the line) — then the substantive dimensions
TOPIC, FOCUS, SECTOR, REGION each on their own line. Every
non-obvious tag needs a supporting quote in Evidence and Flags; every suspected-
but-unconfirmed tag goes under its Flags list, never asserted.

## Evidence and Flags section (content)

The format is **shared with `chds-paper-summary` and must match it exactly** —
see `evidence-and-flags.md`. Do not invent a parallel layout: same
section name, same three sub-parts (Evidence; Considered but not included;
Flags), same one-line-per-tag style. This section is for Sue/Jacob's content
review; administrative items go in **Administrative Evidence and Flags**.

## Administrative Evidence and Flags section

The staff-facing counterpart. Collect here, and only here: import conventions
(`import_id` pending, delimiter assumption, `<p>` wrapping, `show_on_search`
default), open-access and link verification, externally sourced DOIs,
abbreviated-title convention, and faculty-affiliation checks for the website
block. If an item is about **what the resource is about**, it belongs in
Evidence and Flags; if it is about **getting the entry into the backend or
website**, it belongs here.

## Website "Approaches page" block (optional)

Draft this block by default when a resource is co/authored by a CHDS or Harvard
Chan faculty member (flag it for review; Sue/Christina decide whether to
publish); for a CHDS-affiliated non-faculty author, draft it and flag it as the
author's call. **Position: directly after the Abstract, before Tags** (Sue's
2026-10-08 review edit — it reads with the content, not the admin
end-matter). Pick from **ADD TO WEB PAGES**: Practice/Policy,
Cost-Effectiveness Analysis, Benefit-Cost Analysis, Models/Tools,
Preferences/Values, Homepage, Soundbites. Then write a **40–55-word** blurb in
the website register — a compact, plain hook that ends by inviting the reader in
(the Toolshed examples close with "Read the article." / "Read the study."). If
the resource is not faculty-authored, omit this block.

## Word document structure (making the .docx format correctly)

- Title → `#` (Heading 1). Section headers (Citation, Description, Brief
  Description, Abstract, Website, Tags, Evidence and Flags, Backend Metadata,
  Administrative Evidence and Flags) → `##` (Heading 2).
  Sub-parts → `###` (Heading 3).
- Blank line before/after every heading and list.
- **Authoring the markdown intermediate:** author it in **this paper's own
  scratch subfolder** (`<scratch>/<paper-stem>/` — see the batch rules in
  SKILL.md; never a shared temp directory with generic filenames). If your
  environment blocks writing `.md` files in the output folder, the scratch
  subfolder is the right place anyway — or write it via a shell heredoc — then
  convert into the output folder. The end state is the same.
- Convert with the house reference doc so formatting is not left to whoever
  runs it: `pandoc <stem>.md --reference-doc="$HOME/chds_reference.docx" -o
  <stem>.docx` (11 pt body, page numbers bottom right; create the reference doc
  once per machine if missing — see SKILL.md).
- After converting, verify the outline rendered:
  `unzip -p "<stem>.docx" word/document.xml | grep -q 'w:val="Heading2"'`.
  Fix and reconvert if it fails, then delete the `.md`.
