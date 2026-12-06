"""Paper Desk: staff upload papers, pick a skill, and Claude runs it on each paper."""
import asyncio
import csv
import hashlib
import hmac
import io
import json
import os
import pathlib
import re
import secrets
import time
import uuid
import zipfile
from datetime import datetime
from zoneinfo import ZoneInfo

import anthropic
import mammoth
import nh3
from anthropic.lib import files_from_dir
from fastapi import FastAPI, File, Form, HTTPException, Request, UploadFile
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse, RedirectResponse, Response
from fastapi.staticfiles import StaticFiles
from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Emu, Inches
from itsdangerous import BadSignature, URLSafeTimedSerializer

ROOT = pathlib.Path(__file__).resolve().parent.parent
STATIC = pathlib.Path(__file__).resolve().parent / "static"

APP_NAME = os.environ.get("SITE_NAME", "CHDS Repository")  # shown in the header and tab title
APP_PASSWORD = os.environ.get("APP_PASSWORD", "")
MODEL = os.environ.get("CLAUDE_MODEL", "claude-sonnet-5-5")
MAX_TOKENS = int(os.environ.get("MAX_TOKENS", "16000"))
MAX_PARALLEL = int(os.environ.get("MAX_PARALLEL", "3"))
MAX_UPLOAD_MB = int(os.environ.get("MAX_UPLOAD_MB", "30"))
APP_TIMEZONE = os.environ.get("APP_TIMEZONE", "America/New_York")
SESSION_DAYS = 14
COOKIE = "pd_session"

signer = URLSafeTimedSerializer(os.environ.get("SESSION_SECRET") or secrets.token_hex(32))
app = FastAPI(title=APP_NAME, docs_url=None, redoc_url=None, openapi_url=None)
app.mount("/static", StaticFiles(directory=STATIC), name="static")

_client: anthropic.AsyncAnthropic | None = None
_slots = asyncio.Semaphore(MAX_PARALLEL)
JOBS: dict[str, dict] = {}  # in memory only; the browser keeps finished results
FILE_ID = re.compile(r"^file_[A-Za-z0-9_-]{6,80}$")
TOOLS = [{"type": "code_execution_20250825", "name": "code_execution"}]


def client() -> anthropic.AsyncAnthropic:
    global _client
    if _client is None:
        _client = anthropic.AsyncAnthropic(max_retries=4, timeout=900)
    return _client


def load_skills() -> list[dict]:
    try:
        return json.loads((ROOT / "skills.json").read_text()).get("skills", [])
    except (OSError, ValueError):
        return []


# ---------- skills are registered with the Claude API by the server itself ----------
# Each folder in skills/ is uploaded once and found again after a restart by its
# display name, which carries a hash of the folder's contents. Editing a skill in
# the repo changes the hash, so the next deploy uploads the new version.

REGISTRY: dict[str, str] = {}      # folder -> skill id on the Claude API
SKILL_ERRORS: dict[str, str] = {}  # folder -> why it could not be registered
_registering = asyncio.Lock()
_last_attempt = 0.0


def folder_hash(folder: pathlib.Path) -> str:
    h = hashlib.sha256()
    for f in sorted(p for p in folder.rglob("*") if p.is_file()):
        h.update(f.relative_to(folder).as_posix().encode() + b"\0" + f.read_bytes() + b"\0")
    return h.hexdigest()[:10]


