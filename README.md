# Paper Desk

A small staff web app: upload one or many papers (PDF), pick a Claude skill, and get each paper's output back as text and downloadable files.

## How it works

- The browser sends one paper at a time to the server (a few in parallel).
- The server uploads the PDF to the Claude API, runs the chosen skill on it, and returns the text plus any files the skill created.
- Finished results are kept in the staff member's browser, so there is no database. A server restart only costs the papers that were in progress, and those are resubmitted automatically while the tab is open.

## Set up your skills (once, and whenever a skill changes)

1. Copy each skill folder (the one containing `SKILL.md`) into `skills/`.
2. Run, on your own computer:

   ```
   pip install -r requirements.txt
   ANTHROPIC_API_KEY=your-key python scripts/upload_skills.py
   ```

3. Commit the updated `skills.json`. You can edit each skill's `label` (what staff see) and `instructions` (extra guidance sent with every run) in that file.

`skills.json` also supports two optional settings per skill: `anthropic_skills` (built-in helpers such as `docx` to load alongside it) and `merge_csv` (combine each paper's CSV row into one import file in the "Download all" zip). A skill listed with an empty `skill_id` is hidden from staff until the upload script registers it.

Notes: API skills run with no internet access and cannot install packages at run time, and a skill's `name` cannot contain "claude" or "anthropic".

## Deploy on Render

1. In Render choose **New > Blueprint** and pick this repo. `render.yaml` sets everything up.
2. When asked, fill in:
   - `ANTHROPIC_API_KEY`: a key from the Claude Console
   - `APP_PASSWORD`: the shared password staff will use to sign in
3. Deploy. Later pushes to `main` redeploy automatically.

To move off the free tier, change the instance type in the Render dashboard.

## Settings (environment variables)

| Name | Default | Meaning |
| --- | --- | --- |
| `ANTHROPIC_API_KEY` | none | Claude API key (required) |
| `APP_PASSWORD` | none | Shared staff password (required; sign-in is refused without it) |
| `SESSION_SECRET` | random | Keeps staff signed in across restarts |
| `APP_NAME` | Paper Desk | Name shown in the header |
| `CLAUDE_MODEL` | claude-sonnet-5-5 | Model used for runs |
| `MAX_PARALLEL` | 3 | Papers processed at once |
| `MAX_TOKENS` | 16000 | Output length limit per paper |
| `MAX_UPLOAD_MB` | 30 | Largest PDF accepted |

## Run locally

```
pip install -r requirements.txt
ANTHROPIC_API_KEY=... APP_PASSWORD=test uvicorn app.main:app --reload
```
