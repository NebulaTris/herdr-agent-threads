"""Writes a sample home folder of made-up agent conversations, for Agent Threads screenshots and demos.
Nothing here is real. Usage: python3 make-demo.py /tmp/agent-threads-demo
Then: herdr-app do tab.new '{"mod":"agent-threads","props":{"demo":"/tmp/agent-threads-demo"}}'"""
import json
import os
import sqlite3
import sys
import time
from pathlib import Path

home = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/demo")
proj = home / "code" / "orbit-api"
(proj / ".git").mkdir(parents=True, exist_ok=True)
web = home / "code" / "lumen-web"
(web / ".git").mkdir(parents=True, exist_ok=True)
P, W = str(proj), str(web)
now = time.time()


def w(path, text, ago_h=0):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    t = now - ago_h * 3600
    os.utime(path, (t, t))


def jl(*rows):
    return "\n".join(json.dumps(r) for r in rows) + "\n"


# Claude Code
w(home / ".claude/projects/-code-orbit-api/1b7e2c40-0001.jsonl", jl(
    {"type": "user", "cwd": P, "message": {"role": "user", "content": "The websocket reconnect test is flaky on CI. Can you find out why?"}},
    {"type": "assistant", "cwd": P, "message": {"role": "assistant", "content": [{"type": "text", "text": "Found it: the reconnect **backoff never resets** after a successful connection, so the third retry waits 32 s and the test times out at 30 s.\n\n- Reset `attempt` in `onOpen()`\n- Cap the delay at 5 s in tests"}]}},
    {"type": "user", "cwd": P, "message": {"role": "user", "content": "Nice. Add jitter too so a fleet of clients doesn't reconnect at once."}},
    {"type": "assistant", "cwd": P, "message": {"role": "assistant", "content": [{"type": "text", "text": "Added full jitter: `delay = random(0, min(cap, base * 2^attempt))`. The flaky test now passes 200/200 runs."}]}},
    {"type": "ai-title", "aiTitle": "Fix flaky websocket reconnect"}), 1)
w(home / ".claude/projects/-code-lumen-web/1b7e2c40-0002.jsonl", jl(
    {"type": "user", "cwd": W, "message": {"role": "user", "content": "Write a migration plan from webpack to vite for lumen-web"}},
    {"type": "assistant", "cwd": W, "message": {"role": "assistant", "content": [{"type": "text", "text": "Plan: 1) move env vars to `import.meta.env`, 2) replace the SVG loader, 3) switch Jest to Vitest. Dev server start goes from 41 s to 1.2 s."}]}},
    {"type": "ai-title", "aiTitle": "Webpack to Vite migration plan"}), 26)
# Codex
w(home / ".codex/sessions/2026/12/01/rollout-2026-12-01T10-00-00-0199aaaa-bbbb-cccc-dddd-000000000001.jsonl", jl(
    {"type": "session_meta", "payload": {"cwd": P}},
    {"type": "event_msg", "payload": {"type": "user_message", "message": "Add cursor pagination to GET /invoices"}},
    {"type": "event_msg", "payload": {"type": "agent_message", "message": "Added `?cursor=` and `?limit=` (max 100). The cursor is the last invoice's `(created_at, id)`, base64-encoded, so pages stay stable while new invoices arrive."}}), 5)
# Antigravity
w(home / ".gemini/antigravity-ide/brain/5c1d0e7a-demo/.system_generated/logs/transcript.jsonl", jl(
    {"type": "USER_INPUT", "created_at": "2026-12-02T09:00:00Z", "content": f"<USER_REQUEST>\nMake the pricing page hero feel calmer: less gradient, more air\n</USER_REQUEST>\n<ADDITIONAL_METADATA>\nActive Document: {W}/src/pages/pricing.tsx (LANGUAGE_TSX)\n</ADDITIONAL_METADATA>"},
    {"type": "PLANNER_RESPONSE", "content": "I swapped the three-stop gradient for a single soft wash, raised the hero padding from 48 to 96 px and set the headline in 56 px with tighter tracking."}), 30)
