"""Drip-send engine.

When a new subscriber signs up, `queue_sequence()` enqueues 5 rows into
`email_sends`, each with a scheduled_at timestamp (now + email.delay_hours).

A background asyncio task (`scheduler_loop`) wakes every ~60 seconds, pulls
all rows where status='pending' AND scheduled_at <= now AND the subscriber
isn't unsubscribed, then sends each one via the Resend HTTP API. On success
the row is marked sent + the Resend message id is stored.

Webhook + unsubscribe endpoints live in server.py — they call into helpers here.
"""
from __future__ import annotations
import asyncio, json, logging, os, sqlite3, time, hmac, hashlib, base64
from pathlib import Path
from typing import Optional, Iterable

import httpx

from emails import SEQUENCE, render

log = logging.getLogger("drip")

HERE = Path(__file__).resolve().parent
DB_PATH = HERE / "data" / "subscribers.db"

# ---- env ----
RESEND_API_KEY  = os.environ.get("RESEND_API_KEY", "")
FROM_NAME       = os.environ.get("RESEND_FROM_NAME", "mikee")
FROM_EMAIL      = os.environ.get("RESEND_FROM_EMAIL", "mikee@mikee.ai")
REPLY_TO        = os.environ.get("RESEND_REPLY_TO", FROM_EMAIL)
BASE_URL        = os.environ.get("PUBLIC_BASE_URL", "https://redditsniper.mikee.ai").rstrip("/")
DRY_RUN         = os.environ.get("DRIP_DRY_RUN", "false").lower() in ("1", "true", "yes")
TEST_ONLY       = os.environ.get("DRIP_TEST_ONLY", "").strip().lower()
UNSUB_SECRET    = os.environ.get("RS_ADMIN_TOKEN", "spark-default-secret")  # used to sign unsub links

SCAN_INTERVAL_SECONDS = 60
BATCH_SIZE = 25


# ──────────────────────────────────────────────────────────────────────────────
# Schema
# ──────────────────────────────────────────────────────────────────────────────

def db() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    return conn


def init() -> None:
    """Create tables + add `unsubscribed` column to subscribers if missing."""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with db() as c:
        c.execute("""
        CREATE TABLE IF NOT EXISTS email_sends (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            subscriber_id   INTEGER NOT NULL,
            email_n         INTEGER NOT NULL,
            scheduled_at    INTEGER NOT NULL,
            sent_at         INTEGER,
            status          TEXT NOT NULL DEFAULT 'pending',
            resend_id       TEXT,
            error           TEXT,
            opened_at       INTEGER,
            clicked_at      INTEGER,
            UNIQUE(subscriber_id, email_n)
        )""")
        c.execute("CREATE INDEX IF NOT EXISTS idx_sends_due "
                  "ON email_sends(status, scheduled_at)")
        c.execute("""
        CREATE TABLE IF NOT EXISTS engagement_events (
            id             INTEGER PRIMARY KEY AUTOINCREMENT,
            subscriber_id  INTEGER,
            email_n        INTEGER,
            event          TEXT NOT NULL,
            link           TEXT,
            ts             INTEGER NOT NULL,
            payload        TEXT
        )""")
        # add unsubscribed flag if not present
        cols = {r["name"] for r in c.execute("PRAGMA table_info(subscribers)")}
        if "unsubscribed" not in cols:
            c.execute("ALTER TABLE subscribers ADD COLUMN unsubscribed INTEGER NOT NULL DEFAULT 0")
        if "unsubscribed_at" not in cols:
            c.execute("ALTER TABLE subscribers ADD COLUMN unsubscribed_at INTEGER")


# ──────────────────────────────────────────────────────────────────────────────
# Public API
# ──────────────────────────────────────────────────────────────────────────────

def queue_sequence(subscriber_id: int, *, base_at: Optional[int] = None) -> None:
    """Enqueue all 5 drip emails for this subscriber.

    Idempotent: INSERT OR IGNORE on the (subscriber_id, email_n) unique key.
    If the subscriber already has a queued sequence, no duplicate rows appear.
    """
    base_at = base_at or int(time.time())
    with db() as c:
        for email in SEQUENCE:
            scheduled = base_at + email.delay_hours * 3600
            c.execute(
                "INSERT OR IGNORE INTO email_sends "
                "(subscriber_id, email_n, scheduled_at, status) VALUES (?, ?, ?, 'pending')",
                (subscriber_id, email.n, scheduled),
            )