async def ensure_skills() -> None:
    global _last_attempt
    pending = [s for s in load_skills() if s.get("folder") and s["folder"] not in REGISTRY]
    if not pending or not os.environ.get("ANTHROPIC_API_KEY"):
        return
    async with _registering:
        if time.time() - _last_attempt < 60 and SKILL_ERRORS:
            return  # don't hammer the API after a failure
        _last_attempt = time.time()
        try:
            existing = [s async for s in client().skills.list(source="custom", limit=100)]
        except anthropic.APIError as e:
            for s in pending:
                SKILL_ERRORS[s["folder"]] = f"Could not list skills: {getattr(e, 'message', e)}"[:300]
            return
        for cfg in pending:
            name = cfg["folder"]
            if name in REGISTRY:
                continue
            folder = ROOT / "skills" / name
            skill_md = folder / "SKILL.md"
            if not skill_md.is_file():
                SKILL_ERRORS[name] = "No SKILL.md found in the skills folder."
                continue
            missing = sorted({r for r in re.findall(r"references/[\w.-]+\.md", skill_md.read_text(encoding="utf-8"))
                              if not (folder / r).exists()})
            if missing:
                SKILL_ERRORS[name] = "Skill is missing files: " + ", ".join(missing)
                continue
            display = f"{name} [{folder_hash(folder)}]"
            try:
                match = next((s for s in existing if s.display_name == display), None)
                if match is None:
                    for stale in (s for s in existing if (s.display_name or "").startswith(f"{name} [")):
                        try:
                            await client().skills.delete(stale.id)
                        except anthropic.APIError as e:
                            print(f"could not delete old skill {stale.id}: {e!r}")
                    match = await client().skills.create(files=files_from_dir(str(folder)), display_name=display)
                    print(f"registered skill {display}: {match.id}")
                REGISTRY[name] = match.id
                SKILL_ERRORS.pop(name, None)
            except anthropic.APIError as e:
                SKILL_ERRORS[name] = f"Could not register: {getattr(e, 'message', e)}"[:300]
                print(f"skill {name} failed to register: {e!r}")


@app.on_event("startup")
async def register_on_startup() -> None:
    asyncio.create_task(ensure_skills())


def signed_in(request: Request) -> bool:
    token = request.cookies.get(COOKIE)
    if not token:
        return False
    try:
        return signer.loads(token, max_age=SESSION_DAYS * 86400) == "staff"
    except BadSignature:
        return False


def require_staff(request: Request) -> None:
    if not signed_in(request):
        raise HTTPException(401, "Please sign in again.")


def safe_name(name: str, fallback: str = "file") -> str:
    name = re.sub(r"[^\w.\- ]+", "_", pathlib.PurePath(name or "").name).strip(" .")
    return name[:120] or fallback


# ---------- pages and sign-in ----------

@app.get("/healthz")
async def healthz():
    return {"ok": True}


@app.get("/")
async def home(request: Request):
    if not signed_in(request):
        return RedirectResponse("/login", 303)
    return FileResponse(STATIC / "index.html", headers={"Cache-Control": "no-store"})


@app.get("/login")
async def login_page(error: int = 0):
    html = (STATIC / "login.html").read_text(encoding="utf-8")
    note = ""
    if not APP_PASSWORD:
        note = "Sign-in is not set up yet: the APP_PASSWORD setting is missing on the server."
    elif error:
        note = "That password was not right."
    return HTMLResponse(html.replace("{{APP_NAME}}", APP_NAME).replace("{{NOTE}}", note))


@app.post("/login")
async def login(password: str = Form(...)):
    await asyncio.sleep(0.6)  # slows down guessing
    if not APP_PASSWORD or not hmac.compare_digest(password.encode(), APP_PASSWORD.encode()):
        return RedirectResponse("/login?error=1", 303)
    resp = RedirectResponse("/", 303)
    resp.set_cookie(COOKIE, signer.dumps("staff"), max_age=SESSION_DAYS * 86400,
                    httponly=True, samesite="lax", secure=bool(os.environ.get("RENDER")))
    return resp


@app.post("/logout")
async def logout():
    resp = RedirectResponse("/login", 303)
    resp.delete_cookie(COOKIE)
    return resp


# ---------- API ----------

@app.get("/api/config")
async def config(request: Request):
    require_staff(request)
    await ensure_skills()
    skills = [{"id": s["folder"], "label": s.get("label") or s.get("name", "Skill"),
               "description": s.get("description", "")} for s in load_skills() if s.get("folder") in REGISTRY]
    return {"appName": APP_NAME, "skills": skills, "parallel": MAX_PARALLEL,
            "maxUploadMb": MAX_UPLOAD_MB, "ready": bool(os.environ.get("ANTHROPIC_API_KEY")),
            "skillErrors": [f"{k}: {v}" for k, v in SKILL_ERRORS.items()]}


