<div align="center">

# 🔎 Agent Threads

**Spotlight for every coding agent's conversations, inside Herdr.**

<img alt="Herdr: mod" src="https://img.shields.io/badge/Herdr-mod-cba6f7?style=flat-square&labelColor=1e1e2e"> <img alt="macOS: ✓" src="https://img.shields.io/badge/macOS-✓-89b4fa?style=flat-square&labelColor=1e1e2e"> <img alt="works with: 11 harnesses" src="https://img.shields.io/badge/works%20with-11%20harnesses-89b4fa?style=flat-square&labelColor=1e1e2e"> <img alt="data: 100% local" src="https://img.shields.io/badge/data-100%%20local-a6e3a1?style=flat-square&labelColor=1e1e2e"> <img alt="license: MIT" src="https://img.shields.io/badge/license-MIT-f9e2af?style=flat-square&labelColor=1e1e2e">

<img src="preview.png" alt="Agent Threads" width="820">

<sub>The preview uses made-up conversations. No real history is in this repository.</sub>

</div>

Search what you and your agents said in **Claude Code, Codex, Antigravity, Kiro, Cursor, Hermes, OpenCode, Pi, Gemini CLI, Copilot CLI and Ollama**, preview the thread, and press **Enter** to pick it back up right where it was.

## ✨ What you get

| | | |
|---|---|---|
| 🔎 | **One search, every harness** | Titles, folders and what you or the agent said all match. The exact phrase ranks first. |
| 👀 | **Preview before you jump** | The matching messages, rendered as markdown, with who said what and when. |
| ↩️ | **Resume in one key** | Enter opens the thread in a new tab, in its own folder, with the harness's own resume command. |
| 🎯 | **Never twice** | If the thread is already running in Herdr, Enter goes to it instead of starting a copy. |
| 🏷️ | **Filters** | Chips for each harness, **THIS PROJECT** and **2 WEEKS**. |
| 🔒 | **Private** | Reads each tool's history read-only and keeps its own index owner-only. No network. |

<details>
<summary><b>Where it reads each harness</b></summary>

| Harness | Reads | Enter runs |
|---|---|---|
| Claude Code | `~/.claude/projects/*/*.jsonl` | `claude --resume <id>` |
| Codex | `~/.codex/state_*.sqlite` and rollouts | `codex resume <id>` |
| Antigravity | `~/.gemini/antigravity*/brain/…/transcript*.jsonl` | opens the project in Antigravity |
| Kiro CLI | `~/.kiro/sessions`, `kiro-cli/data.sqlite3` | `kiro-cli chat --resume-id <id>` |
| Cursor | `~/.cursor/chats/*/*/store.db`, IDE `agent-transcripts` | `agent --resume <id>` |
| Hermes | `~/.hermes/state.db` | `hermes --resume <id>` |
| OpenCode | `~/.local/share/opencode/opencode.db` | `opencode --session <id>` |
| Pi, oh-my-pi, omo | `sessions/*/*.jsonl` | `pi --session <file>` … |
| Gemini CLI | `~/.gemini/tmp/*/chats/session-*.json` | `gemini --resume <id>` |
| Copilot CLI | `~/.copilot/session-state` | `copilot --resume <id>` |
| Ollama | `~/.ollama/history` (prompts only) | search only |

For scripts and agents, a deep link resumes or focuses one thread:

```sh
herdr-app do tab.new '{"mod":"agent-threads","props":{"resume":"claude:<session id>"}}'
```
</details>

## 🚀 Install

