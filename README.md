# sessions

**Type what you remember. Press Enter to pick up where you left off.**

You remember asking whether an accelerometer could measure road vibration. Was that Claude Code or Codex? On your laptop or the Mac at your desk? From any directory:

```sh
sessions accelerometer vibration
```

![Two Mac mini sessions matching “accelerometer vibration,” with “Gather bike vibration ideas” selected and its original prompt visible in the preview.](docs/search-results.png)

One picker searches your Claude Code and Codex conversations across projects. Connect a second Mac over SSH and its sessions appear alongside the local ones. Arrow down to recognize the exchange in the preview. Press **Enter** and the original agent opens that same thread, in its project directory, on the Mac where you left it. If that’s the other Mac, `sessions` handles the SSH hop.

## Finding a thread

- **A couple of words are enough.** If you wrote “accelerometer” and the assistant said “vibration” three replies later, the conversation matches. Search covers what you and the assistant said and skips tool output.
- **Search from either Mac.** Each machine keeps its own index. The device column tells you where a result lives before you open it.
- **Just browsing?** Run `sessions` on its own for recent conversations, newest first. Browsing and search skip subagents and scripted runs, including `codex exec` and `claude -p`. Existing shortcuts using `--all` still work and show the same interactive sessions.

Type to narrow the result list, use ↑/↓ to select, Ctrl-/ to toggle the preview, or Esc to exit.

## Install on macOS

Tested on Apple Silicon with Homebrew Python 3 and fzf 0.74. Install the Claude Code or Codex CLI for the sessions you want to resume.

```sh
brew install python fzf
git clone https://github.com/haydenholligan/sessions.git
mkdir -p ~/.local/bin
ln -s "$PWD/sessions/sessions" ~/.local/bin/sessions
```

Run these commands from the directory where you keep your checkouts. Put `~/.local/bin` on your PATH, or invoke `~/.local/bin/sessions` directly. Pull updates in the checkout. For a shorter command, add `alias ssa='sessions'` to your shell configuration.

## Include a second Mac

The default is local search. To search two Macs, install the picker at `~/.local/bin/sessions` on both. Set up key-based SSH so each Mac can reach the other without a password prompt. On each Mac create `~/.config/sessions/config.json` (create the parent directory first).

| Location | Example file contents |
|---|---|
| Laptop | `{"device":"laptop","peer":"desktop-ssh"}` |
| Desktop | `{"device":"desktop","peer":"laptop-ssh"}` |

`device` is the label in the picker. Use distinct labels on the two Macs. `peer` is the **other Mac’s SSH host alias**, as used by `ssh desktop-ssh` or `ssh laptop-ssh`. Test each alias once before using the picker. Remote resume uses the peer’s interactive zsh login environment to locate the agent CLI.

### Resume over Eternal Terminal

Remote sessions open with SSH by default. To use Eternal Terminal, install the ET client on the Mac running the picker, set up an ET server on its peer, and add `resume_command` to the client’s config:

```json
{"device":"laptop","peer":"desktop-ssh","resume_command":["et","{peer}","--command"]}
```

The picker replaces a standalone `{peer}` argument with the configured host and appends the remote shell command as one argument. If a wrapper already selects the host, use its name and command flag, for example `["et-desktop","--command"]`. Search and previews still use SSH.

## Data and scope

The picker reads Claude Code transcripts under `~/.claude/projects` and Codex transcripts under `~/.codex/sessions`. It searches plain JSONL files and skips individual lines larger than 500,000 bytes during indexing. The index in `~/.cache/sessions` contains conversation text. Removing that directory clears the cache; the next search rebuilds it from the transcripts.

With a peer configured, each Mac searches its own files. Queries, matching result metadata and requested previews travel over SSH. If the peer is unreachable, the picker can still show local results.