def mark_unsubscribed(subscriber_id: int) -> None:
    now = int(time.time())
    with db() as c:
        c.execute("UPDATE subscribers SET unsubscribed = 1, unsubscribed_at = ? WHERE id = ?",
                  (now, subscriber_id))
        # cancel pending sends
        c.execute("UPDATE email_sends SET status = 'canceled' "
                  "WHERE subscriber_id = ? AND status = 'pending'", (subscriber_id,))


def record_event(subscriber_id: Optional[int], email_n: Optional[int],
                 event: str, link: Optional[str] = None, payload: Optional[dict] = None) -> None:
    """Record an open / click / bounce / complaint."""
    with db() as c:
        c.execute(
            "INSERT INTO engagement_events (subscriber_id, email_n, event, link, ts, payload) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (subscriber_id, email_n, event, link, int(time.time()),
             json.dumps(payload) if payload else None),
        )
        if event == "opened" and subscriber_id and email_n:
            c.execute("UPDATE email_sends SET opened_at = COALESCE(opened_at, ?) "
                      "WHERE subscriber_id = ? AND email_n = ?",
                      (int(time.time()), subscriber_id, email_n))
        if event == "clicked" and subscriber_id and email_n:
            c.execute("UPDATE email_sends SET clicked_at = COALESCE(clicked_at, ?) "
                      "WHERE subscriber_id = ? AND email_n = ?",
                      (int(time.time()), subscriber_id, email_n))


# ──────────────────────────────────────────────────────────────────────────────
# Unsubscribe link signing — HMAC over subscriber_id, no DB lookup needed to verify
# ──────────────────────────────────────────────────────────────────────────────

def _b64(b: bytes) -> str:
    return base64.urlsafe_b64encode(b).rstrip(b"=").decode("ascii")


def _unb64(s: str) -> bytes:
    s += "=" * ((4 - len(s) % 4) % 4)
    return base64.urlsafe_b64decode(s.encode("ascii"))


def make_unsub_token(subscriber_id: int) -> str:
    mac = hmac.new(UNSUB_SECRET.encode(), str(subscriber_id).encode(), hashlib.sha256).digest()
    return f"{subscriber_id}.{_b64(mac[:16])}"


def verify_unsub_token(token: str) -> Optional[int]:
    try:
        sid_str, sig = token.split(".", 1)
        sid = int(sid_str)
    except Exception:
        return None
    expected = hmac.new(UNSUB_SECRET.encode(), str(sid).encode(), hashlib.sha256).digest()
    expected_b64 = _b64(expected[:16])
    if not hmac.compare_digest(sig, expected_b64):
        return None
    return sid


def unsub_url(subscriber_id: int) -> str:
    return f"{BASE_URL}/api/unsubscribe?t={make_unsub_token(subscriber_id)}"


# ──────────────────────────────────────────────────────────────────────────────
# Resend send
# ──────────────────────────────────────────────────────────────────────────────

async def _send_via_resend(client: httpx.AsyncClient, *, to: str,
                           subject: str, html: str, text: str,
                           tags: list[dict] | None = None) -> tuple[bool, str, dict]:
    """Returns (ok, message_id_or_error, raw)."""
    if DRY_RUN:
        log.info("[DRY] would send to=%s subject=%r", to, subject)
        return True, "dry-run", {}
    if TEST_ONLY and to.lower() != TEST_ONLY:
        log.info("[TEST_ONLY] suppress send to=%s (TEST_ONLY=%s)", to, TEST_ONLY)
        return True, "test-only-suppressed", {}

    body = {
        "from": f"{FROM_NAME} <{FROM_EMAIL}>",
        "to": [to],
        "subject": subject,
        "html": html,
        "text": text,
        "reply_to": REPLY_TO,
        "headers": {
            "List-Unsubscribe": f"<{BASE_URL}/api/unsubscribe?t=__TOKEN__>",
            "List-Unsubscribe-Post": "List-Unsubscribe=One-Click",
        },
        "tags": tags or [],
    }
    r = await client.post(
        "https://api.resend.com/emails",
        headers={"Authorization": f"Bearer {RESEND_API_KEY}",
                 "Content-Type": "application/json"},
        json=body,
    )
    raw = {}
    try:
        raw = r.json()
    except Exception:
        raw = {"raw": r.text}
    if r.status_code >= 200 and r.status_code < 300:
        return True, raw.get("id", ""), raw
    return False, f"http_{r.status_code}: {raw}", raw


# ──────────────────────────────────────────────────────────────────────────────
# Scheduler
# ──────────────────────────────────────────────────────────────────────────────

