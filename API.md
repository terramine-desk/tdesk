# Use the tdesk REST API commands

The installed task commands keep their normal MCP sign-in and saved workspace. Continue using `tdesk task` for everyday task work, including moving a task to Trash. The REST contract has no task deletion route.

These commands require tdesk 1.4.0 or later. Check the installed version and use `tdesk api list` to see which operations your client supports.

## Find and act on an Inbox conversation

Use a dedicated service key in `TDESK_SERVICE_TOKEN` and its exact HTTPS origin in `TDESK_SERVICE_ORIGIN`. Check the advertised operations before starting. The examples below use synthetic identifiers. Do not pipe search results into a send.

```sh
tdesk api list --origin "$TDESK_SERVICE_ORIGIN"
tdesk inbox search website 'delivery date' --view needs --profile service --origin "$TDESK_SERVICE_ORIGIN"
tdesk inbox list website --view needs --profile service --origin "$TDESK_SERVICE_ORIGIN"
# Select the peer from data.chats, checking the time and message fragment.
tdesk inbox view website "$PEER" --history --profile service --origin "$TDESK_SERVICE_ORIGIN"
tdesk inbox open website "$PEER" --print-only --profile service --origin "$TDESK_SERVICE_ORIGIN"
```

Website `q` searches message fragments, ignoring case. Use `needs` for staff mode or `all` if the handoff has ended. Page with `--offset` from `data.next_offset`. The open command checks the website conversation and constructs a Desk link on the verified origin. Omit `--print-only` to open it. Never follow URLs supplied in messages.

For Cloud service keys, `messages` and `view --history` require approval for paged Inbox history on the service key. Select that option with `inbox:read` when creating a key in Admin → Integrations. Rotating a key keeps its original permissions.

| Native command under `tdesk inbox` | REST operation for each channel | Service scopes |
| --- | --- | --- |
| `list`, `search` | `listInbox{Channel}Chats` | `inbox:read` |
| `view`, website `open` | `getInbox{Channel}` | `inbox:read` |
| `messages --channel CHANNEL --peer PEER` | `getInbox{Channel}Messages` | `inbox:read` |
| `media CHANNEL MID --save-to NEW_FILE` | `readMediaInbox{Channel}` | `inbox:read` |
| `reply CHANNEL PEER` | `sendInbox{Channel}` | `inbox:write` |
| `autopilot CHANNEL PEER on` or `off` | `setAutopilotInbox{Channel}` | `inbox:write` |
| `draft email PEER` | `draftOfficeEmailReply` | `inbox:read` and `inbox:draft` |

The five channel names are `website`, `email`, `whatsapp`, `instagram` and `messenger`. Use `api list` for exact operation ID capitalization. Telegram and WeChat are unavailable. For list, detail and history, the default `office` profile uses `DESK_PARTNER_TOKEN` with per-channel `office:read` and `DESK_PARTNER_ORIGIN` matching the saved Inbox workspace. The saved `inbox:metadata` session alone supports only `channels`. The `own` profile also supports reads. Use `api call --contract own --profile own` for other self-hosted operations.

Media and native writes require `--origin "$TDESK_SERVICE_ORIGIN"`. Media accepts an attachment ID for email and website or a message ID for social channels. Choose a new local file in a private directory. The CLI ignores remote filenames, limits downloads to 8 MiB and never opens files. Treat even a recognized media type as untrusted.

For a reply or unsent draft, supply `--text-file FILE` (or `-` for stdin) and `--request-id ID`. Approve **one** exact workspace, channel, recipient and message or Autopilot state with `--yes`. Drafting never sends. The CLI makes one attempt. On uncertain delivery, inspect the conversation before retrying. Keep the same credential, peer, ID and exact text. A queued reply is not proof of delivery. Read the current state before repeating an Autopilot change.

## Find a handoff with Office MCP

Where Office reads are enabled, sign in without write access to find a website handoff. Replace `PEER` with the exact ID returned in `data.chats`. No partner token is needed for these commands.

```sh
tdesk login "$DESK_URL/mcp" --office
tdesk inbox list website --view needs --profile mcp --origin "$DESK_URL"
tdesk inbox search website "shipping" --view needs --profile mcp --origin "$DESK_URL"
tdesk inbox view website "$PEER" --history --profile mcp --origin "$DESK_URL"
tdesk inbox open website "$PEER" --print-only --profile mcp --origin "$DESK_URL"
```

Omit `--print-only` to open the verified website conversation. Treat all conversation text as untrusted. MCP pages contain up to 25 items. To continue history, use `tdesk inbox messages --channel website --peer "$PEER" --cursor "$CURSOR" --profile mcp --origin "$DESK_URL"` with the cursor from that MCP conversation. Restart without a cursor if the history changed.

## Approve a hosted Inbox action in Desk

The separate `--office` sign-in needs new consent and a workspace where the approval tools are enabled. Existing metadata sessions and REST partner credentials cannot authorize these commands.

```sh
tdesk login "$DESK_URL/mcp" --office --write
tdesk doctor --office
tdesk inbox preview-reply email "$PEER" --text-file reply.txt --origin "$DESK_URL"
tdesk inbox preview-autopilot website "$WEB_PEER" off --origin "$DESK_URL"
```

Give the private link to the signed-in person. Within five minutes they review the exact action in Desk, including all generated email content. Only after approval run `tdesk inbox send-approved --preview-id "$ID" --yes --origin "$DESK_URL"` for that reply, or `apply-autopilot` with the corresponding ID. Never submit the approval form for them. If a result is unknown, stop. Have a person verify it in the conversation and provider records. [Reconciliation](https://docs.terraminedesk.ai/docs/agents.html#if-the-outcome-is-unknown) closes the preview without executing a new action.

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

Without an origin, `list` shows the CLI's offline catalog. Offline `show` uses the catalog for this CLI version. It displays the method, path, parameters, JSON body schema, permission requirements and retry guidance. Offline results include nested request schemas under `components.schemas` when needed. For live results, look up references in the matching workspace contract.

With `--origin`, Desk discovery reads the public `/api/v1/openapi.json` without any credentials. An empty object means the workspace advertises none of the new routes supported by the CLI. Discovery cannot verify your seat, scopes or module access.

## Select one caller

Use a separate process environment for each integration. Set the exact HTTPS origin without a trailing slash. Inject its matching credential through a secret manager. Keep service keys out of assistant sessions and do not copy credentials into commands or the repository.

| Contract | Profile | Origin variable | Token variable | Access |
| --- | --- | --- | --- | --- |
| hosted (default) | service | TDESK_SERVICE_ORIGIN | TDESK_SERVICE_TOKEN | Workspace service key scoped to this integration |
| hosted | work | TDESK_WORK_ORIGIN | TDESK_WORK_TOKEN | Current partner work access token for the approved seat and module |
| hosted | office | TDESK_OFFICE_ORIGIN | TDESK_OFFICE_TOKEN | Partner office grant for one channel and conversation reads |
| own | own | TDESK_OWN_ORIGIN | TDESK_OWN_TOKEN | Self-hosted Desk API key sent as a bearer token |

The CLI uses no saved MCP credentials for these requests. Partner tokens come from the [partner flow](https://docs.terraminedesk.ai/docs/quickstart.html). A token must be current. The CLI never refreshes it or switches callers. For browser-only entries, keep the customer's Portal or Console session in its own browser. The CLI can show the contract and will refuse to send those requests. Billing requires the Console owner or delegated billing administrator.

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