**One command** (macOS, with [Herdr App](https://herdr.dev) installed):

```sh
curl -fsSL https://raw.githubusercontent.com/NebulaTris/herdr-agent-threads/main/install.sh | sh
```

It copies `mods/agent-threads` into Herdr and binds **⌘⇧K** (only if that key is free in your `keys.json`), then checks it. No restart: Herdr picks it up live. Running it again updates (your old copy is backed up). [Read the script](install.sh) first if you like.

<details>
<summary><b>Other ways</b></summary>

**Ask your Herdr agent:**

> Add the Herdr mod at https://github.com/NebulaTris/herdr-agent-threads. Read every file first, keep my existing mods and keys, and check it.

**By hand:**

```sh
git clone https://github.com/NebulaTris/herdr-agent-threads
cp -R herdr-agent-threads/mods/agent-threads ~/.config/herdr-app/mods/
herdr-app check ~/.config/herdr-app/mods/agent-threads
```

Then add `"cmd-shift-k"` from this repo's `keys.json` to the `global` section of yours.
</details>

### Needs

- [Herdr App](https://herdr.dev) on macOS or Linux
- `python3` with SQLite FTS5 (macOS's own Python has it). Standard library only: nothing to `pip install`.

## 🎮 Use

| Do | What happens |
|---|---|
| ⌘⇧K | open it (or the palette: **Agent Threads**) |
| type | search |
| ↑ ↓ | pick a thread |
| Enter | resume it, or go to it if it's running |
| Esc | close |
| REFRESH | read what's new |

## 🔒 What it runs

Reads each harness's history (SQLite opened read-only; a locked database is read from a private copy) and never writes to it. No network requests. Its index, `~/.config/herdr-app/data/agent-threads/threads.sqlite`, holds conversation text, so it's owner-only (0600); delete it any time and it's rebuilt. Only your messages and the agent's replies are indexed: no tool output, injected instructions or slash commands.

## 🧰 Troubleshooting

| If… | Then… |
|---|---|
| A harness is missing | It only shows harnesses with history on this machine. Press **REFRESH** after using one. |
| A chip turns pink | That harness's history couldn't be read (hover for why); the others still work. Please open an issue with the version. |
| Enter does nothing for Antigravity / Cursor IDE | They can't resume a chat from a terminal: Enter opens the project in the app instead. |

## 🗑️ Uninstall

```sh
curl -fsSL https://raw.githubusercontent.com/NebulaTris/herdr-agent-threads/main/install.sh | sh -s -- --uninstall
```

Moves the mod to `~/.config/herdr-app/backup-mods/` (nothing is deleted) and unbinds only the keys it added.

## 🧩 The family

Small mods that work alone and better together. They come from [Pixel HQ Plus](https://github.com/NebulaTris/herdr-pixel-hq-plus), a pixel-art office layout for Herdr with all of them (27 mods).

| | Mod | What it does |
|---|---|---|
| 🔎 | **Agent Threads** (you're here) | Spotlight for every coding agent's conversations, inside Herdr. |
| 🏢 | [**Harness HQ**](https://github.com/NebulaTris/herdr-harness-hq) | Every coding-agent harness, as a pixel pet at its desk. |
| 🌐 | [**Pixel Browser**](https://github.com/NebulaTris/herdr-pixel-browser) | Open your agents' links in a real browser, inside Herdr. |
| 🐕 | [**Dispatch**](https://github.com/NebulaTris/herdr-dispatch) | Who's stuck, and why. Plus tasks by voice or text. |
| 🎙️ | [**Voice**](https://github.com/NebulaTris/herdr-voice) | Talk to any CLI agent in Herdr. Local Whisper, one key. |

## 🛠️ For contributors

[`RECIPE.md`](RECIPE.md) is the full brief: what it looks like, how it behaves, what it's built from and what to watch out for. Another agent can rebuild the mod from it.

```sh
python3 -m unittest discover -s mods/agent-threads -p 'test_*.py'
```

## 🙏 Credits

The pets come from [Pixel HQ](https://github.com/bnhan2710/pixel-hq) (MIT). The idea grew from [herdr-codex-search](https://github.com/vaibhav0806/herdr-codex-search). Made by [@NebulaTris](https://github.com/NebulaTris) with Claude. MIT licensed.
