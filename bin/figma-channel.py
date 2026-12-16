#!/usr/bin/env python3
"""design-ops: Figma comments as a live channel for Claude Code (MCP over stdio, standard library only).

Watches the comments of one Figma file and pushes them into a running Claude Code session:
  • a round of new comments – once the designer has been quiet for --settle seconds (default 300),
    or at once when a comment or reply says "claude los" / "claude go" (--trigger)
  • a designer reply in a thread – within seconds (the thread works like a chat)
Claude answers with the tools figma_reply / figma_list. Feedback the designer sees in Figma:
  👀 reaction = picked up · ✅ = implemented · ❓ = question in the thread · replies start with 🤖

Start (Claude Code loads it as a development channel, interactive session only):
  .mcp.json: {"mcpServers": {"figma": {"command": "python3", "args": ["<DOPS_HOME>/bin/figma-channel.py", "--file-key", "KEY"]}}}
  claude --dangerously-load-development-channels server:figma
Token: FIGMA_PAT, else the file in FIGMA_PAT_FILE or ~/.config/design-ops/figma-pat (chmod 600), else macOS keychain "figma-pat".
File key: --file-key, else design/figma/state.json → fileKey.
Authors: only comments of --authors reach the session (default "me" = the token's owner, needs scope current_user:read;
  else pass your Figma user id). Anyone who may comment on the file could otherwise steer the session.
Spec: https://code.claude.com/docs/en/channels-reference (research preview – the contract may change).
"""
import argparse, importlib.util, json, os, pathlib, re, subprocess, sys, threading, time, urllib.error, urllib.parse, urllib.request

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("figma_comments", HERE / "figma-comments.py")
fc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(fc)  # parse, build, to_md: same prefixes and export as figma-comments.py

API = os.environ.get("FIGMA_API", fc.API)  # overridable for tests
AI_MARK = "🤖"
PROTOCOLS = ["2024-11-05", "2025-03-26", "2025-06-18", "2025-11-25"]
REPLY_SETTLE = 8  # seconds: a burst of replies arrives as one event
DEFAULT_TRIGGER = r"(?i)\bclaude\b[\s,:!.-]*(los|go|start)\b"
REACT = {"picked": ":eyes:", "implemented": ":white_check_mark:", "question": ":question:"}

INSTRUCTIONS = """Figma comments of the designer's working file arrive here as <channel source="figma" kind="round|reply|pending" comments="12,13">…</channel>.
- kind="round": the designer finished a round of new comments (or wrote "claude los"). Work through them in order; blockers ("!") first.
- kind="reply": the designer answered in a thread (often to your question). Continue that comment.
- kind="pending": threads that were already waiting when this session started. Work on those that still ask for something; leave threads that only say thanks or ok.
The channel has already reacted 👀 on comments it pushed, so the designer knows you have them.
Per comment: do the work in Figma (Figma tools) or in code, then figma_reply with status "implemented" and one sentence on what changed – or status "question" with one concrete question when you need a decision. Never guess on decisions.
Comment numbers are Figma's own (# Figma). Rules from the prefix: "?:" answer, no change; "E:" offer options; "I:" park it and say so; "M:" manual change – never overwrite. Only a human resolves comments (the API cannot anyway).
Keep replies short and in the designer's language. The 🤖 in front of your replies is added for you."""

TOOLS = [
    {"name": "figma_list", "description": "Unresolved comment threads of the Figma file as Markdown (number, element, author, text, replies).",
     "inputSchema": {"type": "object", "properties": {"all": {"type": "boolean", "description": "include resolved threads"}}}},
    {"name": "figma_reply", "description": "Reply in a Figma comment thread (shown with 🤖) and mark it: in_progress, question (adds ❓) or implemented (adds ✅).",
     "inputSchema": {"type": "object", "properties": {
         "comment": {"type": "string", "description": "Figma comment number like 12 or #12, or the comment id"},
         "text": {"type": "string", "description": "One or two short sentences"},
         "status": {"type": "string", "enum": ["in_progress", "question", "implemented"]}},
         "required": ["comment", "text"]}},
]


def is_ai(msg):
    s = (msg or "").lstrip()
    # Figma stores the emoji as its shortcode, so "🤖 text" comes back as ":robot_face: text"
    return s.startswith((AI_MARK, ":robot_face:")) or bool(re.match(r"\[(AI|KI)\b", s))