@app.post("/api/jobs")
async def create_job(request: Request, skill_id: str = Form(...), paper: UploadFile = File(...)):
    require_staff(request)
    skill = next((s for s in load_skills() if s.get("folder") == skill_id and skill_id in REGISTRY), None)
    if skill is None:
        raise HTTPException(400, "That skill is not available.")
    skill = {**skill, "skill_id": REGISTRY[skill_id]}
    data = await paper.read()
    if len(data) > MAX_UPLOAD_MB * 1024 * 1024:
        raise HTTPException(413, f"File is larger than {MAX_UPLOAD_MB} MB.")
    if not data.startswith(b"%PDF"):
        raise HTTPException(400, "Only PDF files are supported.")
    prune_jobs()
    job_id = uuid.uuid4().hex
    JOBS[job_id] = {"status": "queued", "created": time.time()}
    asyncio.create_task(run_job(job_id, skill, safe_name(paper.filename, "paper.pdf"), data))
    return {"job": job_id}


@app.get("/api/jobs/{job_id}")
async def get_job(request: Request, job_id: str):
    require_staff(request)
    job = JOBS.get(job_id)
    if job is None:
        raise HTTPException(404, "Job not found (the server may have restarted).")
    return job


# ---------- Word documents: keep tables on the page, and show them in the browser ----------

def fit_tables(data: bytes) -> bytes:
    """Give every table a fixed layout exactly as wide as the text area, so long
    values (URLs, DOIs) wrap inside their cell instead of pushing the table off the page."""
    try:
        doc = Document(io.BytesIO(data))
        if not doc.tables:
            return data
        sec = doc.sections[0]
        try:
            width = int(sec.page_width - sec.left_margin - sec.right_margin)
        except TypeError:
            width = int(Inches(6.5))
        if width <= 0:
            width = int(Inches(6.5))
        for table in doc.tables:
            ncols = len(table.columns)
            if not ncols:
                continue
            shares = [0.28, 0.72] if ncols == 2 else [1 / ncols] * ncols
            widths = [int(width * share) for share in shares]
            table.autofit = False  # fixed layout: Word honours the widths below
            pr = table._tbl.tblPr
            for tag in ("w:tblW", "w:tblInd"):
                for old in pr.findall(qn(tag)):
                    pr.remove(old)
            tbl_w = OxmlElement("w:tblW")
            tbl_w.set(qn("w:w"), str(Emu(width).twips))
            tbl_w.set(qn("w:type"), "dxa")
            pr.append(tbl_w)
            for col, w in zip(table.columns, widths):
                col.width = Emu(w)
            for row in table.rows:
                cells = row.cells
                if len(cells) == ncols:
                    for cell, w in zip(cells, widths):
                        cell.width = Emu(w)
        out = io.BytesIO()
        doc.save(out)
        return out.getvalue()
    except Exception as e:  # noqa: BLE001 - never block a download over formatting
        print(f"fit_tables skipped: {e!r}")
        return data


PREVIEW_TAGS = {"h1", "h2", "h3", "h4", "h5", "h6", "p", "br", "strong", "em", "b", "i", "u", "sup", "sub",
                "ul", "ol", "li", "table", "thead", "tbody", "tr", "td", "th", "a", "blockquote", "pre", "code"}


def docx_to_html(data: bytes) -> str:
    html = mammoth.convert_to_html(io.BytesIO(data)).value
    return nh3.clean(html, tags=PREVIEW_TAGS, url_schemes={"http", "https", "mailto"},
                     attributes={"a": {"href"}, "td": {"colspan", "rowspan"}, "th": {"colspan", "rowspan"}})


async def fetch_file(file_id: str, name: str = "") -> bytes:
    data = await (await client().files.download(file_id)).read()
    if name.lower().endswith(".docx"):
        data = await asyncio.to_thread(fit_tables, data)
    return data


@app.get("/api/files/{file_id}")
async def download(request: Request, file_id: str, name: str = "output"):
    require_staff(request)
    if not FILE_ID.match(file_id):
        raise HTTPException(400, "Bad file id.")
    name = safe_name(name, "output")
    try:
        data = await fetch_file(file_id, name)
    except anthropic.APIStatusError as e:
        raise HTTPException(404 if e.status_code == 404 else 502, "Could not fetch that file.")
    return Response(data, media_type="application/octet-stream",
                    headers={"Content-Disposition": f'attachment; filename="{name}"'})


