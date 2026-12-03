# Agent Threads

**Spotlight-style search for every coding agent's conversations, inside [Herdr](https://herdr.dev).**

Search what you and your agents said, preview the thread, and press Enter to pick it back up, whichever harness it was in.

![Agent Threads with sample conversations](preview.png)

*The preview uses made-up conversations (`docs/make-demo.py`). No real history is in this repository.*

## Harnesses

| Harness | Reads | Enter does |
|---|---|---|
| **Claude Code** | `~/.claude/projects/*/*.jsonl` (`$CLAUDE_CONFIG_DIR`) | `claude --resume <id>` |
| **Codex** | `~/.codex/state_*.sqlite` and rollouts (`$CODEX_HOME`), archived threads included | `codex resume <id> --no-daemon --cd <folder>` |
| **Antigravity** | `~/.gemini/antigravity*/brain/*/…/transcript*.jsonl`; the folder comes from the active document | opens the project in Antigravity.app (it can't resume a thread from a terminal) |
| **Kiro CLI** | 3.0 `~/.kiro/sessions/*/sess_*`, 2.x `~/.kiro/sessions/cli`, and `kiro-cli/data.sqlite3` (`conversations_v2`, `conversations`) | `kiro-cli chat --resume-id <id>` (1.x: `--resume` in its folder) |
| **Cursor** | CLI chats `~/.cursor/chats/*/*/store.db`; IDE transcripts `~/.cursor/projects/*/agent-transcripts` | `agent --resume <id>`; IDE chats open the project in Cursor |
| **Hermes** | `~/.hermes/state.db` | `hermes --resume <id>` |
| **OpenCode** | `~/.local/share/opencode/opencode.db` and the older `storage/` | `opencode <folder> --session <id>` |
| **Pi, oh-my-pi, omo** | `sessions/*/*.jsonl` in each agent folder | `pi --session <file>`, `omp --resume <file>`, `omo --session <file>` |
| **Gemini CLI** | `~/.gemini/tmp/*/chats/session-*.json` | `gemini --resume <id>` in the session's project folder (Gemini files sessions under a hash of that folder; Agent Threads finds it by hashing the folders under your home) |
| **Copilot CLI** | `~/.copilot/session-state` (its event log format is only partly documented: tested on sample data) | `copilot --resume <id>` |
| **Ollama** | `~/.ollama/history` (Ollama keeps your prompts, not its replies) | search only |

If the thread is already running in a Herdr terminal, Enter goes to it instead of starting a second copy. If it's open outside Herdr, Agent Threads says so and doesn't start it twice (Claude Code's session files and `lsof` tell it which process has it open).

## Install

Ask your agent in Herdr:

> Read ~/.config/herdr-app/AGENTS.md, then add this mod: https://github.com/NebulaTris/herdr-agent-threads. Read every file first, keep my existing mods and keys, and check the installed mod.

Or by hand, from this repository's root:

```sh
home="${HERDR_APP_HOME:-$HOME/.config/herdr-app}"
test ! -e "$home/mods/agent-threads" && cp -R mods/agent-threads "$home/mods/"
herdr-app check "$home/mods/agent-threads"
herdr-app do mod.open --name agent-threads
```

Then, if `cmd-shift-k` is free in your `keys.json`, merge `keys.json` from here into its `global` section (don't replace your file). It also opens from the command palette: **Agent Threads**.

**Needs:** Herdr (macOS or Linux) and `python3` with SQLite FTS5 (macOS's own Python has it). Standard library only: nothing to `pip install`.

## Use

- Type: titles, folders and what you or the agent said all match. The exact phrase ranks first.
- Chips filter by harness, **THIS PROJECT** (the folder you're in) or **2 WEEKS**.
- `↑` `↓` to pick, the right side previews the matching messages, **Enter** resumes. **Esc** closes. **REFRESH** reads what's new.

**For scripts and agents**, a deep link resumes (or focuses) one thread:

```sh
herdr-app do tab.new '{"mod":"agent-threads","props":{"resume":"claude:<session id>"}}'
```

## Privacy

Everything stays on your machine. Agent Threads only reads each harness's history (SQLite read-only; a locked database is read from a private copy) and never writes to it. It makes no network requests. Its own index, `<herdr home>/data/agent-threads/threads.sqlite`, holds conversation text, so it's created owner-only (0600). Delete it any time; it's rebuilt. Only user and assistant text is indexed: tool output, injected instructions and slash commands are left out.

## Checks

```sh
python3 -m unittest discover -s mods/agent-threads -p 'test_*.py'   # 14 tests, synthetic history for every harness
herdr-app check "$PWD/mods/agent-threads"
```

The Claude Code, Codex, Antigravity and OpenCode readers were also checked against a real history: every thread found, message counts identical to an independent reading, previews verbatim, and resumes run end to end. The Kiro and Cursor readers are tested on fixtures shaped like their documented formats.

## Credits

The pets come from [Pixel HQ](https://github.com/bnhan2710/pixel-hq) (MIT) via Pixel HQ Plus. The design follows [herdr-codex-search](https://github.com/vaibhav0806/herdr-codex-search). See `mods/agent-threads/NOTICE`.
