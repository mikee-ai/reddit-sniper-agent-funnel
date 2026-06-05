"""Reddit Sniper email-gate API.

POST /api/subscribe   — accepts {email}, stores it, sets rs_unlocked cookie,
                        redirects to /thanks. Idempotent: same email gets the
                        same token back.
GET  /api/check       — returns {unlocked: bool} based on cookie. Used by JS
                        on the landing page to swap the form for the buttons.
GET  /api/health      — liveness.
GET  /api/admin/list  — admin list (header X-Admin-Token must match env).
"""
from __future__ import annotations
import asyncio, logging, os, re, sqlite3, secrets, time, ipaddress, json, threading, urllib.request, urllib.error
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, Request, Response, HTTPException, Header
from fastapi.responses import RedirectResponse, JSONResponse, HTMLResponse
from pydantic import BaseModel, EmailStr, ValidationError

logging.basicConfig(level=logging.INFO,
                    format="%(asctime)s %(levelname)s %(name)s %(message)s")

HERE      = Path(__file__).resolve().parent


def _load_dotenv(path: Path) -> None:
    try:
        for line in path.read_text().splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, _, v = line.partition("=")
            os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))
    except FileNotFoundError:
        pass


_load_dotenv(HERE / ".env")

DB_PATH   = HERE / "data" / "subscribers.db"
ADMIN_TOK = os.environ.get("RS_ADMIN_TOKEN", "")
COOKIE    = "rs_unlocked"
COOKIE_TTL = 60 * 60 * 24 * 365         # 1 year

RESEND_API_KEY     = os.environ.get("RESEND_API_KEY", "")
RESEND_AUDIENCE_ID = os.environ.get("RESEND_AUDIENCE_ID", "")


def _resend_sync_contact(email: str) -> None:
    """Fire-and-forget Resend audience contact create. Never raises."""
    if not (RESEND_API_KEY and RESEND_AUDIENCE_ID and email):
        return

    def _do() -> None:
        try:
            req = urllib.request.Request(
                f"https://api.resend.com/audiences/{RESEND_AUDIENCE_ID}/contacts",
                data=json.dumps({"email": email, "unsubscribed": False}).encode(),
                headers={
                    "Authorization": f"Bearer {RESEND_API_KEY}",
                    "Content-Type": "application/json",
                    "User-Agent": "mikee-signup/1.0",
                },
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=5) as r:
                r.read()
        except Exception:
            pass

    threading.Thread(target=_do, daemon=True).start()


def db() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with db() as c:
        c.execute("""
        CREATE TABLE IF NOT EXISTS subscribers (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            email       TEXT NOT NULL UNIQUE,
            token       TEXT NOT NULL UNIQUE,
            ip          TEXT,
            user_agent  TEXT,
            referrer    TEXT,
            created_at  INTEGER NOT NULL,
            last_seen   INTEGER NOT NULL
        )""")
        c.execute("CREATE INDEX IF NOT EXISTS idx_subs_token ON subscribers(token)")


import drip  # noqa: E402  — local module, after env is loaded


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    drip.init()
    task = asyncio.create_task(drip.scheduler_loop())
    try:
        yield
    finally:
        task.cancel()
        try:
            await task
        except asyncio.CancelledError:
            pass


app = FastAPI(lifespan=lifespan, title="redditsniper email gate")


EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}$")


class SubscribeIn(BaseModel):
    email: str
    hp: Optional[str] = None       # honeypot — bots fill it, humans don't


def client_ip(r: Request) -> str:
    # Caddy reverse_proxy sets X-Forwarded-For
    xff = r.headers.get("x-forwarded-for")
    if xff:
        ip = xff.split(",")[0].strip()
        try:
            ipaddress.ip_address(ip)
            return ip
        except Exception:
            pass
    return r.client.host if r.client else ""