@app.get("/api/preview/{file_id}")
async def preview(request: Request, file_id: str):
    """The Word document as clean HTML, for reading on the page without downloading."""
    require_staff(request)
    if not FILE_ID.match(file_id):
        raise HTTPException(400, "Bad file id.")
    try:
        data = await fetch_file(file_id)
        return {"html": await asyncio.to_thread(docx_to_html, data)}
    except anthropic.APIStatusError as e:
        raise HTTPException(404 if e.status_code == 404 else 502, "Could not fetch that document.")
    except Exception as e:  # noqa: BLE001
        print(f"preview failed: {e!r}")
        raise HTTPException(422, "This document could not be shown here. Download it instead.")


@app.post("/api/zip")
async def zip_all(request: Request):
    """Body: {"items": [{"paper", "skillId", "text", "files": [{"id", "name"}]}]}

    One flat zip: every output file, plus one merged import CSV for skills with a
    "merge_csv" setting (header written once, rows in the order of the items).
    Run notes are left out unless a paper produced no files at all.
    """
    require_staff(request)
    body = await request.json()
    skills = {s.get("folder"): s for s in load_skills()}
    merged: dict[str, dict] = {}  # output filename -> {"header": [...], "rows": [...]}
    today = datetime.now(ZoneInfo(APP_TIMEZONE)).strftime("%Y-%m-%d")
    used: set[str] = set()

    def unique(name: str) -> str:
        stem, dot, ext = name.rpartition(".")
        candidate, n = name, 2
        while candidate.lower() in used:
            candidate = f"{stem}_{n}.{ext}" if dot else f"{name}_{n}"
            n += 1
        used.add(candidate.lower())
        return candidate

    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for item in (body.get("items") or [])[:200]:
            stem = safe_name(str(item.get("paper", "paper"))).removesuffix(".pdf")
            merge = (skills.get(item.get("skillId")) or {}).get("merge_csv")
            files = [f for f in (item.get("files") or [])[:20] if FILE_ID.match(str(f.get("id", "")))]
            if not files and item.get("text"):
                z.writestr(unique(f"{stem}.md"), str(item["text"]))
            for f in files:
                name = safe_name(str(f.get("name", "output")))
                try:
                    data = await fetch_file(f["id"], name)
                except anthropic.APIError:
                    z.writestr(unique(f"MISSING-{stem}-{name}.txt"), "This file could not be fetched.")
                    continue
                if merge and name == merge["file"]:
                    header = next(csv.reader([merge["header"]]))
                    out = merged.setdefault(merge["output"].replace("{date}", today), {"header": header, "rows": []})
                    for row in csv.reader(io.StringIO(data.decode("utf-8-sig", "replace"))):
                        if row and row != header:
                            out["rows"].append(row)
                else:
                    z.writestr(unique(name), data)
        for name, out in merged.items():
            text = io.StringIO()
            writer = csv.writer(text, lineterminator="\n")
            writer.writerow(out["header"])
            writer.writerows(out["rows"])
            z.writestr(unique(safe_name(name)), text.getvalue())
    return Response(buf.getvalue(), media_type="application/zip",
                    headers={"Content-Disposition": f'attachment; filename="CHDS_Repository_{today}.zip"'})


# ---------- running a skill on one paper ----------

def prune_jobs() -> None:
    cutoff = time.time() - 6 * 3600
    for jid in [j for j, v in JOBS.items() if v["created"] < cutoff]:
        JOBS.pop(jid, None)


def build_prompt(skill: dict, filename: str) -> str:
    extra = (skill.get("instructions") or "").strip()
    return (
        f'Use the "{skill.get("name", "")}" skill on the attached paper "{filename}". '
        "The same PDF has also been uploaded into the code execution container. "
        "Follow the skill's instructions exactly and produce the output it defines. "
        "If the skill produces a file (Word, Excel, PowerPoint, PDF or similar), save the finished "
        "file at the top level of $OUTPUT_DIR in the same command that creates it, so it is returned. "
        "Reply with the finished output only, with no commentary about your process."
        + (f"\n\nAdditional instructions: {extra}" if extra else "")
    )