# Kiro (CLI 3.0)
w(home / ".kiro/sessions/ws1/sess_demo1/session.json", json.dumps({"id": "sess_demo1", "title": "Terraform drift on the assets bucket", "workspacePaths": [P], "createdAt": "2026-11-30T10:00:00Z", "lastModifiedAt": "2026-11-30T11:00:00Z"}), 70)
w(home / ".kiro/sessions/ws1/sess_demo1/messages.jsonl", jl(
    {"payload": {"type": "user", "content": "Why does terraform plan keep showing drift on the assets bucket?"}},
    {"payload": {"type": "assistant", "content": "The bucket's ACL is managed twice: by `aws_s3_bucket_acl` and by the legacy `acl` argument. Remove the argument and import the ACL resource."}}), 70)
# Cursor (IDE transcript)
slug = W.strip("/").replace("/", "-")  # Cursor names a project folder after its path
w(home / ".cursor/projects" / slug / "agent-transcripts/c0ffee01/c0ffee01.jsonl", jl(
    {"role": "user", "message": {"content": [{"type": "text", "text": "<user_query>\nThe sidebar janks when I scroll the docs page\n</user_query>"}]}},
    {"role": "assistant", "message": {"content": [{"type": "text", "text": "The scroll handler reads `offsetTop` and writes styles in the same frame. Moving it to an IntersectionObserver removes the layout thrash: 60 fps again."}]}}), 50)
# Hermes
(home / ".hermes").mkdir(parents=True, exist_ok=True)
db = sqlite3.connect(home / ".hermes/state.db")
db.execute("CREATE TABLE IF NOT EXISTS sessions (id TEXT, title TEXT, cwd TEXT, started_at REAL, ended_at REAL, parent_session_id TEXT, archived INTEGER)")
db.execute("CREATE TABLE IF NOT EXISTS messages (id INTEGER PRIMARY KEY, session_id TEXT, role TEXT, content TEXT, timestamp REAL)")
db.execute("DELETE FROM sessions"); db.execute("DELETE FROM messages")
db.execute("INSERT INTO sessions VALUES ('hm1','Morning briefing',?,?,?,NULL,0)", (P, now - 90000, now - 89000))
db.executemany("INSERT INTO messages (session_id, role, content, timestamp) VALUES (?,?,?,?)",
               [("hm1", "user", "What's on my plate today?", now - 90000), ("hm1", "assistant", "Two reviews waiting, the invoices API ships at 3 pm, and the on-call handover is at 6.", now - 89990)])
db.commit(); db.close()
# OpenCode
od = home / ".local/share/opencode"; od.mkdir(parents=True, exist_ok=True)
db = sqlite3.connect(od / "opencode.db")
db.execute("CREATE TABLE IF NOT EXISTS session_v2 (id TEXT, directory TEXT, title TEXT, time_created INTEGER, time_updated INTEGER, parent_id TEXT, time_archived INTEGER)")
db.execute("CREATE TABLE IF NOT EXISTS session_message (id TEXT, session_id TEXT, type TEXT, seq INTEGER, data TEXT)")
db.execute("DELETE FROM session_v2"); db.execute("DELETE FROM session_message")
db.execute("INSERT INTO session_v2 VALUES ('ses_demo1',?, 'Rust borrow checker in the worker pool', ?, ?, NULL, NULL)", (P, int((now - 200000) * 1000), int((now - 199000) * 1000)))
db.executemany("INSERT INTO session_message VALUES (?,?,?,?,?)", [
    ("m1", "ses_demo1", "user", 1, json.dumps({"text": "borrowed value does not live long enough in spawn"})),
    ("m2", "ses_demo1", "assistant", 2, json.dumps({"content": [{"type": "text", "text": "Clone the `Arc` before `tokio::spawn` and move the clone in; the closure must own everything it touches."}]}))])
db.commit(); db.close()
# Gemini CLI
import hashlib
w(home / ".gemini/tmp/h1/chats/session-g1.json", json.dumps({"sessionId": "g1", "projectHash": hashlib.sha256(P.encode()).hexdigest(), "lastUpdated": "2026-11-28T10:00:00Z", "messages": [
    {"type": "user", "content": "Explain kubernetes operators like I'm new to it"},
    {"type": "gemini", "content": "An operator is a controller that knows one app: it watches a custom resource and keeps the real world matching it."}]}), 120)
print(home)
