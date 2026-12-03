# Agent Threads

A Spotlight-style dialog that searches the local conversations of every coding-agent harness (Claude Code, Codex, Antigravity, Kiro, Cursor, Hermes, OpenCode, Pi / oh-my-pi / omo, Gemini CLI, Copilot CLI, Ollama) and resumes one in a Herdr tab. The preview image shows made-up conversations.

![Agent Threads](preview.png)

This is the brief for building Agent Threads from an empty folder. The files in this repo are one build of it.

## What you see

- A 1120 px dialog, 74 % of the window high, in a pixel style: hard 2 px notched frames with a 2 px offset shadow (`#45475a` frame, `#1e1e2e` fill, `#11111b` shadow), JetBrains Mono, bold upper-case labels, Catppuccin Mocha colours. Accent mauve `#cba6f7`.
- A 58 px search line: a pixel magnifier (10 × 10 cells), a 19 px input, an `ESC` chip.
- A chip row: `ALL n`, one chip per harness that has history (Herdr's own icon from `icons/<key>.svg`, name, count), a divider, `THIS PROJECT` (when a folder is focused), `2 WEEKS`, and the result count on the right.
- A 400 px results list of 64 px rows: a still pixel pet for the harness (30 px), the title, a date (`TODAY`, `YESTERDAY`, `3D AGO`, `NOV 28`), a snippet around the match, and `HARNESS · project · YOU SAID / IT SAID`. The selected row is a mauve pixel box.
- A preview: a celebrating pet (46 px), `HARNESS · DATE`, the title, the folder, a divider, then up to four messages: a lamp and `YOU` (blue `#89b4fa`) or the harness name (peach `#fab387`), the date, and the text as markdown.
- A 40 px footer: `↑↓ SELECT`, a lamp with `N INDEXED · REFRESH` (green, blue while indexing, pink with the error when a harness couldn't be read), and the action button: `↵ RESUME IN NEW TAB`, `↵ GO TO IT · RUNNING NOW`, or `↵ OPEN IN ANTIGRAVITY / CURSOR`.

## How it behaves

- Opening indexes what changed (in 4 s batches, newest first) and then searches; typing searches after 160 ms. Late answers never overwrite newer ones.
- Matching: the exact phrase in a message ranks first (200), then all words as word-prefixes in the title (100), the folder or id (25), the whole query in the title (60), then message relevance (bm25, up to 30). Up to 80 results.
- `↑` `↓`, the wheel, or a click select; Enter or the button resumes; Esc closes.
- Resume re-checks the thread first. If a Herdr terminal has it open (its foreground pid is one Claude's `sessions/<pid>.json` or `lsof` names, or its argv holds the id), it's focused. If a process outside Herdr has it, the dialog says so and starts nothing. Otherwise: a new tab in a local space whose folder is the thread's folder, else a new local space, running the harness's resume argv. `open` kinds run `open -a <App> <folder>`.
- Props: `{resume: "<harness>:<id>"}` resumes that thread and closes its own tab (errors become a toast); `{demo: "<folder>", closeAfter: s}` reads a sample home made by `docs/make-demo.py`.

## Built from

- `mods/agent-threads/mod.json`: `place: "none"`, an overlay `{kind: "dialog", frame: "none", width: 1120, height: 0.74}`, a palette entry `mod.open {name: "agent-threads"}`.
- `main.js`: a GPUI `View` with `InputState`/`Input`, `TextView.markdown`, flex rows, `.on_size_change`, `.on_scroll_wheel`. Herdr APIs: `appHome`, `props`, `focused`, `spaces`, `terminals`, `panes`, `exec`, `run`, `notify`, `closeOverlay`, `checking`. Commands: `tab.new`, `space.new`, `agent.focus`, `pane.close`, `overlay.close`.
- `duck.js` + `species-plus.js`: the pixel pets (from Pixel HQ, MIT), drawn still.
- `search.py`: Python standard library only. `sync | search | detail | harnesses`, JSON out. One adapter per harness yields threads (id, title, folder, time, source stamp, resume, a message loader); messages are user and assistant text only. Index: SQLite with FTS5 (`unicode61 remove_diacritics 2`) at `<appHome>/data/agent-threads/threads.sqlite`, 0600, WAL, a `sync.lock` with `fcntl`. A thread is re-read when its source stamp (inode, size, mtime, or a content hash for database rows) or the reader version changes.

## Watch out

- Every source is someone else's: open SQLite read-only, and when that fails (WAL without write access) read a private copy. Never write to them. Don't index tool output, system or injected instructions, Claude sub-agent transcripts, Cursor `subagents/`, or Codex automation threads.
- Formats change between versions: keep each adapter defensive, report a harness that fails in `errors` without stopping the others, and bump `PARSER` when a reader changes so old indexes are re-read.
- Two processes can open a new index at once: retry its setup while "locked".
- Kiro 1.x keeps one conversation per folder with no id: resume with `kiro-cli chat --resume` in that folder.
- OpenCode can store a prompt JSON-encoded, and its titles can be quoted: decode and strip.
- Antigravity's `.pb` conversations are encrypted; read the brain's `transcript.jsonl` (prefer `transcript_full.jsonl`). Its folder is the git root above the active document.
- A thread that's running must never be started twice.
- `herdr-app check` checks the first render only; test the dialog with real or demo history.

## Done when

- `python3 -m unittest discover -s mods/agent-threads -p 'test_*.py'` passes (14 tests: every harness indexed, bodies found, titles and folders, noise left out, filters, resume commands, exact-phrase ranking, a reader change re-reads, OpenCode quoting, Kiro counts, Cursor transcripts and sub-agents, a running Claude session detected, sources untouched and the index 0600).
- `herdr-app check mods/agent-threads` passes and the dialog finds, previews and resumes a thread.
- The repository holds no real history: only code, tests, `docs/make-demo.py`, this recipe, the README and a preview of sample data.