def allowed(comment, authors):
    u = comment.get("user") or {}
    return str(u.get("id", "")) in authors or u.get("handle", "") in authors


def resolve_authors(spec, figma):
    """--authors: comma-separated Figma user ids (safe) or handles (display names, can be copied); "all" = everyone;
    "me" = the token's owner (needs the token scope current_user:read)."""
    names = [a.strip() for a in (spec or "").split(",") if a.strip()]
    if names == ["all"]:
        return None
    out = set()
    for n in names:
        if n == "me":
            out.add(str(figma.call("GET", "/me")["id"]))
        else:
            out.add(n)
    return out


def read_token():
    t = os.environ.get("FIGMA_PAT", "").strip()
    if t:
        return t
    f = pathlib.Path(os.environ.get("FIGMA_PAT_FILE") or pathlib.Path.home() / ".config" / "design-ops" / "figma-pat")
    if f.exists():
        return f.read_text(encoding="utf-8").strip()
    try:
        return subprocess.run(["security", "find-generic-password", "-s", "figma-pat", "-w"],
                              check=True, capture_output=True, text=True, timeout=10).stdout.strip()
    except Exception:
        raise RuntimeError(f"no Figma token: set FIGMA_PAT or put it in {f} (chmod 600)")


def find_file_key(arg):
    if arg:
        return arg
    p = pathlib.Path("design", "figma", "state.json")
    if p.exists():
        k = json.loads(p.read_text(encoding="utf-8")).get("fileKey")
        if k:
            return k
    raise SystemExit("figma-channel: no file key – pass --file-key or start in a project with design/figma/state.json")


class Figma:
    def __init__(self, key):
        self.key = key

    def call(self, method, path, body=None):
        req = urllib.request.Request(API + path, method=method,
                                     headers={"X-Figma-Token": read_token(), "Content-Type": "application/json"},
                                     data=json.dumps(body).encode() if body is not None else None)
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read() or b"{}")
        except urllib.error.HTTPError as e:
            raise RuntimeError(f"Figma API {e.code}: {e.read().decode(errors='replace')[:300]}")

    def comments(self):
        return self.call("GET", f"/files/{self.key}/comments?as_md=true").get("comments", [])

    def reply(self, root_id, text):
        return self.call("POST", f"/files/{self.key}/comments", {"message": text, "comment_id": root_id})

    def react(self, comment_id, emoji):
        return self.call("POST", f"/files/{self.key}/comments/{comment_id}/reactions", {"emoji": emoji})

    def names(self, ids):
        out = {}
        ids = sorted(i for i in ids if i)
        for i in range(0, len(ids), 50):
            q = urllib.parse.urlencode({"ids": ",".join(ids[i:i + 50]), "depth": 1})
            for nid, n in (self.call("GET", f"/files/{self.key}/nodes?{q}").get("nodes") or {}).items():
                if n and n.get("document"):
                    out[nid] = n["document"].get("name", "")
        return out