async def _send_one(client: httpx.AsyncClient, row: sqlite3.Row) -> None:
    sub_id = row["subscriber_id"]
    n      = row["email_n"]
    # Look up subscriber
    with db() as c:
        sub = c.execute(
            "SELECT id, email, unsubscribed FROM subscribers WHERE id = ?",
            (sub_id,),
        ).fetchone()
    if not sub:
        with db() as c:
            c.execute("UPDATE email_sends SET status = 'orphaned' WHERE id = ?", (row["id"],))
        return
    if sub["unsubscribed"]:
        with db() as c:
            c.execute("UPDATE email_sends SET status = 'canceled' WHERE id = ?", (row["id"],))
        return

    email = next((e for e in SEQUENCE if e.n == n), None)
    if not email:
        with db() as c:
            c.execute("UPDATE email_sends SET status = 'unknown_email' WHERE id = ?", (row["id"],))
        return

    rendered = render(email,
                      base_url=BASE_URL,
                      unsubscribe_url=unsub_url(sub["id"]))
    # Substitute the List-Unsubscribe header token at send-time
    html = rendered["html"]
    text = rendered["text"]

    ok, msgid_or_err, raw = await _send_via_resend(
        client,
        to=sub["email"],
        subject=rendered["subject"],
        html=html,
        text=text,
        tags=[
            {"name": "sequence", "value": "soap_v1"},
            {"name": "email_n",  "value": f"e{n}"},
        ],
    )
    now = int(time.time())
    with db() as c:
        if ok:
            c.execute(
                "UPDATE email_sends SET status = 'sent', sent_at = ?, resend_id = ?, error = NULL "
                "WHERE id = ?",
                (now, msgid_or_err, row["id"]),
            )
            log.info("sent e%d → %s (resend id=%s)", n, sub["email"], msgid_or_err)
        else:
            c.execute(
                "UPDATE email_sends SET status = 'failed', error = ? WHERE id = ?",
                (msgid_or_err[:500], row["id"]),
            )
            log.warning("send FAILED e%d → %s: %s", n, sub["email"], msgid_or_err)


async def _tick() -> int:
    """One pass of the scheduler. Returns number of sends attempted."""
    if not RESEND_API_KEY and not DRY_RUN:
        log.warning("no RESEND_API_KEY set; scheduler running in no-send mode")
        return 0
    now = int(time.time())
    with db() as c:
        rows = c.execute(
            "SELECT s.* FROM email_sends s "
            "JOIN subscribers sub ON sub.id = s.subscriber_id "
            "WHERE s.status = 'pending' AND s.scheduled_at <= ? "
            "  AND sub.unsubscribed = 0 "
            "ORDER BY s.scheduled_at ASC LIMIT ?",
            (now, BATCH_SIZE),
        ).fetchall()
    if not rows:
        return 0
    async with httpx.AsyncClient(timeout=15) as client:
        await asyncio.gather(*[_send_one(client, r) for r in rows])
    return len(rows)


async def scheduler_loop() -> None:
    log.info("drip scheduler starting (interval=%ds, dry_run=%s, test_only=%r)",
             SCAN_INTERVAL_SECONDS, DRY_RUN, TEST_ONLY or "")
    while True:
        try:
            n = await _tick()
            if n:
                log.info("scheduler: dispatched %d send(s)", n)
        except Exception:
            log.exception("scheduler tick crashed; continuing")
        await asyncio.sleep(SCAN_INTERVAL_SECONDS)


# ──────────────────────────────────────────────────────────────────────────────
# Admin helpers (used by /api/admin/drip endpoints in server.py)
# ──────────────────────────────────────────────────────────────────────────────

def drip_stats() -> dict:
    with db() as c:
        rows = c.execute(
            "SELECT email_n, status, COUNT(*) as count FROM email_sends "
            "GROUP BY email_n, status ORDER BY email_n, status"
        ).fetchall()
        events = c.execute(
            "SELECT event, COUNT(*) as count FROM engagement_events "
            "GROUP BY event ORDER BY event"
        ).fetchall()
        next_due = c.execute(
            "SELECT email_n, scheduled_at, subscriber_id FROM email_sends "
            "WHERE status = 'pending' ORDER BY scheduled_at ASC LIMIT 5"
        ).fetchall()
    return {
        "sends_by_email": [dict(r) for r in rows],
        "events":         [dict(r) for r in events],
        "next_due":       [dict(r) for r in next_due],
        "ts":             int(time.time()),
    }