def find_or_create(email: str, ip: str, ua: str, ref: str) -> tuple[str, int, bool]:
    """Return (token, subscriber_id, is_new)."""
    now = int(time.time())
    with db() as c:
        row = c.execute("SELECT id, token FROM subscribers WHERE email = ?", (email,)).fetchone()
        if row:
            c.execute("UPDATE subscribers SET last_seen = ? WHERE email = ?", (now, email))
            return row["token"], row["id"], False
        token = secrets.token_urlsafe(24)
        cur = c.execute(
            "INSERT INTO subscribers (email, token, ip, user_agent, referrer, created_at, last_seen) "
            "VALUES (?, ?, ?, ?, ?, ?, ?)",
            (email, token, ip, ua[:512], ref[:512], now, now),
        )
        return token, cur.lastrowid, True


def set_cookie(resp: Response, token: str) -> None:
    resp.set_cookie(
        key=COOKIE, value=token, max_age=COOKIE_TTL,
        httponly=True, samesite="lax", secure=True, path="/",
    )


@app.get("/api/health")
def health():
    return {"ok": True, "ts": int(time.time())}


@app.post("/api/subscribe")
async def subscribe(request: Request):
    form = await request.form()
    email = (form.get("email") or "").strip().lower()
    hp    = (form.get("hp") or "").strip()

    if hp:
        # Honeypot triggered — pretend success, do nothing.
        return RedirectResponse(url="/thanks.html", status_code=303)

    if not email or not EMAIL_RE.match(email) or len(email) > 254:
        return RedirectResponse(url="/?err=invalid_email", status_code=303)

    ip  = client_ip(request)
    ua  = request.headers.get("user-agent", "")
    ref = request.headers.get("referer", "")

    token, subscriber_id, is_new = find_or_create(email, ip, ua, ref)

    # Queue the 5-email SOAP drip. Idempotent — re-subscribes don't double-queue.
    try:
        drip.queue_sequence(subscriber_id)
    except Exception:
        logging.getLogger("server").exception("drip.queue_sequence failed")

    _resend_sync_contact(email)
    try:
        import meta_capi  # optional; may not exist in dev
        meta_capi.send_lead(email=email, ip=(request.client.host if request.client else None),
                            user_agent=request.headers.get("user-agent", ""),
                            fbp=request.cookies.get("_fbp"), fbc=request.cookies.get("_fbc"),
                            source_url=request.headers.get("referer"))
    except Exception:
        pass
    resp = RedirectResponse(url="/thanks.html", status_code=303)
    set_cookie(resp, token)
    return resp


@app.get("/api/check")
def check(request: Request):
    tok = request.cookies.get(COOKIE)
    if not tok:
        return {"unlocked": False}
    with db() as c:
        row = c.execute("SELECT email, created_at FROM subscribers WHERE token = ?",
                        (tok,)).fetchone()
        if not row:
            return {"unlocked": False}
        # touch last_seen
        c.execute("UPDATE subscribers SET last_seen = ? WHERE token = ?",
                  (int(time.time()), tok))
        return {"unlocked": True, "email": row["email"]}


@app.get("/api/admin/list")
def admin_list(x_admin_token: Optional[str] = Header(default=None)):
    if not ADMIN_TOK or x_admin_token != ADMIN_TOK:
        raise HTTPException(status_code=401, detail="unauthorized")
    with db() as c:
        rows = c.execute(
            "SELECT id, email, ip, referrer, created_at, last_seen, unsubscribed FROM subscribers "
            "ORDER BY id DESC LIMIT 1000"
        ).fetchall()
    return JSONResponse([dict(r) for r in rows])


# ─────────────────────────────────────────────────────────────────────────────
# Drip-specific endpoints
# ─────────────────────────────────────────────────────────────────────────────

@app.get("/api/unsubscribe", response_class=HTMLResponse)
async def unsubscribe(t: str = ""):
    sid = drip.verify_unsub_token(t) if t else None
    if not sid:
        return HTMLResponse(_unsub_page("That link looks invalid or expired."), status_code=400)
    drip.mark_unsubscribed(sid)
    return HTMLResponse(_unsub_page("Done. You're unsubscribed. No more emails."))


