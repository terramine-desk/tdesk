# Terramine Desk CLI 1.5.2

- See **Connected to Desk**, **Access declined** or **Connection failed** in the browser after sign-in. Each page tells you when you can close the tab.
- The CLI confirms a connection only after it validates your access and saves the session. If sign-in fails, check your terminal for details.
- The pages work in light and dark mode without external requests. Existing sign-ins, commands and permissions stay the same.

# Terramine Desk CLI 1.5.1

- Find, search and read company Telegram and WeChat conversations, including history and permitted media. The hosted catalog now contains 415 operations.
- Prepare replies, send after approval in Desk and check delivery status. Telegram also supports approved Autopilot changes. Reconcile uncertain sends before taking any further action.
- Use `tdesk auth login --channels` with explicit scopes. Upgrading leaves existing sign-ins and grants unchanged.

# Terramine Desk CLI 1.5.0

- Inspect all 399 hosted operations, 62 self-hosted operations and two Console entries offline.
- Check live workspace discovery before making requests. Seven Portal entries and both Console entries require a browser. The incoming automation hook is reference-only.
- Use explicit integration grants and review writes with `--yes`. The server blocks FedEx booking and cancellation pending verification. Upgrading preserves existing grants.

# Terramine Desk CLI 1.4.0

- Find a website handoff by message fragment or staff mode. Read its history or open the exact conversation in Desk.
- Use dedicated Inbox credentials. Media downloads and email drafts use a service key. Assistant replies and Autopilot changes require fresh permissions and a separate review of each action in Desk.
- Inspect 109 hosted, 33 self-hosted and 2 Console entries offline. Use the workspace contract and grant discovery to confirm availability.

# Terramine Desk CLI 1.3.0

- Create a work project with `tdesk project create`. Request `--create-projects` during sign-in. Task write access alone leaves project creation disabled.
- Check workspace support with `tdesk doctor`. Use `tdesk task projects` to list visible projects. Additional module profiles store their sessions separately.
- Inspect 94 new REST operations offline with `tdesk api list` and `tdesk api show`. Call 85 on compatible installations with separate credentials. Seven Portal and two Console operations require a signed-in browser.
- Keep existing task access and the saved workspace. Windows protects each saved profile with the current Windows account.

Run `tdesk --version` after upgrading. Check the [installation guide](https://github.com/terramine-desk/tdesk/blob/v1.3.0/README.md) for the Windows x64, Linux x86-64, Python 3.10+ and Homebrew options. Compare downloads against SHA256SUMS. The Windows executable is unsigned.

Workspace availability varies by release, enabled modules and permissions. Installing the CLI does not enable new server operations.
