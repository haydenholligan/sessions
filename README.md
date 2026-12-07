# sessions

Search Claude Code and Codex conversations on Hayden’s MacBook and Mac mini. Select a result to resume it on the Mac where it lives.

    sessions                      # browse recent sessions
    sessions language transfer    # find conversations containing both terms
    sessions --all accelerometers # include scripted sessions

Enter resumes the selection. Ctrl-/ toggles the preview. The zsh abbreviation `ssa` expands to `sessions --all` and lives in Hayden’s dotfiles.

## Installation

On each Mac, clone this repository into `~/Developer/sessions` and link its executable to `~/.local/bin/sessions`. The script uses Homebrew Python and fzf. Cross-Mac search uses the SSH hosts `macbook` and `desktop-ssh`. Pull updates in each checkout to update the installed command.