def tools_for(skill: dict, web: bool) -> list:
    tools = list(TOOLS)
    if web and skill.get("web_search"):
        tools.append({"type": "web_search_20250305", "name": "web_search",
                      "max_uses": int(skill["web_search"].get("max_uses", 4))})
    return tools


async def call_claude(skill: dict, content: list, prior: list | None = None, container_id: str | None = None,
                      web: bool = True):
    container: dict = {"skills": [{"type": "custom", "skill_id": skill["skill_id"], "version": "latest"}] + [
        {"type": "anthropic", "skill_id": name, "version": "latest"} for name in skill.get("anthropic_skills", [])]}
    if container_id:
        container["id"] = container_id
    messages = [{"role": "user", "content": content}] + (prior or [])
    return await client().messages.create(
        model=MODEL, max_tokens=int(skill.get("max_tokens", MAX_TOKENS)), container=container, messages=messages, tools=tools_for(skill, web))


def collect(response, texts: list, files: list) -> None:
    for block in response.content:
        if block.type == "text":
            texts.append(block.text)
            continue
        texts.clear()  # keep only what Claude says after its last tool step: the final answer
        if block.type == "bash_code_execution_tool_result":
            inner = block.content
            if getattr(inner, "type", "") == "bash_code_execution_result":
                for out in inner.content or []:
                    if getattr(out, "file_id", None):
                        files.append(out.file_id)


async def run_job(job_id: str, skill: dict, filename: str, data: bytes) -> None:
    job = JOBS[job_id]
    async with _slots:
        job["status"] = "running"
        try:
            uploaded = await client().files.upload(file=(filename, data, "application/pdf"))
            text_block = {"type": "text", "text": build_prompt(skill, filename)}
            upload_block = {"type": "container_upload", "file_id": uploaded.id}
            doc_block = {"type": "document", "source": {"type": "file", "file_id": uploaded.id}}
            # Fall back step by step if the API rejects a request: without the directly attached
            # PDF (too long to read that way), then without web search (disabled for the organization).
            wants_web = bool(skill.get("web_search"))
            attempts = [([doc_block, upload_block, text_block], True), ([upload_block, text_block], True)]
            if wants_web:
                attempts += [([doc_block, upload_block, text_block], False), ([upload_block, text_block], False)]
            for i, (content, web) in enumerate(attempts):
                try:
                    response = await call_claude(skill, content, web=web)
                    break
                except anthropic.BadRequestError:
                    if i == len(attempts) - 1:
                        raise

            texts: list[str] = []
            file_ids: list[str] = []
            prior: list = []
            collect(response, texts, file_ids)
            for _ in range(10):  # long runs pause and must be continued
                if response.stop_reason != "pause_turn":
                    break
                prior.append({"role": "assistant", "content": response.content})
                response = await call_claude(skill, content, prior, response.container.id, web=web)
                collect(response, texts, file_ids)

            files = []
            for fid in dict.fromkeys(file_ids):
                try:
                    meta = await client().files.retrieve_metadata(fid)
                    files.append({"id": fid, "name": meta.filename})
                except anthropic.APIError:
                    files.append({"id": fid, "name": "output"})
            try:
                await client().files.delete(uploaded.id)  # don't keep the paper on file storage
            except anthropic.APIError:
                pass
            job.update(status="done", text="\n\n".join(t for t in texts if t.strip()).strip(),
                       files=files, truncated=response.stop_reason == "max_tokens",
                       notice="Web lookups were not available for this run, so web-sourced fields are flagged."
                       if wants_web and not web else "")
        except anthropic.RateLimitError:
            job.update(status="error", error="Claude is rate limiting this account. Try again in a minute.")
        except anthropic.APIStatusError as e:
            job.update(status="error", error=f"Claude API error {e.status_code}: {getattr(e, 'message', '')}"[:300])
        except Exception as e:  # noqa: BLE001 - report anything else to the user
            job.update(status="error", error=f"Something went wrong: {type(e).__name__}")
            print(f"job {job_id} failed: {e!r}")


@app.exception_handler(HTTPException)
async def http_error(_: Request, exc: HTTPException):
    return JSONResponse({"error": exc.detail}, status_code=exc.status_code)
