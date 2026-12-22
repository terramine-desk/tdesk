# tdesk

Read and manage work tasks in a hosted [Terramine Desk](https://terraminedesk.ai/) workspace from macOS or Linux. The CLI uses the Desk MCP connection and your own permissions. You need Tasks access and an administrator must enable AI assistants for your workspace.

## Install

Choose one method. Homebrew supplies Python.

```sh
brew install terramine-desk/tap/tdesk
```

If Homebrew requests trust, review the [formula](https://github.com/terramine-desk/homebrew-tap/blob/main/Formula/tdesk.rb), run `brew trust --formula terramine-desk/tap/tdesk` and repeat the install command.

With Python 3.10 or later and [pipx](https://pipx.pypa.io/), install the wheel from the [official release](https://github.com/terramine-desk/tdesk/releases/tag/v1.2.0).

```sh
pipx install https://github.com/terramine-desk/tdesk/releases/download/v1.2.0/tdesk-1.2.0-py3-none-any.whl
```

## Sign in and read tasks

```sh
tdesk --version
tdesk auth login
tdesk auth status
tdesk task list --assignee me
```

Enter your complete workspace URL, including the region, when prompted. Open the link printed by the CLI on the same computer within five minutes and approve access. The CLI remembers the workspace. Sign-in requests read access by default.

Use a reference from your own list in place of APP-7.

```sh
tdesk task view APP-7
tdesk task view APP-7 --json
tdesk tools
```

## Make changes

Run `tdesk auth login --write` and review the extra permissions. Use `tdesk task --help` for available commands and `tdesk task edit --help` for individual options.

```sh
tdesk task create --title "Review the order" --assignee me
```

Use the latest version from `tdesk task view` with `--if-version` for edits and completion. Read again if the task changed. Deletion prompts for confirmation and moves a task without subtasks to Trash. You can restore it in Desk.

If a write is interrupted, check the task first. To retry the same action within 24 hours, use the same arguments and pass the printed retry key with `--key`.

## Sign out

Run `tdesk auth logout` to remove the local session. Add `--forget-workspace` to remove the saved address. Keep the files in `~/.config/terramine-desk/` private.
