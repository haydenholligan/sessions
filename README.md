# sessions

Find a Claude Code or Codex conversation from a phrase you remember. Preview the matching messages, then press Enter to resume the session in its original working directory. Search one Mac locally, or include a second Mac over SSH.

```sh
sessions                   # browse recent sessions
sessions language transfer # find both words, even across separate messages
sessions --all bike        # include scripted runs
```

Search is case-insensitive and matches substrings in user and assistant messages. Results are sorted by transcript modification time. Type in the picker to narrow the results, use ↑/↓ to select, Ctrl-/ to toggle the preview, or Esc to exit.

## Install on macOS

Tested on Apple Silicon with Homebrew Python 3 and fzf 0.74. Install the Claude Code or Codex CLI for the sessions you want to resume.

```sh
brew install python fzf
git clone https://github.com/haydenholligan/sessions.git
mkdir -p ~/.local/bin
ln -s "$PWD/sessions/sessions" ~/.local/bin/sessions
```

Run these commands from the directory where you keep your checkouts. Put `~/.local/bin` on your PATH, or invoke `~/.local/bin/sessions` directly. Pull updates in the checkout. For a shorter command, add `alias ssa='sessions --all'` to your shell configuration.

## Include a second Mac

The default is local search. To search two Macs, install the picker at `~/.local/bin/sessions` on both. Set up key-based SSH so each Mac can reach the other without a password prompt. On each Mac create `~/.config/sessions/config.json` (create the parent directory first).

| Location | Example file contents |
|---|---|
| Laptop | `{"device":"laptop","peer":"desktop-ssh"}` |
| Desktop | `{"device":"desktop","peer":"laptop-ssh"}` |

`device` is the label in the picker. Use distinct labels on the two Macs. `peer` is the **other Mac’s SSH host alias**, as used by `ssh desktop-ssh` or `ssh laptop-ssh`. Test each alias once before using the picker. Remote resume uses the peer’s interactive zsh login environment to locate the agent CLI.

## Data and scope

The picker reads Claude Code transcripts under `~/.claude/projects` and Codex transcripts under `~/.codex/sessions`. It searches plain JSONL files and skips individual lines larger than 500,000 bytes during indexing. The index in `~/.cache/sessions` contains conversation text. Removing that directory clears the cache; the next search rebuilds it from the transcripts.

With a peer configured, each Mac searches its own files. Queries, matching result metadata and requested previews travel over SSH. If the peer is unreachable, the picker can still show local results.
