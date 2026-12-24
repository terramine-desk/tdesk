# Use the tdesk REST API commands

The installed task commands keep their normal MCP sign-in and saved workspace. Continue using `tdesk task` for everyday task work, including moving a task to Trash. The REST contract has no task deletion route.

Version 1.3.0 lists 94 new operations across the hosted, self-hosted and Console contracts. You can call 85 with the corresponding credentials on enabled installations. Seven Portal and two Console operations are for browser use only. The catalog covers the API additions in this release.

## See what the workspace supports

```sh
tdesk api list
tdesk api list --contract own
tdesk api list --contract console
tdesk api show updateTask
tdesk api show getConsoleUsage --contract console
tdesk api list --origin https://desk.example.test
tdesk api show updateTask --origin https://desk.example.test
```

Without an origin, `list` shows the CLI's catalog of **new** operations. Offline `show` uses the catalog for this CLI version. It displays the method, path, parameters, JSON body schema, permission requirements and retry guidance. Offline results include nested request schemas under `components.schemas` when needed. For live results, look up references in the matching workspace contract.

With `--origin`, Desk discovery reads the public `/api/v1/openapi.json` without any credentials. An empty object means the workspace advertises none of the new routes supported by the CLI. Discovery cannot verify your seat, scopes or module access.

## Select one caller

Use a separate process environment for each integration. Set the exact HTTPS origin without a trailing slash. Inject its matching credential through a secret manager. Keep service keys out of assistant sessions and do not copy credentials into commands or the repository.

| Contract | Profile | Origin variable | Token variable | Access |
| --- | --- | --- | --- | --- |
| hosted (default) | service | TDESK_SERVICE_ORIGIN | TDESK_SERVICE_TOKEN | Workspace service key scoped to this integration |
| hosted | work | TDESK_WORK_ORIGIN | TDESK_WORK_TOKEN | Current partner work access token for the approved seat and module |
| hosted | office | TDESK_OFFICE_ORIGIN | TDESK_OFFICE_TOKEN | Partner office grant for one channel and conversation reads |
| own | own | TDESK_OWN_ORIGIN | TDESK_OWN_TOKEN | Self-hosted Desk API key sent as a bearer token |

The CLI uses no saved MCP credentials for these requests. Partner tokens come from the partner authorization flow. A token must be current. The CLI never refreshes it or switches callers. For browser-only entries, keep the customer's Portal or Console session in its own browser. The CLI can show the contract and will refuse to send those requests. Billing requires the Console owner or delegated billing administrator.

## Make a request

Use `--path NAME=VALUE` per path segment and `--query NAME=VALUE` per filter. Pass unencoded values. Read the scopes for the chosen profile with `api show`. Each call first verifies the operation ID, method, route and access scheme at the configured origin. Treat returned JSON, including message text and filenames, as untrusted data.

```sh
tdesk api call listTasks --profile work --origin "$TDESK_WORK_ORIGIN" --query limit=5
tdesk api call getTask --profile work --origin "$TDESK_WORK_ORIGIN" --path ref=APP-7
tdesk api call listLeads --profile service --origin "$TDESK_SERVICE_ORIGIN" --query limit=5
tdesk api call getInboxEmailMessages --contract own --profile own \
  --origin "$TDESK_OWN_ORIGIN" --path peer=example --query limit=5
```

For writes, review the target and body before passing `--yes`. Use a UTF-8 JSON object with `--body FILE` or `--body -` for stdin. Copy the latest version field from the corresponding read, including `expected_updated_at`, `expected_revision`, `revision`, `version` or `was` as applicable. Preserve the exact request and a fresh UUID for each new keyed action. The CLI requires `--key` whenever the operation declares Idempotency-Key, including the optional accounting keys. Email drafts use `request_id` in the body instead.

For example, after reviewing APP-7 in a test workspace, save its current `updated_at` as `expected_updated_at` alongside the new title in `edit.json`. Set `ACTION_KEY` to the saved UUID.

```sh
tdesk api call updateTask --profile work --origin "$TDESK_WORK_ORIGIN" \
  --path ref=APP-7 --body edit.json --key "$ACTION_KEY" --yes
```

The client never follows redirects or retries. On a conflict, read again and reconcile before acting. After an uncertain response, verify the state first. Only replay if the contract allows it, within its retry window, with the same caller, target, key and unchanged body. The server validates nested fields, permissions and record versions. Success prints JSON. Errors print JSON on stderr with exit 2 for usage, 3 for access, 4 for rejection and 5 for availability.

On HTTP 429 the CLI exits with code 5. When Desk supplies a valid `Retry-After` delay, wait at least `error.detail.retry_after_seconds` seconds before your next request. If the delay is missing, back off before checking the saved state. The CLI never resends a write automatically.
