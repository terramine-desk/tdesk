# Terramine Desk CLI 1.3.0

- Create a work project with `tdesk project create`. Request `--create-projects` during sign-in. Task write access alone leaves project creation disabled.
- Check workspace support with `tdesk doctor`. Use `tdesk task projects` to list visible projects. Additional module profiles store their sessions separately.
- Inspect 94 new REST operations offline with `tdesk api list` and `tdesk api show`. Call 85 on compatible installations with separate credentials. Seven Portal and two Console operations require a signed-in browser.
- Keep existing task access and the saved workspace. Windows protects each saved profile with the current Windows account.

Run `tdesk --version` after upgrading. Check the [installation guide](https://github.com/terramine-desk/tdesk/blob/v1.3.0/README.md) for the Windows x64, Linux x86-64, Python 3.10+ and Homebrew options. Compare downloads against SHA256SUMS. The Windows executable is unsigned.

Workspace availability varies by release, enabled modules and permissions. Installing the CLI does not enable new server operations.