@app.post("/api/unsubscribe")
async def unsubscribe_post(t: str = ""):
    """RFC 8058 one-click unsubscribe handler."""
    sid = drip.verify_unsub_token(t) if t else None
    if not sid:
        raise HTTPException(status_code=400, detail="invalid_token")
    drip.mark_unsubscribed(sid)
    return Response(status_code=200)


def _unsub_page(msg: str) -> str:
    return f"""<!doctype html>
<html><head><meta charset="utf-8"><title>Unsubscribe</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>body{{font-family:-apple-system,Segoe UI,Roboto,sans-serif;background:#0a0d14;color:#edf1f7;display:grid;place-items:center;min-height:100vh;margin:0;padding:24px;}}
.card{{background:#11151f;border:1px solid #1d2538;border-radius:14px;padding:32px 36px;max-width:480px;}}
.brand{{font-weight:800;font-size:14px;letter-spacing:.5px;margin-bottom:18px;}}
.brand b{{color:#ff5722;}}
a{{color:#5eead4;}}</style></head><body><div class="card"><div class="brand">reddit<b>sniper</b></div>
<p>{msg}</p><p><a href="/">← Back to the site</a></p></div></body></html>"""


@app.post("/api/webhooks/resend")
async def resend_webhook(request: Request):
    """Receive Resend's email.* events (sent / delivered / opened / clicked /
    bounced / complained / delivery_delayed)."""
    try:
        payload = await request.json()
    except Exception:
        return Response(status_code=400)

    etype = payload.get("type", "")
    data  = payload.get("data", {}) or {}
    rid   = data.get("email_id") or data.get("id")
    to    = (data.get("to") or [None])[0] if isinstance(data.get("to"), list) else data.get("to")
    link  = data.get("click", {}).get("link") if isinstance(data.get("click"), dict) else None

    # Map Resend event names to our internal events
    mapping = {
        "email.sent":               "sent",
        "email.delivered":          "delivered",
        "email.opened":             "opened",
        "email.clicked":            "clicked",
        "email.bounced":            "bounced",
        "email.complained":         "complained",
        "email.delivery_delayed":   "delayed",
    }
    event = mapping.get(etype, etype.split(".")[-1] if etype else "unknown")

    # Find the subscriber + email_n by Resend message id
    sub_id: Optional[int] = None
    email_n: Optional[int] = None
    if rid:
        with sqlite3.connect(drip.DB_PATH) as c:
            row = c.execute(
                "SELECT subscriber_id, email_n FROM email_sends WHERE resend_id = ?",
                (rid,),
            ).fetchone()
            if row:
                sub_id, email_n = row[0], row[1]
    if sub_id is None and to:
        # fallback by recipient email
        with sqlite3.connect(drip.DB_PATH) as c:
            row = c.execute(
                "SELECT id FROM subscribers WHERE email = ?", (to.lower(),)
            ).fetchone()
            if row:
                sub_id = row[0]

    drip.record_event(sub_id, email_n, event, link=link, payload=payload)

    # auto-unsubscribe hard bounces + complaints
    if event in ("bounced", "complained") and sub_id:
        drip.mark_unsubscribed(sub_id)

    return JSONResponse({"ok": True})


@app.get("/api/admin/drip")
def admin_drip(x_admin_token: Optional[str] = Header(default=None)):
    if not ADMIN_TOK or x_admin_token != ADMIN_TOK:
        raise HTTPException(status_code=401, detail="unauthorized")
    return drip.drip_stats()


@app.post("/api/admin/queue/{subscriber_id}")
def admin_queue(subscriber_id: int, x_admin_token: Optional[str] = Header(default=None)):
    """Manually (re-)queue the sequence for a subscriber. Idempotent."""
    if not ADMIN_TOK or x_admin_token != ADMIN_TOK:
        raise HTTPException(status_code=401, detail="unauthorized")
    drip.queue_sequence(subscriber_id)
    return {"queued": subscriber_id}
