# CLI permissions for 1.5.2

Use `tdesk api show OPERATION --contract CONTRACT` for the request schema and any additional conditions. Check the [caller guide](API.md#select-one-caller) before using a credential. Each row describes one profile. When two profiles appear for the same operation, choose one and use only its credentials. Scopes in the same row are required together. An empty field grants no authority. The server still checks the current origin, customer or seat, key options, roles, plan, module settings and any required action approval.

Browser and reference entries are for inspection only. Sandbox operations use synthetic data. FedEx booking and cancellation remain unavailable. For browser access see the [separate proposal](BROWSER_ACCESS.md).

## Cloud (hosted)

| Operation | Method | Profile | Required scopes | Access |
|---|---|---|---|---|
| `acceptPortalQuotation` | POST | portal |  | Browser only |
| `addServiceJobWork` | POST | work | `service:read`, `service:detail`, `service:write` | Scoped |
| `addTaskComment` | POST | work | `tasks:read`, `tasks:write` | Scoped |
| `addTaskReminder` | POST | work | `tasks:read`, `tasks:plan` | Scoped |
| `allocatePayment` | PUT | service | `accounting:write` | Scoped |
| `approveEstimate` | POST | service | `estimates:approve`, `estimates:read` | Scoped |
| `approveOutreachCampaign` | POST | service | `outreach:read`, `outreach:send` | Scoped |
| `archiveProject` | POST | work | `tasks:read`, `projects:manage` | Scoped |
| `assignWorkspaceSeatTeam` | POST | work | `workspace:read`, `workspace:manage` | Scoped |
| `attachExternalOrder` | PUT | service | `crm:write` | Scoped |
| `attachReplyDraftFile` | POST | service | `inbox-drafts:write`, `inbox:read` | Scoped |
| `bookErpCourier` | POST | service | `couriers:book`, `orders:read` | Provider disabled |
| `cancelBooking` | POST | work | `bookings:read`, `bookings:calendar`, `bookings:reserve` | Scoped |
| `cancelCallApproval` | POST | work | `calls:read`, `calls:campaign` | Scoped |
| `cancelCallCampaign` | POST | work | `calls:read`, `calls:campaign` | Scoped |
| `cancelCrmBulkJob` | POST | service | `bulk:run` | Scoped |
| `cancelDriveUpload` | POST | work | `drive:read`, `drive:download`, `drive:transfer` | Scoped |
| `cancelErpCourierBooking` | POST | service | `couriers:book`, `orders:read` | Provider disabled |
| `cancelErpDeliveryNote` | POST | service | `fulfilment:write`, `erp:workflow`, `orders:read` | Scoped |
| `cancelErpDocument` | POST | service | `documents:cancel`, `erp:workflow`, `documents:read` | Scoped |
| `cancelPaymentRun` | POST | service | `accounting:correct` | Scoped |
| `claimListingPublication` | POST | work | `listings:read`, `listings:publish` | Scoped |
| `completeDriveUpload` | POST | work | `drive:read`, `drive:download`, `drive:transfer` | Scoped |
| `completeProductionOrder` | POST | work | `manufacturing:read`, `manufacturing:write` | Scoped |
| `completeServiceJob` | POST | work | `service:read`, `service:detail`, `service:complete` | Scoped |
| `completeTask` | POST | work | `tasks:read`, `tasks:write` | Scoped |
| `confirmBooking` | POST | work | `bookings:read`, `bookings:calendar`, `bookings:reserve` | Scoped |
| `connectChannel` | POST | work | `channels:read`, `channels:manage` | Scoped |
| `controlOutreachCampaign` | POST | service | `outreach:read`, `outreach:send` | Scoped |
| `convertEstimate` | POST | service | `estimates:convert`, `estimates:read`, `orders:write`, `documents:read` | Scoped |
| `correctTaskTime` | POST | work | `tasks:read`, `tasks:plan`, `tasks:correct` | Scoped |
| `createBookingRequest` | POST | work | `bookings:read`, `bookings:write` | Scoped |
| `createCallCampaign` | POST | work | `calls:read`, `calls:campaign` | Scoped |
| `createCustomer` | POST | service | `customers:write` | Scoped |
| `createDealDraftOrder` | POST | service | `deals:quote`, `crm:read`, `orders:read`, `orders:write` | Scoped |
| `createDraftOrder` | POST | service | `orders:write` | Scoped |
| `createDriveFolder` | POST | work | `drive:read`, `drive:upload` | Scoped |
| `createDriveLink` | POST | work | `drive:read`, `drive:share` | Scoped |
| `createDriveUpload` | POST | work | `drive:read`, `drive:download`, `drive:transfer` | Scoped |
| `createDriveVersion` | POST | work | `drive:read`, `drive:download`, `drive:transfer`, `drive:manage` | Scoped |
| `createErpBillingDraft` | POST | service | `documents:draft`, `erp:workflow`, `orders:read`, `documents:read` | Scoped |
| `createErpCreditNote` | POST | service | `credits:write`, `erp:workflow`, `documents:read` | Scoped |
| `createErpQuotationDraft` | POST | service | `erp:manage`, `orders:read`, `documents:read` | Scoped |
| `createErpShipment` | POST | service | `fulfilment:write`, `erp:workflow`, `orders:read` | Scoped |
| `createEstimate` | POST | service | `estimates:write`, `estimates:read` | Scoped |
| `createJournal` | POST | service | `accounting:write` | Scoped |
| `createLead` | POST | service | `leads:write` | Scoped |
| `createListingDraft` | POST | work | `listings:read`, `listings:write` | Scoped |
| `createOutreachCampaign` | POST | service | `outreach:read`, `outreach:draft` | Scoped |
| `createPaymentRun` | POST | service | `accounting:write` | Scoped |
| `createPortalInvitation` | POST | work | `customer-portal:read`, `customer-portal:invite` | Scoped |
| `createSandbox` | POST | service | `sandbox:manage` | Scoped |
| `createSandboxGrant` | POST | service | `sandbox:manage` | Scoped |
| `createServiceInvoiceDraft` | POST | work | `service:read`, `service:detail`, `service:complete` | Scoped |
| `createServiceJob` | POST | work | `service:read`, `service:detail`, `service:write` | Scoped |
| `createTask` | POST | work | `tasks:read`, `tasks:write` | Scoped |
| `createWebsiteWidget` | POST | work | `channels:read`, `channels:manage` | Scoped |
| `createWorkspaceInvitation` | POST | work | `workspace:read`, `workspace:manage` | Scoped |
| `crmActivityCreate` | POST | service | `crm-activity:read`, `crm-activity:write` | Scoped |
| `crmActivityList` | GET | service | `crm-activity:read` | Scoped |
| `crmActivityOwners` | GET | service | `crm-activity:read` | Scoped |
| `crmApproveImport` | POST | service | `crm-imports:approve`, `crm-imports:read` | Scoped |
| `crmCreateImport` | POST | service | `crm-imports:write`, `crm-imports:read` | Scoped |
| `crmGetImport` | GET | service | `crm-imports:read` | Scoped |
| `crmGetImportReport` | GET | service | `crm-imports:read` | Scoped |
| `crmLifecycleAssign` | PUT | service | `crm-lifecycle:read`, `crm-lifecycle:write` | Scoped |
| `crmLifecycleChanges` | GET | service | `crm-lifecycle:read` | Scoped |
| `crmLifecycleGet` | GET | service | `crm-lifecycle:read` | Scoped |
| `crmLifecycleMove` | PUT | service | `crm-lifecycle:read`, `crm-lifecycle:write` | Scoped |
| `crmLifecycleStages` | GET | service | `crm-lifecycle:read` | Scoped |
| `crmNotesCreate` | POST | service | `crm-activity:read`, `crm-activity:write` | Scoped |
| `crmNotesList` | GET | service | `crm-activity:read` | Scoped |
| `crmPreviewImport` | POST | service | `crm-imports:write`, `crm-imports:read` | Scoped |
| `crmRunImport` | POST | service | `crm-imports:write`, `crm-imports:read` | Scoped |
| `crmSyncConvertLead` | POST | service | `crm-sync:read`, `crm-sync:write` | Scoped |
| `crmSyncEditCompanies` | PUT | service | `crm-sync:read`, `crm-sync:write` | Scoped |
| `crmSyncEditContacts` | PUT | service | `crm-sync:read`, `crm-sync:write` | Scoped |
| `crmSyncEditDeals` | PUT | service | `crm-sync:read`, `crm-sync:write` | Scoped |
| `crmSyncEditLeads` | PUT | service | `crm-sync:read`, `crm-sync:write` | Scoped |
| `crmSyncGetCard` | GET | service | `crm-sync:read` | Scoped |
| `crmSyncGetCards` | GET | service | `crm-sync:read` | Scoped |
| `crmSyncGetCompanies` | GET | service | `crm-sync:read` | Scoped |
| `crmSyncGetContacts` | GET | service | `crm-sync:read` | Scoped |
| `crmSyncGetDeals` | GET | service | `crm-sync:read` | Scoped |
| `crmSyncGetLeads` | GET | service | `crm-sync:read` | Scoped |
| `crmSyncGetPipelines` | GET | service | `crm-sync:read` | Scoped |
| `crmSyncListCompanies` | GET | service | `crm-sync:read` | Scoped |
| `crmSyncListContacts` | GET | service | `crm-sync:read` | Scoped |
| `crmSyncListDeals` | GET | service | `crm-sync:read` | Scoped |
| `crmSyncListLeads` | GET | service | `crm-sync:read` | Scoped |
| `crmSyncPutCard` | PUT | service | `crm-sync:read`, `crm-sync:write` | Scoped |
| `deleteDriveVersion` | POST | work | `drive:read`, `drive:download`, `drive:transfer`, `drive:manage` | Scoped |
| `deleteSandbox` | DELETE | service | `sandbox:manage` | Scoped |
| `dialApprovedCall` | POST | work | `calls:read`, `calls:campaign`, `calls:dial` | Scoped |
| `discardReplyDraft` | POST | service | `inbox-drafts:write`, `inbox:read` | Scoped |
| `disconnectChannel` | POST | work | `channels:read`, `channels:manage` | Scoped |
| `disconnectWorkspaceConnection` | POST | work | `workspace:connections`, `workspace:connections-manage` | Scoped |
| `downloadDriveFile` | GET | work | `drive:read`, `drive:download` | Scoped |
| `downloadPortalDocument` | GET | portal |  | Browser only |
| `draftOfficeEmailReply` | POST | service | `inbox:draft`, `inbox:read` | Scoped |
| `editTaskReminder` | POST | work | `tasks:read`, `tasks:plan`, `tasks:correct` | Scoped |
| `erpApproveImport` | POST | service | `erp-imports:approve`, `erp-imports:read` | Scoped |
| `erpCreateImport` | POST | service | `erp-imports:write`, `erp-imports:read` | Scoped |
| `erpGetImport` | GET | service | `erp-imports:read` | Scoped |
| `erpGetImportReport` | GET | service | `erp-imports:read` | Scoped |
| `erpPreviewImport` | POST | service | `erp-imports:write`, `erp-imports:read` | Scoped |
| `erpRunImport` | POST | service | `erp-imports:write`, `erp-imports:read` | Scoped |
| `estimateErpCourier` | POST | service | `couriers:estimate`, `orders:read` | Scoped |
| `exportAnalyticsReport` | GET | work | `analytics:read` | Scoped |
| `exportErpDocuments` | GET | service | `erp:export`, `documents:read` | Scoped |
| `exportErpParts` | GET | service | `erp:export`, `parts:read` | Scoped |
| `exportErpPayments` | GET | service | `erp:export`, `payments:read` | Scoped |
| `exportErpPurchaseOrders` | GET | service | `erp:export`, `purchase-orders:read` | Scoped |
| `exportErpSuppliers` | GET | service | `erp:export`, `suppliers:read` | Scoped |
| `getAnalyticsReport` | GET | work | `analytics:read` | Scoped |
| `getApprovedLeave` | GET | work | `hr:leave` | Scoped |
| `getBalanceSheet` | GET | service | `accounting:read` | Scoped |
| `getBankLine` | GET | service | `reconciliation:read` | Scoped |
| `getBankReconciliation` | GET | service | `reconciliation:read` | Scoped |
| `getBooking` | GET | work | `bookings:read` | Scoped |
| `getCall` | GET | work | `calls:read` | Scoped |
| `getCallAgent` | GET | work | `calls:read`, `calls:campaign` | Scoped |
| `getCallApproval` | GET | work | `calls:read`, `calls:campaign` | Scoped |
| `getCallCampaign` | GET | work | `calls:read`, `calls:campaign` | Scoped |
| `getCallRecording` | GET | work | `calls:read`, `calls:recording` | Scoped |
| `getCallTranscript` | GET | work | `calls:read`, `calls:transcript` | Scoped |
| `getCashFlow` | GET | service | `accounting:read` | Scoped |
| `getChannel` | GET | work | `channels:read` | Scoped |
| `getCrmBulkJob` | GET | service | `bulk:run` | Scoped |
| `getDeal` | GET | service | `crm:read` | Scoped |
| `getDriveFile` | GET | work | `drive:read` | Scoped |
| `getDriveLink` | GET | work | `drive:read`, `drive:share` | Scoped |
| `getDriveUpload` | GET | work | `drive:read`, `drive:download`, `drive:transfer` | Scoped |
| `getErpCourierBooking` | GET | service | `couriers:read`, `orders:read` | Scoped |
| `getErpCourierLabel` | GET | service | `couriers:read`, `orders:read` | Scoped |
| `getErpCreditNote` | GET | service | `erp:workflow`, `documents:read` | Scoped |
| `getErpDocument` | GET | service | `erp:workflow`, `documents:read` | Scoped |
| `getErpDraftOrder` | GET | service | `erp:write`, `orders:read`, `orders:write` | Scoped |
| `getErpOrderReservations` | GET | service | `stock:read`, `orders:read` | Scoped |
| `getErpPurchaseOrder` | GET | service | `stock:read`, `purchase-orders:read` | Scoped |
| `getErpShipment` | GET | service | `erp:workflow`, `orders:read` | Scoped |
| `getEstimate` | GET | service | `estimates:read` | Scoped |
| `getHomeMetrics` | GET | work | `analytics:read` | Scoped |
| `getInboxEmail` | GET | service | `inbox:read` | Scoped |
| `getInboxEmail` | GET | office | `office:read` | Scoped |
| `getInboxEmailMessages` | GET | service | `inbox:read` | Scoped |
| `getInboxEmailMessages` | GET | office | `office:read` | Scoped |
| `getInboxEmailReceipt` | GET | service | `inbox-receipts:read`, `inbox:read` | Scoped |
| `getInboxInstagram` | GET | service | `inbox:read` | Scoped |
| `getInboxInstagram` | GET | office | `office:read` | Scoped |
| `getInboxInstagramAutomation` | GET | service | `inbox:automation` | Scoped |
| `getInboxInstagramMessages` | GET | service | `inbox:read` | Scoped |
| `getInboxInstagramMessages` | GET | office | `office:read` | Scoped |
| `getInboxInstagramReceipt` | GET | service | `inbox-receipts:read`, `inbox:read` | Scoped |
| `getInboxMessenger` | GET | service | `inbox:read` | Scoped |
| `getInboxMessenger` | GET | office | `office:read` | Scoped |
| `getInboxMessengerAutomation` | GET | service | `inbox:automation` | Scoped |
| `getInboxMessengerMessages` | GET | service | `inbox:read` | Scoped |
| `getInboxMessengerMessages` | GET | office | `office:read` | Scoped |
| `getInboxMessengerReceipt` | GET | service | `inbox-receipts:read`, `inbox:read` | Scoped |
| `getInboxWebsite` | GET | service | `inbox:read` | Scoped |
| `getInboxWebsite` | GET | office | `office:read` | Scoped |
| `getInboxWebsiteMessages` | GET | service | `inbox:read` | Scoped |
| `getInboxWebsiteMessages` | GET | office | `office:read` | Scoped |
| `getInboxWebsiteReceipt` | GET | service | `inbox-receipts:read`, `inbox:read` | Scoped |
| `getInboxWhatsApp` | GET | service | `inbox:read` | Scoped |
| `getInboxWhatsApp` | GET | office | `office:read` | Scoped |
| `getInboxWhatsAppAutomation` | GET | service | `inbox:automation` | Scoped |
| `getInboxWhatsAppMessages` | GET | service | `inbox:read` | Scoped |
| `getInboxWhatsAppMessages` | GET | office | `office:read` | Scoped |
| `getInboxWhatsAppReceipt` | GET | service | `inbox-receipts:read`, `inbox:read` | Scoped |
| `getInboxWorkflow` | GET | service | `inbox:read`, `inbox-workflow:read` | Scoped |
| `getJournal` | GET | service | `accounting:read` | Scoped |
| `getLead` | GET | service | `leads:read` | Scoped |
| `getListing` | GET | work | `listings:read` | Scoped |
| `getListingPublication` | GET | work | `listings:read` | Scoped |
| `getOrder` | GET | service | `orders:read` | Scoped |
| `getOutreachCampaign` | GET | service | `outreach:read` | Scoped |
| `getOutreachConsent` | GET | service | `outreach:read` | Scoped |
| `getPortalInvitation` | GET | work | `customer-portal:read` | Scoped |
| `getPortalOrder` | GET | portal |  | Browser only |
| `getPortalQuotation` | GET | portal |  | Browser only |
| `getProductionOrder` | GET | work | `manufacturing:read` | Scoped |
| `getProductionOrderProgress` | GET | work | `manufacturing:read`, `manufacturing:progress` | Scoped |
| `getProfitAndLoss` | GET | service | `accounting:read` | Scoped |
| `getProject` | GET | work | `tasks:read`, `projects:manage` | Scoped |
| `getReplyDraft` | GET | service | `inbox-drafts:write`, `inbox:read` | Scoped |
| `getSandbox` | GET | service | `sandbox:manage` | Scoped |
| `getSandboxEvents` | GET | sandbox | `sandbox.events:read` | Sandbox |
| `getSandboxRecords` | GET | sandbox | `sandbox.inbox:read`, `sandbox.tasks:read`, `sandbox.crm:read`, `sandbox.erp:read` | Sandbox |
| `getServiceJob` | GET | work | `service:read` | Scoped |
| `getServiceJobWork` | GET | work | `service:read`, `service:detail` | Scoped |
| `getStaffMember` | GET | work | `hr:staff` | Scoped |
| `getStockValuation` | GET | service | `accounting:read` | Scoped |
| `getTask` | GET | work | `tasks:read` | Scoped |
| `getTaskPlan` | GET | work | `tasks:read`, `tasks:plan` | Scoped |
| `getTaxReturn` | GET | service | `accounting:read` | Scoped |
| `getTelegramConversation` | GET | work | `telegram:conversations` | Scoped |
| `getTelegramMedia` | GET | work | `telegram:conversations`, `telegram:media` | Scoped |
| `getTelegramReplyStatus` | GET | work | `telegram:conversations`, `telegram:reply` | Scoped |
| `getTrialBalance` | GET | service | `accounting:read` | Scoped |
| `getWebsiteContent` | GET | work | `website:read`, `website:content` | Scoped |
| `getWebsiteDraft` | GET | work | `website:read` | Scoped |
| `getWebsitePublicationRequest` | GET | work | `website:read`, `website:request` | Scoped |
| `getWebsiteRevision` | GET | work | `website:read`, `website:content` | Scoped |
| `getWeChatConversation` | GET | work | `wechat:conversations` | Scoped |
| `getWeChatMedia` | GET | work | `wechat:conversations`, `wechat:media` | Scoped |
| `getWeChatReplyStatus` | GET | work | `wechat:conversations`, `wechat:reply` | Scoped |
| `getWorkspaceCapabilities` | GET | work | `workspace:read` | Scoped |
| `getWorkspaceSeat` | GET | work | `workspace:read`, `workspace:manage` | Scoped |
| `getWorkspaceSettings` | GET | work | `workspace:settings` | Scoped |
| `handoffInboxInstagram` | POST | service | `inbox:automation` | Scoped |
| `handoffInboxMessenger` | POST | service | `inbox:automation` | Scoped |
| `handoffInboxWhatsApp` | POST | service | `inbox:automation` | Scoped |
| `issueErpCreditNote` | POST | service | `credits:issue`, `erp:workflow`, `documents:read` | Scoped |
| `issueErpDeliveryNote` | POST | service | `fulfilment:write`, `erp:workflow`, `orders:read` | Scoped |
| `issueErpDocument` | POST | service | `documents:issue`, `erp:workflow`, `documents:read` | Scoped |
| `issueServiceEstimate` | POST | work | `service:read`, `service:detail`, `service:write` | Scoped |
| `listAccounts` | GET | service | `accounting:read` | Scoped |
| `listAnalyticsReports` | GET | work | `analytics:read` | Scoped |
| `listApprovedLeave` | GET | work | `hr:leave` | Scoped |
| `listBankLines` | GET | service | `reconciliation:read` | Scoped |
| `listBookingAvailability` | GET | work | `bookings:read`, `bookings:calendar` | Scoped |
| `listBookingChanges` | GET | work | `bookings:read`, `bookings:changes` | Scoped |
| `listBookingEvents` | GET | work | `bookings:read`, `bookings:calendar` | Scoped |
| `listBookings` | GET | work | `bookings:read` | Scoped |
| `listCallAgents` | GET | work | `calls:read`, `calls:campaign` | Scoped |
| `listCallCampaigns` | GET | work | `calls:read`, `calls:campaign` | Scoped |
| `listCallChanges` | GET | work | `calls:read`, `calls:changes` | Scoped |
| `listCallEvents` | GET | work | `calls:read` | Scoped |
| `listCalls` | GET | work | `calls:read` | Scoped |
| `listCatalogCustomers` | GET | service | `catalog:read`, `customers:read` | Scoped |
| `listCatalogParts` | GET | service | `catalog:read`, `parts:read` | Scoped |
| `listCatalogPriceLists` | GET | service | `price-lists:read`, `suppliers:read`, `parts:read` | Scoped |
| `listCatalogPrices` | GET | service | `price-lists:read`, `suppliers:read`, `parts:read` | Scoped |
| `listCatalogSuppliers` | GET | service | `catalog:read`, `suppliers:read` | Scoped |
| `listChannels` | GET | work | `channels:read` | Scoped |
| `listCrmBulkJobResults` | GET | service | `bulk:run` | Scoped |
| `listCrmBulkJobs` | GET | service | `bulk:run` | Scoped |
| `listCrmChanges` | GET | service | `crm-changes:read`, `crm-sync:read` | Scoped |
| `listCustomers` | GET | service | `customers:read` | Scoped |
| `listDriveChanges` | GET | work | `drive:read`, `drive:changes` | Scoped |
| `listDriveFiles` | GET | work | `drive:read` | Scoped |
| `listDriveTrash` | GET | work | `drive:read`, `drive:download`, `drive:transfer`, `drive:manage` | Scoped |
| `listDriveVersions` | GET | work | `drive:read`, `drive:download`, `drive:transfer`, `drive:manage` | Scoped |
| `listErpChanges` | GET | service | `erp-changes:read`, `erp:export` | Scoped |
| `listErpCourierShipments` | GET | service | `couriers:read`, `orders:read` | Scoped |
| `listErpReceipts` | GET | service | `stock:read`, `purchase-orders:read` | Scoped |
| `listErpReturns` | GET | service | `fulfilment:read`, `orders:read` | Scoped |
| `listErpShipments` | GET | service | `fulfilment:read`, `orders:read` | Scoped |
| `listErpStockBalances` | GET | service | `stock:read` | Scoped |
| `listErpStockMovements` | GET | service | `stock:read` | Scoped |
| `listErpWarehouses` | GET | service | `stock:read` | Scoped |
| `listEstimateRevisions` | GET | service | `estimates:read` | Scoped |
| `listEstimates` | GET | service | `estimates:read` | Scoped |
| `listInboxChanges` | GET | service | `inbox:changes`, `inbox:read` | Scoped |
| `listInboxEmailChats` | GET | service | `inbox:read` | Scoped |
| `listInboxEmailChats` | GET | office | `office:read` | Scoped |
| `listInboxInstagramAutomationHistory` | GET | service | `inbox:automation` | Scoped |
| `listInboxInstagramChats` | GET | service | `inbox:read` | Scoped |
| `listInboxInstagramChats` | GET | office | `office:read` | Scoped |
| `listInboxMessengerAutomationHistory` | GET | service | `inbox:automation` | Scoped |
| `listInboxMessengerChats` | GET | service | `inbox:read` | Scoped |
| `listInboxMessengerChats` | GET | office | `office:read` | Scoped |
| `listInboxWebsiteChats` | GET | service | `inbox:read` | Scoped |
| `listInboxWebsiteChats` | GET | office | `office:read` | Scoped |
| `listInboxWhatsAppAutomationHistory` | GET | service | `inbox:automation` | Scoped |
| `listInboxWhatsAppChats` | GET | service | `inbox:read` | Scoped |
| `listInboxWhatsAppChats` | GET | office | `office:read` | Scoped |
| `listInboxWorkflowAssignees` | GET | service | `inbox:read`, `inbox-workflow:read` | Scoped |
| `listInboxWorkflowConversations` | GET | service | `inbox:read`, `inbox-workflow:read` | Scoped |
| `listInboxWorkflowEvents` | GET | service | `inbox:read`, `inbox-workflow:read` | Scoped |
| `listInvoices` | GET | service | `documents:read` | Scoped |
| `listJournals` | GET | service | `accounting:read` | Scoped |
| `listLeadEvents` | GET | service | `leads:read` | Scoped |
| `listLeads` | GET | service | `leads:read` | Scoped |
| `listListingPublications` | GET | work | `listings:read` | Scoped |
| `listListingTypes` | GET | work | `listings:read` | Scoped |
| `listListings` | GET | work | `listings:read` | Scoped |
| `listOrders` | GET | service | `orders:read` | Scoped |
| `listOutreachCampaignEvents` | GET | service | `outreach:read` | Scoped |
| `listOutreachCampaigns` | GET | service | `outreach:read` | Scoped |
| `listParts` | GET | service | `parts:read` | Scoped |
| `listPayables` | GET | service | `accounting:read` | Scoped |
| `listPaymentRuns` | GET | service | `accounting:read` | Scoped |
| `listPayments` | GET | service | `payments:read` | Scoped |
| `listPortalAccounts` | GET | work | `customer-portal:read` | Scoped |
| `listPortalDocuments` | GET | portal |  | Browser only |
| `listPortalInvitations` | GET | work | `customer-portal:read` | Scoped |
| `listPortalOrders` | GET | portal |  | Browser only |
| `listPortalQuotations` | GET | portal |  | Browser only |
| `listPortalSubmissions` | GET | work | `customer-portal:read`, `customer-portal:submissions` | Scoped |
| `listProductionOrderChanges` | GET | work | `manufacturing:read`, `manufacturing:changes` | Scoped |
| `listProductionOrders` | GET | work | `manufacturing:read` | Scoped |
| `listProjects` | GET | work | `tasks:read` | Scoped |
| `listPurchaseOrders` | GET | service | `purchase-orders:read` | Scoped |
| `listQuotes` | GET | service | `documents:read` | Scoped |
| `listReceivables` | GET | service | `accounting:read` | Scoped |
| `listReplyDrafts` | GET | service | `inbox-drafts:write`, `inbox:read` | Scoped |
| `listSandboxes` | GET | service | `sandbox:manage` | Scoped |
| `listServiceJobChanges` | GET | work | `service:read`, `service:changes` | Scoped |
| `listServiceJobEvents` | GET | work | `service:read`, `service:detail` | Scoped |
| `listServiceJobs` | GET | work | `service:read` | Scoped |
| `listServiceTechnicians` | GET | work | `service:read`, `service:detail` | Scoped |
| `listStaff` | GET | work | `hr:staff` | Scoped |
| `listSuppliers` | GET | service | `suppliers:read` | Scoped |
| `listTaskChanges` | GET | work | `tasks:read`, `tasks:changes` | Scoped |
| `listTaskEvents` | GET | work | `tasks:read` | Scoped |
| `listTaskFiles` | GET | work | `tasks:read`, `tasks:files` | Scoped |
| `listTasks` | GET | work | `tasks:read` | Scoped |
| `listTelegramConversations` | GET | work | `telegram:conversations` | Scoped |
| `listTelegramMessages` | GET | work | `telegram:conversations` | Scoped |
| `listWebsiteRevisions` | GET | work | `website:read`, `website:content` | Scoped |
| `listWebsiteSites` | GET | work | `website:read` | Scoped |
| `listWebsiteWidgets` | GET | work | `channels:read` | Scoped |
| `listWeChatConversations` | GET | work | `wechat:conversations` | Scoped |
| `listWeChatMessages` | GET | work | `wechat:conversations` | Scoped |
| `listWorkspaceAdministrationEvents` | GET | work | `workspace:read`, `workspace:manage` | Scoped |
| `listWorkspaceConnections` | GET | work | `workspace:connections` | Scoped |
| `listWorkspaceInvitations` | GET | work | `workspace:read`, `workspace:manage` | Scoped |
| `listWorkspaceMembers` | GET | work | `workspace:read` | Scoped |
| `listWorkspaceRoles` | GET | work | `workspace:read` | Scoped |
| `listWorkspaceSeats` | GET | work | `workspace:read`, `workspace:manage` | Scoped |
| `listWorkspaceTeams` | GET | work | `workspace:read`, `workspace:manage` | Scoped |
| `logTaskTime` | POST | work | `tasks:read`, `tasks:plan` | Scoped |
| `matchBankLine` | POST | service | `reconciliation:write` | Scoped |
| `postBankLine` | POST | service | `reconciliation:write` | Scoped |
| `preflightWebsite` | GET | work | `website:read` | Scoped |
| `prepareTelegramAutopilot` | POST | work | `telegram:conversations`, `telegram:handoff` | Scoped |
| `prepareTelegramReply` | POST | work | `telegram:conversations`, `telegram:reply` | Scoped |
| `prepareWeChatReply` | POST | work | `wechat:conversations`, `wechat:reply` | Scoped |
| `previewOutreachCampaign` | GET | service | `outreach:read` | Scoped |
| `previewReplyDraft` | POST | service | `inbox-drafts:write`, `inbox:read` | Scoped |
| `publishListing` | POST | work | `listings:read`, `listings:publish` | Scoped |
| `purgeDriveFile` | POST | work | `drive:read`, `drive:download`, `drive:transfer`, `drive:manage` | Scoped |
| `putCatalogCustomer` | PUT | service | `catalog:write`, `catalog:read`, `customers:read`, `customers:write` | Scoped |
| `putCatalogPart` | PUT | service | `catalog:write`, `catalog:read`, `parts:read` | Scoped |
| `putCatalogPriceList` | PUT | service | `price-lists:write`, `price-lists:read`, `suppliers:read`, `parts:read` | Scoped |
| `putCatalogSupplier` | PUT | service | `catalog:write`, `catalog:read`, `suppliers:read` | Scoped |
| `readDriveFileContent` | GET | work | `drive:read`, `drive:download`, `drive:transfer` | Scoped |
| `readMediaInboxEmail` | GET | service | `inbox:read` | Scoped |
| `readMediaInboxInstagram` | GET | service | `inbox:read` | Scoped |
| `readMediaInboxMessenger` | GET | service | `inbox:read` | Scoped |
| `readMediaInboxWebsite` | GET | service | `inbox:read` | Scoped |
| `readMediaInboxWhatsApp` | GET | service | `inbox:read` | Scoped |
| `receiveErpPurchaseOrder` | POST | service | `stock:receive`, `purchase-orders:read`, `stock:read` | Scoped |
| `receiveErpReturn` | POST | service | `returns:receive`, `fulfilment:read`, `orders:read` | Scoped |
| `reconcileCallApproval` | POST | work | `calls:read`, `calls:campaign`, `calls:dial` | Scoped |
| `recordErpQuotationAcceptance` | POST | service | `quotes:accept`, `erp:workflow`, `orders:read`, `documents:read` | Scoped |
| `recordProductionOutput` | POST | work | `manufacturing:read`, `manufacturing:write` | Scoped |
| `recordProductionProgress` | POST | work | `manufacturing:read`, `manufacturing:write` | Scoped |
| `recordServiceEstimateAnswer` | POST | work | `service:read`, `service:detail`, `service:approve` | Scoped |
| `reinstateWorkspaceSeat` | POST | work | `workspace:read`, `workspace:manage` | Scoped |
| `releaseProductionOrder` | POST | work | `manufacturing:read`, `manufacturing:write` | Scoped |
| `removeProjectMember` | POST | work | `tasks:read`, `projects:manage` | Scoped |
| `removeReplyDraftFile` | POST | service | `inbox-drafts:write`, `inbox:read` | Scoped |
| `removeTaskReminder` | POST | work | `tasks:read`, `tasks:plan` | Scoped |
| `removeTaskTime` | POST | work | `tasks:read`, `tasks:plan`, `tasks:correct` | Scoped |
| `removeWorkspaceSeat` | POST | work | `workspace:read`, `workspace:manage` | Scoped |
| `reportListingPublication` | POST | work | `listings:read`, `listings:publish` | Scoped |
| `requestCallApproval` | POST | work | `calls:read`, `calls:campaign`, `calls:dial` | Scoped |
| `requestWebsitePublication` | POST | work | `website:read`, `website:write`, `website:request` | Scoped |
| `rescheduleBooking` | POST | work | `bookings:read`, `bookings:calendar`, `bookings:reserve` | Scoped |
| `resetSandbox` | POST | service | `sandbox:manage` | Scoped |
| `restoreDriveFile` | POST | work | `drive:read`, `drive:download`, `drive:transfer`, `drive:manage` | Scoped |
| `restoreDriveVersion` | POST | work | `drive:read`, `drive:download`, `drive:transfer`, `drive:manage` | Scoped |
| `restoreProject` | POST | work | `tasks:read`, `projects:manage` | Scoped |
| `restoreWebsiteRevision` | POST | work | `website:read`, `website:write`, `website:content` | Scoped |
| `retryCrmBulkJob` | POST | service | `bulk:run` | Scoped |
| `reverseJournal` | POST | service | `accounting:correct` | Scoped |
| `reverseProductionOutput` | POST | work | `manufacturing:read`, `manufacturing:write` | Scoped |
| `reviseEstimate` | POST | service | `estimates:write`, `estimates:read` | Scoped |
| `revokeDriveLink` | POST | work | `drive:read`, `drive:share` | Scoped |
| `revokePortalAccess` | POST | work | `customer-portal:read`, `customer-portal:revoke` | Scoped |
| `revokePortalInvitation` | POST | work | `customer-portal:read`, `customer-portal:invite` | Scoped |
| `revokeWorkspaceInvitation` | POST | work | `workspace:read`, `workspace:manage` | Scoped |
| `revokeWorkspaceSeatAccess` | POST | work | `workspace:read`, `workspace:manage` | Scoped |
| `rotateWorkspaceConnection` | POST | work | `workspace:connections`, `workspace:connections-manage` | Scoped |
| `runSandboxAction` | POST | sandbox | `sandbox.inbox:write`, `sandbox.tasks:write`, `sandbox.crm:write`, `sandbox.erp:write` | Sandbox |
| `saveWebsiteContent` | PUT | work | `website:read`, `website:write`, `website:content` | Scoped |
| `saveWebsiteDraft` | PUT | work | `website:read`, `website:write` | Scoped |
| `saveWebsiteWidget` | PUT | work | `channels:read`, `channels:manage` | Scoped |
| `scheduleOutreachCampaign` | POST | service | `outreach:read`, `outreach:send` | Scoped |
| `sendInboxEmail` | POST | service | `inbox:write` | Scoped |
| `sendInboxInstagram` | POST | service | `inbox:write` | Scoped |
| `sendInboxMessenger` | POST | service | `inbox:write` | Scoped |
| `sendInboxWebsite` | POST | service | `inbox:write` | Scoped |
| `sendInboxWhatsApp` | POST | service | `inbox:write` | Scoped |
| `sendReplyDraft` | POST | service | `inbox-drafts:send`, `inbox-drafts:write`, `inbox:read` | Scoped |
| `sendTelegramReply` | POST | work | `telegram:conversations`, `telegram:reply` | Scoped |
| `sendWeChatReply` | POST | work | `wechat:conversations`, `wechat:reply` | Scoped |
| `setAutopilotInboxEmail` | POST | service | `inbox:write` | Scoped |
| `setAutopilotInboxInstagram` | POST | service | `inbox:write` | Scoped |
| `setAutopilotInboxMessenger` | POST | service | `inbox:write` | Scoped |
| `setAutopilotInboxWebsite` | POST | service | `inbox:write` | Scoped |
| `setAutopilotInboxWhatsApp` | POST | service | `inbox:write` | Scoped |
| `setErpOrderReservation` | POST | service | `stock:write`, `stock:read`, `orders:read`, `orders:write` | Scoped |
| `setErpPurchaseOrderStatus` | POST | service | `purchase-orders:write`, `purchase-orders:read`, `stock:read` | Scoped |
| `setInboxInstagramAutomationState` | POST | service | `inbox:automation` | Scoped |
| `setInboxInstagramRules` | PUT | service | `inbox:rules` | Scoped |
| `setInboxMessengerAutomationState` | POST | service | `inbox:automation` | Scoped |
| `setInboxMessengerRules` | PUT | service | `inbox:rules` | Scoped |
| `setInboxWhatsAppAutomationState` | POST | service | `inbox:automation` | Scoped |
| `setInboxWhatsAppRules` | PUT | service | `inbox:rules` | Scoped |
| `setOutreachConsent` | PUT | service | `outreach:read`, `outreach:consent` | Scoped |
| `setProjectMember` | POST | work | `tasks:read`, `projects:manage` | Scoped |
| `setTelegramAutopilot` | POST | work | `telegram:conversations`, `telegram:handoff` | Scoped |
| `setWorkspaceSeatRole` | POST | work | `workspace:read`, `workspace:manage` | Scoped |
| `settleErpCourierBooking` | POST | service | `couriers:book`, `orders:read` | Scoped |
| `submitCrmBulkJob` | POST | service | `bulk:run` | Scoped |
| `suspendWorkspaceSeat` | POST | work | `workspace:read`, `workspace:manage` | Scoped |
| `trackErpCourierBooking` | GET | service | `couriers:read`, `orders:read` | Scoped |
| `transferErpStock` | POST | service | `stock:write`, `stock:read` | Scoped |
| `transitionServiceJob` | POST | work | `service:read`, `service:detail`, `service:write` | Scoped |
| `trashDriveFile` | POST | work | `drive:read`, `drive:download`, `drive:transfer`, `drive:manage` | Scoped |
| `undoBankLine` | POST | service | `reconciliation:correct` | Scoped |
| `unpublishListing` | POST | work | `listings:read`, `listings:publish` | Scoped |
| `updateDriveFile` | POST | work | `drive:read`, `drive:download`, `drive:transfer`, `drive:manage` | Scoped |
| `updateErpDraftOrder` | PATCH | service | `erp:write`, `orders:read`, `orders:write` | Scoped |
| `updateErpSupplier` | PATCH | service | `erp:manage`, `suppliers:read` | Scoped |
| `updateInboxWorkflow` | PATCH | service | `inbox:read`, `inbox-workflow:read`, `inbox-workflow:write` | Scoped |
| `updateListing` | PATCH | work | `listings:read`, `listings:write` | Scoped |
| `updateOutreachCampaign` | PUT | service | `outreach:read`, `outreach:draft` | Scoped |
| `updateProject` | PATCH | work | `tasks:read`, `projects:manage` | Scoped |
| `updateReplyDraft` | PATCH | service | `inbox-drafts:write`, `inbox:read` | Scoped |
| `updateServiceJob` | PATCH | work | `service:read`, `service:detail`, `service:write` | Scoped |
| `updateTask` | PATCH | work | `tasks:read`, `tasks:write` | Scoped |
| `updateWorkspaceSettings` | PATCH | work | `workspace:settings`, `workspace:configure` | Scoped |
| `uploadDriveFile` | POST | work | `drive:read`, `drive:upload` | Scoped |
| `uploadDrivePart` | POST | work | `drive:read`, `drive:download`, `drive:transfer` | Scoped |

## Self-hosted (own)

| Operation | Method | Profile | Required scopes | Access |
|---|---|---|---|---|
| `allocatePayment` | PUT | own | `accounting:write` | Scoped |
| `attachExternalOrder` | PUT | own | `crm:write` | Scoped |
| `cancelPaymentRun` | POST | own | `accounting:correct` | Scoped |
| `createCustomer` | POST | own | `customers:write` | Scoped |
| `createDraftOrder` | POST | own | `orders:write` | Scoped |
| `createJournal` | POST | own | `accounting:write` | Scoped |
| `createPaymentRun` | POST | own | `accounting:write` | Scoped |
| `draftOfficeEmailReply` | POST | own | `inbox:draft`, `inbox:read` | Scoped |
| `getBalanceSheet` | GET | own | `accounting:read` | Scoped |
| `getCashFlow` | GET | own | `accounting:read` | Scoped |
| `getDeal` | GET | own | `crm:read` | Scoped |
| `getInboxEmail` | GET | own | `inbox:read` | Scoped |
| `getInboxEmailMessages` | GET | own | `inbox:read` | Scoped |
| `getInboxInstagram` | GET | own | `inbox:read` | Scoped |
| `getInboxInstagramMessages` | GET | own | `inbox:read` | Scoped |
| `getInboxMessenger` | GET | own | `inbox:read` | Scoped |
| `getInboxMessengerMessages` | GET | own | `inbox:read` | Scoped |
| `getInboxWebsite` | GET | own | `inbox:read` | Scoped |
| `getInboxWebsiteMessages` | GET | own | `inbox:read` | Scoped |
| `getInboxWhatsApp` | GET | own | `inbox:read` | Scoped |
| `getInboxWhatsAppMessages` | GET | own | `inbox:read` | Scoped |
| `getJournal` | GET | own | `accounting:read` | Scoped |
| `getOrder` | GET | own | `orders:read` | Scoped |
| `getProfitAndLoss` | GET | own | `accounting:read` | Scoped |
| `getStockValuation` | GET | own | `accounting:read` | Scoped |
| `getTaxReturn` | GET | own | `accounting:read` | Scoped |
| `getTrialBalance` | GET | own | `accounting:read` | Scoped |
| `listAccounts` | GET | own | `accounting:read` | Scoped |
| `listCustomers` | GET | own | `customers:read` | Scoped |
| `listInboxEmailChats` | GET | own | `inbox:read` | Scoped |
| `listInboxInstagramChats` | GET | own | `inbox:read` | Scoped |
| `listInboxMessengerChats` | GET | own | `inbox:read` | Scoped |
| `listInboxWebsiteChats` | GET | own | `inbox:read` | Scoped |
| `listInboxWhatsAppChats` | GET | own | `inbox:read` | Scoped |
| `listInvoices` | GET | own | `documents:read` | Scoped |
| `listJournals` | GET | own | `accounting:read` | Scoped |
| `listOrders` | GET | own | `orders:read` | Scoped |
| `listParts` | GET | own | `parts:read` | Scoped |
| `listPayables` | GET | own | `accounting:read` | Scoped |
| `listPaymentRuns` | GET | own | `accounting:read` | Scoped |
| `listPayments` | GET | own | `payments:read` | Scoped |
| `listPurchaseOrders` | GET | own | `purchase-orders:read` | Scoped |
| `listQuotes` | GET | own | `documents:read` | Scoped |
| `listReceivables` | GET | own | `accounting:read` | Scoped |
| `listSuppliers` | GET | own | `suppliers:read` | Scoped |
| `readMediaInboxEmail` | GET | own | `inbox:read` | Scoped |
| `readMediaInboxInstagram` | GET | own | `inbox:read` | Scoped |
| `readMediaInboxMessenger` | GET | own | `inbox:read` | Scoped |
| `readMediaInboxWebsite` | GET | own | `inbox:read` | Scoped |
| `readMediaInboxWhatsApp` | GET | own | `inbox:read` | Scoped |
| `receiveAutomationWebhook` | POST | automation |  | Reference only |
| `reverseJournal` | POST | own | `accounting:correct` | Scoped |
| `sendInboxEmail` | POST | own | `inbox:write` | Scoped |
| `sendInboxInstagram` | POST | own | `inbox:write` | Scoped |
| `sendInboxMessenger` | POST | own | `inbox:write` | Scoped |
| `sendInboxWebsite` | POST | own | `inbox:write` | Scoped |
| `sendInboxWhatsApp` | POST | own | `inbox:write` | Scoped |
| `setAutopilotInboxEmail` | POST | own | `inbox:write` | Scoped |
| `setAutopilotInboxInstagram` | POST | own | `inbox:write` | Scoped |
| `setAutopilotInboxMessenger` | POST | own | `inbox:write` | Scoped |
| `setAutopilotInboxWebsite` | POST | own | `inbox:write` | Scoped |
| `setAutopilotInboxWhatsApp` | POST | own | `inbox:write` | Scoped |

## Console (console)

| Operation | Method | Profile | Required scopes | Access |
|---|---|---|---|---|
| `getConsoleBilling` | GET | console |  | Browser only |
| `getConsoleUsage` | GET | console |  | Browser only |
