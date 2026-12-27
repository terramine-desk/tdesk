# Portal and Console access

In 1.5.0rc1 you can inspect these operations with `tdesk api show`. The CLI refuses to call them. Use the signed-in customer Portal or the Console in your browser. Keep session cookies in that browser. Never paste them into the CLI, an agent or an environment variable.

| Contract | Browser operations |
|---|---|
| Hosted customer Portal | `listPortalOrders`, `getPortalOrder`, `listPortalQuotations`, `getPortalQuotation`, `acceptPortalQuotation`, `listPortalDocuments`, `downloadPortalDocument` |
| Console | `getConsoleBilling`, `getConsoleUsage` |

## Proposal for future delegated access

These capabilities are proposals only. No new permission can be requested today. Separate security approval and release tests are required before enabling any CLI or agent calls.

- Let a customer authorize one application for one customer account on one workspace origin through browser sign-in. Offer separate read permissions for orders, quotations and document listings. Make PDF download a separate choice. Check ownership on every request.
- Require fresh human confirmation in the Portal to accept a quotation. Show its number, version, total and currency. Bind a short-lived, single-use approval to that exact customer, quote version and action. After an uncertain response, read the status before trying again. Reject a changed quote and prevent duplicate acceptance.
- Let a Console owner or delegated billing administrator approve read access to billing details and aggregate usage separately for one workspace. Recheck that role on each request. Neither permission would authorize payments or subscription changes.
- Bind revocable tokens to the intended client, service and origin. Keep Portal, Console and workspace credentials separate. Preserve the exact grants of existing keys and agent connections through upgrades, rotation and refresh. Require explicit authorization for each additional permission.
- Test isolation across accounts and workspaces, loss of a role, revoked grants, duplicate submissions and approval expiry with synthetic records. Record authorization decisions without storing tokens, cookies, document contents or billing data in logs.

See the [current permission matrix](PERMISSIONS.md) for available profiles.