class Channel:
    def __init__(self, figma, settle=300, interval=20, trigger=DEFAULT_TRIGGER, out=sys.stdout, clock=time.time, authors=None):
        self.fig, self.settle, self.interval = figma, settle, interval
        self.authors = authors  # None = everyone; else Figma user ids/handles whose comments reach the session
        self.hidden = 0
        self.startup_error = None
        self.trigger = re.compile(trigger)
        self.out, self.clock = out, clock
        self.lock = threading.Lock()
        self.seen, self.roots, self.all = set(), {}, []
        self.round, self.replies = {}, {}  # root id → time first seen (pending, not pushed yet)
        self.last_activity = 0.0
        self.reacted = set()
        self.started = False
        self.primed = False  # baseline taken: only comments after it count as new
        self.error = None

    # ---------- protocol ----------
    def write(self, msg):
        with self.lock:
            self.out.write(json.dumps({"jsonrpc": "2.0", **msg}, ensure_ascii=False) + "\n")
            self.out.flush()

    def notify(self, method, params):
        self.write({"method": method, "params": params})

    def log(self, *a):
        print("figma-channel:", *a, file=sys.stderr, flush=True)

    def handle(self, msg):
        mid, method, params = msg.get("id"), msg.get("method"), msg.get("params") or {}
        if method == "initialize":
            v = params.get("protocolVersion")
            return self.write({"id": mid, "result": {
                "protocolVersion": v if v in PROTOCOLS else "2025-06-18",
                "capabilities": {"experimental": {"claude/channel": {}}, "tools": {}},
                "serverInfo": {"name": "figma", "version": "0.1.0"}, "instructions": INSTRUCTIONS}})
        if method == "notifications/initialized":
            return self.start()
        if method == "ping":
            return self.write({"id": mid, "result": {}})
        if method == "tools/list":
            return self.write({"id": mid, "result": {"tools": TOOLS}})
        if method == "tools/call":
            try:
                text = self.tool(params.get("name"), params.get("arguments") or {})
                return self.write({"id": mid, "result": {"content": [{"type": "text", "text": text}]}})
            except Exception as e:
                return self.write({"id": mid, "result": {"content": [{"type": "text", "text": str(e)}], "isError": True}})
        if mid is not None and method:
            self.write({"id": mid, "error": {"code": -32601, "message": f"Method not found: {method}"}})

    # ---------- comments ----------
    def refresh(self):
        raw = self.fig.comments()
        if self.authors is None:
            self.all = raw
        else:
            # Comments of others never reach the session: anyone who may comment on the file could otherwise steer it.
            self.all = [c for c in raw if allowed(c, self.authors)]
        self.hidden = len(raw) - len(self.all)
        self.roots = {c["id"]: c for c in self.all if not c.get("parent_id")}
        return self.all

    def root_of(self, ref):
        r = str(ref).strip().lstrip("#")
        for c in self.roots.values():
            if c["id"] == r or str(c.get("order_id")) == r:
                return c
        self.refresh()
        for c in self.roots.values():
            if c["id"] == r or str(c.get("order_id")) == r:
                return c
        raise RuntimeError(f"comment {ref} not found")

    def thread_md(self, root_ids, include_resolved=False):
        ids = set(root_ids)
        part = [c for c in self.all if c["id"] in ids or c.get("parent_id") in ids]
        nodes = {(c.get("client_meta") or {}).get("node_id") for c in part if isinstance(c.get("client_meta"), dict)}
        try:
            names = self.fig.names(nodes) if nodes else {}
        except Exception as e:
            self.log("node names:", e)
            names = {}
        return fc.to_md(fc.build(part, names, include_resolved), self.fig.key)

    def waiting(self):
        """Unresolved threads whose last message is the designer's (not 🤖)."""
        last = {}
        for c in sorted(self.all, key=lambda c: c.get("created_at", "")):
            last[c.get("parent_id") or c["id"]] = c
        return [r for r in self.roots.values() if not r.get("resolved_at") and r["id"] in last and not is_ai(last[r["id"]].get("message"))]

    def start(self):
        if self.started:
            return
        self.started = True
        if self.startup_error:
            self.fail(RuntimeError(self.startup_error))
        try:
            self.prime()
        except Exception as e:
            self.fail(e)  # e.g. no token yet: the loop primes on its first successful read
        threading.Thread(target=self.loop, daemon=True).start()

    def prime(self):
        """Baseline: everything that exists now is known; threads still waiting for an answer are announced once."""
        self.refresh()
        self.seen = {c["id"] for c in self.all}
        self.primed = True
        waiting = sorted(self.waiting(), key=lambda c: c.get("created_at", ""))
        if waiting:
            self.push("pending", waiting, f"{len(waiting)} Figma thread(s) were already waiting for an answer when this session started.", react=False)

    def fail(self, e):
        msg = str(e)
        self.log(msg)
        if msg != self.error:  # tell Claude once per distinct problem, not every poll
            self.error = msg
            self.notify("notifications/claude/channel", {"content": f"The Figma channel cannot read comments: {msg}", "meta": {"kind": "error"}})

    def loop(self):
        while True:
            time.sleep(self.interval)
            try:
                self.poll()
                self.error = None
            except Exception as e:
                self.fail(e)

    def poll(self):
        if not self.primed:
            return self.prime()
        self.refresh()
        now = self.clock()
        fire = False
        signals = []  # trigger-only root comments ("claude los")
        for c in sorted(self.all, key=lambda c: c.get("created_at", "")):
            if c["id"] in self.seen:
                continue
            self.seen.add(c["id"])
            msg = c.get("message") or ""
            if is_ai(msg):
                continue
            root = c if not c.get("parent_id") else self.roots.get(c["parent_id"])
            if not root or root.get("resolved_at"):
                continue
            self.last_activity = now
            if self.trigger.search(msg):
                fire = True
                if len(msg.strip()) <= 24:  # "claude los" alone is a signal, not a task
                    if not c.get("parent_id"):
                        signals.append(root["id"])
                    continue
            if not c.get("parent_id"):
                self.round.setdefault(root["id"], now)
            elif root["id"] not in self.round:
                self.replies.setdefault(root["id"], now)
        if fire and not self.round and not self.replies and signals:
            # a signal with nothing new: hand the signal itself over, so the designer still gets an answer
            roots = [self.roots[i] for i in signals if i in self.roots]
            self.push("round", roots, "The designer wrote \"claude los\" but there is no new comment in this round. "
                      "Reply to that comment briefly (status implemented) that nothing new was open, and name threads still waiting, if any.")
            return
        if self.round and (fire or now - self.last_activity >= self.settle):
            roots = [self.roots[i] for i in self.round if i in self.roots]
            self.round = {}
            self.push("round", roots, f"The designer sent a round of {len(roots)} Figma comment(s).")
        if self.replies and (fire or now - max(self.replies.values()) >= REPLY_SETTLE):
            roots = [self.roots[i] for i in self.replies if i in self.roots]
            self.replies = {}
            self.push("reply", roots, f"The designer replied in {len(roots)} Figma thread(s).", react=False)

    def push(self, kind, roots, intro, react=True):
        if not roots:
            return
        roots = sorted(roots, key=lambda c: c.get("created_at", ""))
        if react:
            for r in roots:
                self.mark(r["id"], "picked")
        nums = ",".join(str(r.get("order_id") or r["id"]) for r in roots)
        self.notify("notifications/claude/channel", {"content": f"{intro}\n\n{self.thread_md([r['id'] for r in roots])}",
                                                     "meta": {"kind": kind, "comments": nums}})

    def mark(self, root_id, what):
        if (root_id, what) in self.reacted:
            return
        try:
            self.fig.react(root_id, REACT[what])
            self.reacted.add((root_id, what))
        except Exception as e:
            self.log(f"reaction {REACT[what]}:", e)  # feedback is nice to have; never block the work

    def tool(self, name, args):
        if name == "figma_list":
            self.refresh()
            roots = [r["id"] for r in self.roots.values() if args.get("all") or not r.get("resolved_at")]
            md = self.thread_md(roots, include_resolved=bool(args.get("all")))
            if self.hidden:
                md += f"\n\n({self.hidden} comment(s) by other people are not shown; the designer passes them on if needed.)"
            return md
        if name == "figma_reply":
            root = self.root_of(args.get("comment", ""))
            text = str(args.get("text") or "").strip()
            if not text:
                raise RuntimeError("text must not be empty")
            res = self.fig.reply(root["id"], f"{AI_MARK} {text}")
            if res.get("id"):
                self.seen.add(res["id"])  # our own reply is not news
            status = args.get("status")
            if status in ("in_progress", "question", "implemented"):
                self.mark(root["id"], "picked" if status == "in_progress" else status)
            return f"#{root.get('order_id', '–')} replied" + (f" ({status})" if status else "")
        raise RuntimeError(f"unknown tool: {name}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--file-key")
    ap.add_argument("--settle", type=float, default=300, help="seconds of quiet before a round is pushed (default 300)")
    ap.add_argument("--interval", type=float, default=20, help="seconds between Figma checks (default 20)")
    ap.add_argument("--authors", default="me", help='whose comments reach the session: Figma user ids or handles, comma-separated; '
                    '"me" = token owner (default, needs scope current_user:read), "all" = everyone')
    ap.add_argument("--trigger", default=DEFAULT_TRIGGER, help='regex that sends the round at once (default: "claude los|go|start")')
    a = ap.parse_args()
    fig = Figma(find_file_key(a.file_key))
    try:
        authors = resolve_authors(a.authors, fig)
    except Exception as e:
        authors = set()  # fail closed: nobody's comments, the session learns why from the error event
        authors_error = f"cannot resolve --authors {a.authors!r} ({e}). Pass your Figma user id with --authors."
    else:
        authors_error = None
    ch = Channel(fig, settle=a.settle, interval=a.interval, trigger=a.trigger, authors=authors)
    if authors_error:
        ch.startup_error = authors_error
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except ValueError:
            ch.write({"id": None, "error": {"code": -32700, "message": "Parse error"}})
            continue
        ch.handle(msg)


if __name__ == "__main__":
    main()
