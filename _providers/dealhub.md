---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.1
  scored_at: '2026-12-26'
api_count: 11
apis:
- baseURL: https://api.dealhub.io
  baseurl_source: declared
  description: Start, track, inspect and retry asynchronous imports of buyer accounts and contacts from a tenant's connected CRM into DealHub, with per-id lookup and aggregate success/failure counts.
  name: DealHub CRM Import API
  phrasing_intents:
  - id: startCrmImport
    intent: Start a CRM import for buyer accounts
    question: How do I bulk-migrate buyer accounts and contacts from Salesforce into DealHub?
  - id: getCrmImportStatus
    intent: Check a CRM import's summary status
    question: How many buyer accounts and contacts imported successfully?
  - id: getCrmImportDetail
    intent: Get full detail of a CRM import
    question: Which contacts within each buyer account migrated?
  - id: lookupCrmImportId
    intent: Look up a CRM id in an import
    question: Is a given CRM id part of my import?
  - id: retryCrmImport
    intent: Retry failed ids in a CRM import
    question: Can I re-run only the failed buyer accounts from an import?
  phrasing_ops: 5
  slug: dealhub-crm-import-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Account API from DealHub — 6 operation(s) for account.
  name: DealHub Account API
  phrasing_intents:
  - id: getCpqSourcedAccount
    intent: Get a CPQ-sourced account
    question: How do I look up a customer account that CPQ syncs with?
  - id: updateCpqSourcedAccount
    intent: Update a CPQ-sourced account
    question: How do I change the billing address on a CPQ-sourced account?
  - id: addCpqSourcedAccount
    intent: Create a CPQ-sourced account
    question: How do I create a new customer account for CPQ?
  - id: getCpqSourcedAccounts
    intent: Get several CPQ-sourced accounts
    question: Can I fetch a batch of CPQ-sourced accounts by ID?
  - id: getCpqSourcedAccountsByUvcaCfacId
    intent: Find CPQ-sourced accounts by UVCA CFAC ID
    question: Which CPQ-sourced accounts share a UVCA CFAC ID?
  - id: getCpqSourcedAccountContacts
    intent: List contacts on a CPQ-sourced account
    question: Who are the contacts on a CPQ-sourced account?
  - id: addCpqSourcedAccountContact
    intent: Add a contact to a CPQ-sourced account
    question: How do I add a new contact to a CPQ-sourced account?
  - id: getCpqSourcedAccountContact
    intent: Get one contact on a CPQ-sourced account
    question: How do I look up a single contact on a CPQ-sourced account?
  phrasing_ops: 9
  slug: dealhub-account-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Accounting API from DealHub — 7 operation(s) for accounting.
  name: DealHub Accounting API
  phrasing_intents:
  - id: specifyCurrentAccountingPeriod
    intent: Open a new accounting period
    question: How do I open a new accounting period and make it current?
  - id: getCurrentAccountingPeriod
    intent: Get the current accounting period
    question: Which accounting period is current right now?
  - id: getJournalEntriesSummary
    intent: Summarize journal entries for a period
    question: Can I get a summary of journal entries for a specific accounting period?
  - id: getRunningBalances
    intent: Get deferred revenue and contract asset balances
    question: What are the deferred revenue and contract asset balances for a revenue schedule as of a date?
  - id: getAccountingEvents
    intent: List accounting events between dates
    question: Which accounting events happened between two dates?
  - id: getJournalEntries
    intent: Export journal entries for a period
    question: Can I export all journal entries for an accounting period?
  - id: getLedgerAccounts
    intent: List ledger accounts
    question: What ledger accounts (GL accounts) exist in the accounting system?
  phrasing_ops: 7
  slug: dealhub-accounting-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Accounts API from DealHub — 10 operation(s) for accounts.
  name: DealHub Accounts API
  phrasing_intents:
  - id: getAccounts
    intent: List accounts
    question: Which accounts are set up in Subskribe?
  - id: addAccount
    intent: Create an account
    question: How do I create a new account?
  - id: getAccount
    intent: Get an account's details
    question: How do I look up an account by its ID?
  - id: updateAccount
    intent: Update an account
    question: How do I change an account's currency or timezone?
  - id: deleteAccount
    intent: Delete an account
    question: How do I delete an account?
  - id: getAccountContacts
    intent: List an account's contacts
    question: Who are the contacts on an account?
  - id: addAccountContact
    intent: Add a contact to an account
    question: How do I add a new contact to an account?
  - id: updateAccountCrmId
    intent: Update an account's CRM ID
    question: How do I sync a customer account's CRM ID?
  phrasing_ops: 17
  slug: dealhub-accounts-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The AI Agent API from DealHub — 7 operation(s) for ai agent.
  name: DealHub AI Agent API
  phrasing_intents:
  - id: generateZeppaArtifact
    intent: Generate zeppa code or documentation from a description
    question: Can I generate zeppa code or documentation from a plain-text description?
  - id: getAgentSession
    intent: Check whether an agent session exists
    question: Is a given agent session still active?
  - id: generateSubscriptionSummary
    intent: Summarize a subscription in plain English
    question: Can I get a plain-English markdown summary of a subscription?
  - id: createAgentSession
    intent: Start a new conversational AI agent session
    question: How do I start a new conversation with the Subskribe AI agent?
  - id: chatResponse
    intent: Send a message to an existing agent session
    question: How do I send a message to an agent session and get a reply?
  - id: chatResponseAsync
    intent: Get an asynchronous chat response for a session
    question: Can I get an agent response to a message in a separate call?
  - id: chatMessages
    intent: List the messages in an agent session
    question: What messages have been exchanged in an agent session?
  phrasing_ops: 7
  slug: dealhub-ai-agent-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The AI Summary API from DealHub — 3 operation(s) for ai summary.
  name: DealHub AI Summary API
  phrasing_intents:
  - id: explainProrationAsync
    intent: Explain a proration calculation asynchronously
    question: How does proration work when I change a subscription mid-cycle?
  - id: explainProration
    intent: Explain the proration calculation for a line item
    question: How is the proration amount on one order line item calculated?
  - id: generateOrderSummary
    intent: Summarize an order in plain English
    question: Can I get a plain-English markdown summary of an order?
  phrasing_ops: 3
  slug: dealhub-ai-summary-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Approvals API from DealHub — 13 operation(s) for approvals.
  name: DealHub Approvals API
  phrasing_intents:
  - id: getApprovalFlows
    intent: List approval flows
    question: What approval flows are defined for my order execution hierarchy?
  - id: addApprovalFlow
    intent: Create an approval flow
    question: How do I add a new approval flow to the order execution hierarchy?
  - id: getApprovalFlowById
    intent: Get an approval flow
    question: What are the details of one approval flow?
  - id: updateApprovalFlow
    intent: Update an approval flow
    question: How do I change the states or rules of an existing approval flow?
  - id: deleteApprovalFlow
    intent: Delete an approval flow
    question: How do I remove an approval flow I no longer use?
  - id: getAllImportDetails
    intent: List approval matrix uploads
    question: Which approval matrix uploads have been made?
  - id: uploadApprovalMatrixCSV
    intent: Upload an approval matrix CSV
    question: How do I upload a CSV with the order approval matrix?
  - id: getApprovalMatrixAsCsv
    intent: Download the approval matrix CSV
    question: Can I download the current order approval matrix as a CSV?
  phrasing_ops: 23
  slug: dealhub-approvals-api
- baseURL: https://api.dealhub.io
  baseurl_source: declared
  description: Endpoints for tracking the status of asynchronous requests.
  name: DealHub Asynchronous Operations API
  phrasing_intents:
  - id: getAsyncRequestStatus
    intent: Check an asynchronous request
    question: Has my version duplicate or activate request finished?
  - id: getAsyncRequestSummary
    intent: Summarize an asynchronous request
    question: How many errors and warnings did a completed asynchronous process report?
  phrasing_ops: 2
  slug: dealhub-asynchronous-operations-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Attachments API from DealHub — 4 operation(s) for attachments.
  name: DealHub Attachments API
  phrasing_intents:
  - id: getMaximumNumberOfAttachmentsPerAccount
    intent: Get the max attachments per account
    question: How many files can one account attach?
  - id: getAttachment
    intent: Download an attachment
    question: How do I download a document attached to an account?
  - id: deleteAttachmentFromAccount
    intent: Unattach and delete an attachment
    question: How do I remove a document from an account?
  - id: listAccountAttachments
    intent: List an account's attachments
    question: Which documents are attached to an account?
  - id: addAttachmentToAccount
    intent: Attach a document to an account
    question: How do I attach a file to an account?
  - id: modifyAttachment
    intent: Update an attachment's details
    question: How do I rename or retag an existing attachment?
  phrasing_ops: 6
  slug: dealhub-attachments-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Authentication API from DealHub — 5 operation(s) for authentication.
  name: DealHub Authentication API
  phrasing_intents:
  - id: revokeApiKey
    intent: Revoke all API keys for my tenant
    question: How do I revoke every API key for my tenant at once?
  - id: getApiKeyById
    intent: Retrieve an API key
    question: How do I look up one API key by its id?
  - id: getAllApiKeys
    intent: List all API keys
    question: Which API keys have been issued for my tenant?
  - id: createApiKey
    intent: Create an API key
    question: How do I create a new API key with a role?
  - id: revokeApiKeyById
    intent: Revoke one API key
    question: How do I revoke a single API key by id?
  - id: getSamlIntegration
    intent: Check SAML integration status
    question: Is SAML single sign-on configured for my tenant?
  - id: addSamlIntegration
    intent: Add a SAML integration
    question: How do I set up SAML single sign-on for my tenant?
  - id: deleteSamlIntegration
    intent: Delete the SAML integration
    question: How do I remove SAML single sign-on from my tenant?
  phrasing_ops: 8
  slug: dealhub-authentication-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Billing API from DealHub — 38 operation(s) for billing.
  name: DealHub Billing API
  phrasing_intents:
  - id: getAccountReceivableContact
    intent: Get the accounts receivable contact
    question: Who is the contact for accounts receivable on my tenant?
  - id: putAccountReceivableContact
    intent: Set the accounts receivable contact
    question: How do I set the contact for accounts receivable?
  - id: getSubscriptionChargeAlias
    intent: Look up a subscription charge alias
    question: Which subscription and charge does a given alias point to?
  - id: addSubscriptionChargeAlias
    intent: Create a subscription charge alias
    question: How do I map my own id to a subscription and charge?
  - id: deleteSubscriptionChargeAlias
    intent: Delete a subscription charge alias
    question: How do I remove an alias I no longer use?
  - id: listAliasesForSubscription
    intent: List aliases for a subscription
    question: What aliases are mapped to a subscription?
  - id: getAutomatedInvoiceRule
    intent: Get an automated invoice rule
    question: How do I read one automated invoice rule by its internal id?
  - id: updateAutomatedInvoiceRule
    intent: Update an automated invoice rule
    question: How do I change the cron schedule of an automated invoice rule?
  phrasing_ops: 49
  slug: dealhub-billing-api
- baseURL: https://your-external-system.com/api/pricing
  baseurl_source: contract
  description: The Callouts API from DealHub — 1 operation(s) for callouts.
  name: DealHub Callouts API
  phrasing_intents:
  - id: getPricing
    intent: Get real-time prices for quote items
    question: How does DealHub get real-time prices while a sales rep builds a quote?
  phrasing_ops: 1
  slug: dealhub-callouts-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Credit Memo API from DealHub — 8 operation(s) for credit memo.
  name: DealHub Credit Memo API
  phrasing_intents:
  - id: voidCreditMemo
    intent: Void a credit memo
    question: How do I cancel a credit memo that was issued by mistake?
  - id: getCreditMemoForAccount
    intent: List credit memos for an account
    question: Which credit memos have been issued to a particular account?
  - id: createStandaloneCreditMemo
    intent: Create a standalone credit memo
    question: How do I issue a credit memo to an account without linking it to an invoice?
  - id: getCreditMemo
    intent: Get a credit memo
    question: What are the details of a specific credit memo?
  - id: updateDraftCreditMemo
    intent: Update a draft credit memo
    question: How do I edit a credit memo that hasn't been posted yet?
  - id: deleteCreditMemo
    intent: Delete a draft credit memo
    question: Can I delete a credit memo that was created by mistake?
  - id: postCreditMemo
    intent: Post a credit memo
    question: How do I mark a credit memo as posted so it can be sent to the customer?
  - id: getCreditMemoDocumentPdf
    intent: Download a credit memo PDF
    question: Can I download the PDF of a credit memo?
  phrasing_ops: 13
  slug: dealhub-credit-memo-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The CRM field mapping API from DealHub — 6 operation(s) for crm field mapping.
  name: DealHub CRM field mapping API
  phrasing_intents:
  - id: getAllImportDetails_1
    intent: List CRM field mapping uploads
    question: Which CRM field mapping uploads have I made?
  - id: uploadCrmFieldMappingCsv
    intent: Upload a CRM field mapping CSV
    question: How do I map my Subskribe fields to a CRM like HubSpot or Salesforce?
  - id: getImportDetailsById_1
    intent: Get a CRM field mapping import
    question: What are the details of one CRM field mapping import?
  - id: getImportResult_1
    intent: Download a CRM field mapping import result
    question: Can I download the CSV of a CRM field mapping import?
  - id: getImportPreview_1
    intent: Preview changes from a CRM field mapping import
    question: What will my CRM fields look like after a field mapping import?
  - id: getCrmFieldMappingAsCsv
    intent: Download my CRM field mappings
    question: Can I download my current CRM field mappings as a CSV?
  - id: submitCrmFieldMappingImport
    intent: Finalize a CRM field mapping import
    question: How do I apply a CRM field mapping import?
  phrasing_ops: 7
  slug: dealhub-crm-field-mapping-api
- baseURL: https://api.dealhub.io
  baseurl_source: declared
  description: Endpoints for integrating external CRM systems with DealHub.
  name: DealHub CRM Integration API
  phrasing_intents:
  - id: authenticateUser
    intent: Authenticate a CRM user for DealHub
    question: How does a CRM server authenticate a user with DealHub?
  - id: createQuote
    intent: Create a quote and redirect to it
    question: How do I create a new quote from a CRM opportunity?
  - id: openQuote
    intent: Open an existing quote for editing
    question: How do I open an existing quote so the user can edit it?
  - id: viewQuotesForOpportunity
    intent: Open the My Proposals page for an opportunity
    question: How do I show all quotes for an opportunity in the CRM?
  - id: viewMyOpportunities
    intent: Open the user's My Opportunities dashboard
    question: How do I open the My Opportunities dashboard for a user?
  phrasing_ops: 5
  slug: dealhub-crm-integration-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Custom Field API from DealHub — 7 operation(s) for custom field.
  name: DealHub Custom Field API
  phrasing_intents:
  - id: createCustomFieldDefinition
    intent: Create a custom field definition
    question: How do I add a custom field to accounts or opportunities?
  - id: getCustomFieldDefinitions
    intent: List custom field definitions for an object type
    question: What custom fields are defined for accounts?
  - id: updateCustomFieldDefinition
    intent: Update a custom field definition
    question: How do I rename an existing custom field definition?
  - id: deleteCustomFieldDefinition
    intent: Delete a custom field definition
    question: How do I remove a custom field definition?
  - id: updateCustomField
    intent: Update one custom field on an object
    question: How do I change a single custom field value on an account?
  - id: getCustomFields
    intent: Get custom fields on an object
    question: What custom field values does an account have?
  - id: updateCustomFields
    intent: Update several custom fields on an object
    question: How do I set multiple custom field values on an account at once?
  - id: forceUpdateCustomFields
    intent: Force-update custom fields on an object
    question: How do I force-set custom fields on an object even if they don't exist yet?
  phrasing_ops: 9
  slug: dealhub-custom-field-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Customization API from DealHub — 2 operation(s) for customization.
  name: DealHub Customization API
  phrasing_intents:
  - id: getSelectionCustomization
    intent: Get the selection customization script
    question: What Zeppa script is currently used for deal selection?
  - id: addSelectionCustomization
    intent: Customize what selections users see
    question: How do I change the script that customizes which selections a user can make?
  - id: getOrderCreationCustomization
    intent: Get the order creation customization script
    question: What Zeppa script is currently used for order creation?
  - id: addOrderCreationCustomization
    intent: Customize how orders are created
    question: Can I change the script that runs when a customer places an order?
  phrasing_ops: 4
  slug: dealhub-customization-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Deal Pulse API from DealHub — 3 operation(s) for deal pulse.
  name: DealHub Deal Pulse API
  phrasing_intents:
  - id: getAllDealPulses
    intent: Get the deal pulse for all sales rooms
    question: What is the deal pulse score across all my sales rooms?
  - id: getDealPulse
    intent: Get the deal pulse for one sales room
    question: What is the deal pulse score for a specific sales room?
  - id: trackDealPulseEvent
    intent: Record a deal pulse event
    question: How do I record a deal pulse event to trigger a score recalculation?
  phrasing_ops: 3
  slug: dealhub-deal-pulse-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Discounts API from DealHub — 3 operation(s) for discounts.
  name: DealHub Discounts API
  phrasing_intents:
  - id: getDiscounts
    intent: List all discounts
    question: What discounts have been defined in my account?
  - id: addDiscount
    intent: Create a discount
    question: How do I create a new discount for my store?
  - id: getDiscount
    intent: Get a discount
    question: What are the details of a specific discount?
  - id: updateDiscount
    intent: Update a discount
    question: Can I change a discount's details after it's in use by an order?
  - id: deleteDiscount
    intent: Delete a discount
    question: How do I remove a discount I no longer offer?
  - id: updateDiscountStatus
    intent: Set a discount's status
    question: How do I pause or reactivate a discount?
  phrasing_ops: 6
  slug: dealhub-discounts-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Documents API from DealHub — 5 operation(s) for documents.
  name: DealHub Documents API
  phrasing_intents:
  - id: getDocumentTemplates
    intent: List predefined terms templates
    question: What predefined terms templates are available for document generation?
  - id: addDocumentTemplate
    intent: Create a predefined terms template
    question: How do I add a reusable terms template to an order?
  - id: getDocumentTemplateVersions
    intent: List versions of a terms template
    question: Which versions exist for a terms template?
  - id: getDocumentTemplate
    intent: Get a terms template
    question: What content does a specific terms template hold?
  - id: updateDocumentTemplate
    intent: Update a terms template
    question: How do I change the content of an existing terms template?
  - id: deleteDocumentTemplate
    intent: Delete a terms template
    question: How do I remove a terms template?
  - id: updateDocumentTemplateStatus
    intent: Set the status of predefined terms
    question: How do I publish or deactivate a standard terms template?
  - id: getDocumentTemplateVersion
    intent: Get one version of a terms template
    question: What did a terms template look like in a specific version?
  phrasing_ops: 8
  slug: dealhub-documents-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Email API from DealHub — 1 operation(s) for email.
  name: DealHub Email API
  phrasing_intents:
  - id: getEmailSettings
    intent: List email settings
    question: What email settings are configured?
  - id: addEmailSetting
    intent: Add an email setting
    question: How do I add a new cc email for an entity?
  - id: updateEmailSetting
    intent: Update an email setting
    question: How do I change the cc email for an entity?
  - id: deleteEmailSetting
    intent: Delete an email setting
    question: How do I remove a cc email setting?
  phrasing_ops: 4
  slug: dealhub-email-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Entities API from DealHub — 3 operation(s) for entities.
  name: DealHub Entities API
  phrasing_intents:
  - id: getEntities
    intent: List entities
    question: Which entities exist in my account?
  - id: create
    intent: Create an entity
    question: How do I create a new entity with a proration scheme?
  - id: getEntityById
    intent: Get an entity
    question: What are the details of a specific entity?
  - id: deleteEntity
    intent: Delete an entity
    question: Can I delete an entity that has no data?
  - id: getLogo
    intent: Get an entity's logo
    question: What logo is stored for an entity?
  - id: uploadLogo
    intent: Upload an entity's logo
    question: How do I change the logo used on invoices and order forms?
  phrasing_ops: 6
  slug: dealhub-entities-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The ERP API from DealHub — 9 operation(s) for erp.
  name: DealHub ERP API
  phrasing_intents:
  - id: processSyncTasks
    intent: Trigger journal entry sync for a period
    question: How do I push journal entries from the accounting period into the ERP?
  - id: processDeleteTasks
    intent: Trigger journal entry deletion for a period
    question: How do I delete journal entries from the ERP for a period?
  - id: syncInvoiceToErp
    intent: Sync one invoice to the ERP
    question: How do I push a single invoice into the ERP?
  - id: isSyncInvoiceToErpEnabled
    intent: Check whether invoices sync to the ERP
    question: Is invoice sync to the ERP turned on?
  - id: syncInvoicesToErp
    intent: Sync multiple invoices to the ERP
    question: How do I push several invoices into the ERP at once?
  - id: syncCreditMemoToErp
    intent: Sync a credit memo to the ERP
    question: How do I push a credit memo into the ERP?
  - id: syncVoidInvoiceToErp
    intent: Send an invoice void to the ERP
    question: How do I trigger an ERP sync for an invoice I voided?
  - id: getInvoiceErpSyncData
    intent: Get an invoice's ERP sync status
    question: Has a given invoice been synced to the ERP?
  phrasing_ops: 9
  slug: dealhub-erp-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Experimental API from DealHub — 17 operation(s) for experimental.
  name: DealHub Experimental API
  phrasing_intents:
  - id: generateZeppaArtifact
    intent: Generate zeppa code or documentation
    question: Can I generate zeppa code from a description?
  - id: explainProrationAsync
    intent: Explain proration asynchronously
    question: Can I get an asynchronous explanation of how proration was calculated?
  - id: explainProration
    intent: Explain proration
    question: How was proration calculated for a line item?
  - id: getAgentSession
    intent: Check whether an AI agent session exists
    question: Does a given AI agent session exist?
  - id: generateSubscriptionSummary
    intent: Summarize a subscription in plain English
    question: Can I get a plain-English markdown summary of a subscription?
  - id: generateOrderSummary
    intent: Summarize an order in plain English
    question: Can I get a plain-English markdown summary of an order?
  - id: createAgentSession
    intent: Start a new AI agent session
    question: How do I start a new conversation with the Subskribe AI agent?
  - id: chatResponse
    intent: Send a message to an agent session
    question: Can I send a message to an existing agent session and get a reply?
  phrasing_ops: 21
  slug: dealhub-experimental-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Foreign Exchange API from DealHub — 4 operation(s) for foreign exchange.
  name: DealHub Foreign Exchange API
  phrasing_intents:
  - id: refreshExchangeRates
    intent: Refresh transactional FX rates for a date
    question: How do I load the latest transactional exchange rates for all supported currencies as of a given date?
  - id: getLatestExchangeRates
    intent: Get the latest transactional FX rates
    question: What are the latest transactional exchange rates for all supported currency pairs?
  - id: getExchangeRateAsOf
    intent: Get a transactional FX rate as of a date
    question: What was the transactional exchange rate for EUR to USD as of a specific date?
  - id: refreshExchangeRatePair
    intent: Refresh a single FX rate for a date
    question: How do I fetch and store just one currency pair's transactional rate for a given effective date?
  phrasing_ops: 4
  slug: dealhub-foreign-exchange-api
- baseURL: https://api.dealhub.io
  baseurl_source: declared
  description: The Get Products Information API from DealHub — 2 operation(s) for get products information.
  name: DealHub Get Products Information API
  phrasing_intents:
  - id: getProductsParameters
    intent: Get pricing parameters for SKUs
    question: What parameters does the pricing engine need to calculate prices for my SKUs?
  - id: getProductsPricing
    intent: Get prices for SKUs
    question: How much does each of my SKUs cost in a given currency and geography?
  phrasing_ops: 2
  slug: dealhub-get-products-information-api
- baseURL: https://api.dealhub.io
  baseurl_source: declared
  description: Endpoints for programmatic quote simulation, generation, and lifecycle actions.
  name: DealHub Headless Quoting API
  phrasing_intents:
  - id: simulateQuote
    intent: Calculate a quote without saving it
    question: How do I get real-time pricing for a quote without creating a permanent record?
  - id: generateQuote
    intent: Create a quote and submit it for approval
    question: How do I create an official quote linked to a CRM opportunity and start approval workflows?
  - id: submitQuote
    intent: Submit a draft quote for approval
    question: How do I send an existing draft quote out for approval?
  - id: publishQuote
    intent: Publish a quote to a DealRoom
    question: How do I publish a quote that is ready to be sent to a DealRoom?
  - id: signQuoteExternally
    intent: Mark a quote as won with external signing
    question: How do I mark a quote as won after a customer signs it externally?
  - id: getQuoteId
    intent: Look up a quote ID from its proposal ID
    question: How do I find the DealHub quote ID for a proposal I see in the UI?
  - id: generateQuote-1
    intent: Create a quote through the legacy generate-1 endpoint
    question: Is there an older generate-1 endpoint for creating quotes?
  phrasing_ops: 7
  slug: dealhub-headless-quoting-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Health API from DealHub — 1 operation(s) for health.
  name: DealHub Health API
  phrasing_intents:
  - id: ping_1
    intent: Ping the API to check auth works
    question: Is the API up and is my auth set up correctly?
  phrasing_ops: 1
  slug: dealhub-health-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Import API from DealHub — 10 operation(s) for import.
  name: DealHub Import API
  phrasing_intents:
  - id: getImportResult_2
    intent: Get the result of an import
    question: What did my import actually create?
  - id: getDataImports
    intent: List all imported items
    question: Which items have been imported?
  - id: validateMultiPartFileImport
    intent: Validate an import file
    question: How do I check an import file before creating an import?
  - id: getDataImportById
    intent: Get one imported item
    question: What did a specific import item create?
  - id: getNewOrderExportInImportFormat
    intent: Export new orders for re-import
    question: Can I export new orders as CSV for re-import?
  - id: getAmendmentOrderExportInImportFormat
    intent: Export amendment orders for re-import
    question: Can I export amendment orders for a specific amendment generation?
  - id: getAccountContactsInImportFormat
    intent: Export account contacts for re-import
    question: Can I export account contacts as CSV for re-import?
  - id: getCatalogDataInImportFormat
    intent: Export catalog data for re-import
    question: Can I export product, plan and charge data for re-import?
  phrasing_ops: 11
  slug: dealhub-import-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Integrations API from DealHub — 35 operation(s) for integrations.
  name: DealHub Integrations API
  phrasing_intents:
  - id: addIntegration
    intent: Add an Anrok integration
    question: How do I connect my Anrok account to Subskribe?
  - id: testIntegration
    intent: Test an Anrok integration
    question: Can I check that my Anrok integration is working?
  - id: validateAddress
    intent: Validate an address with Anrok
    question: Can I verify an address against Anrok's database?
  - id: getIntegration
    intent: Get an Anrok integration
    question: What details are stored for my Anrok integration?
  - id: ping
    intent: Ping Avalara to confirm it's working
    question: How do I confirm Avalara is reachable after I set up the integration?
  - id: getIntegration_1
    intent: Get an Avalara integration
    question: What account and company code does my Avalara integration use?
  - id: getIntegrationByTenant
    intent: Get my Avalara integration
    question: Which Avalara integration is set up for my tenant?
  - id: integrate
    intent: Create an Avalara integration
    question: How do I set up an Avalara integration for my account?
  phrasing_ops: 43
  slug: dealhub-integrations-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Intelligent Sales Room API from DealHub — 41 operation(s) for intelligent sales room.
  name: DealHub Intelligent Sales Room API
  phrasing_intents:
  - id: getAccountContactViaShareLink
    intent: List contacts in a sales room
    question: Who are the contacts in a sales room I was invited to?
  - id: addAccountContactViaShareLink
    intent: Add a contact to a sales room
    question: How do I add a new contact to a sales room?
  - id: updateAccountContactViaShareLink
    intent: Update a contact in a sales room
    question: How do I change a contact's email in a sales room?
  - id: createCompositeOrderDocumentForSalesRoom
    intent: Generate a composite order PDF for a sales room
    question: Can I get a PDF of the composite order details for a sales room?
  - id: deleteFile
    intent: Delete a file from a sales room
    question: How do I remove an uploaded file from a sales room?
  - id: getFiles
    intent: List files in a sales room
    question: What files are uploaded to a sales room?
  - id: uploadFile
    intent: Upload a file to a sales room
    question: How do I upload a file to a sales room?
  - id: createSalesRoom
    intent: Create a sales room for an order
    question: How do I create a new intelligent sales room for an order?
  phrasing_ops: 48
  slug: dealhub-intelligent-sales-room-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Invoice API from DealHub — 1 operation(s) for invoice.
  name: DealHub Invoice API
  phrasing_intents:
  - id: getCpqSourcedAccountInvoices
    intent: List CPQ-sourced invoices for an account
    question: Which invoices were generated from CPQ for a given account?
  phrasing_ops: 1
  slug: dealhub-invoice-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Jobs API from DealHub — 4 operation(s) for jobs.
  name: DealHub Jobs API
  phrasing_intents:
  - id: dispatch
    intent: Dispatch a tenant job
    question: How do I kick off a background job for a tenant?
  - id: executeTenantJob
    intent: Retry a tenant job
    question: How do I retry a failed tenant job?
  - id: cancelTenantJob
    intent: Cancel a tenant job
    question: How do I stop a tenant job that is still running?
  - id: getTenantJob
    intent: Get a tenant job
    question: What is the status of a tenant job?
  phrasing_ops: 4
  slug: dealhub-jobs-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Notifications API from DealHub — 3 operation(s) for notifications.
  name: DealHub Notifications API
  phrasing_intents:
  - id: getAllNotificationSubscriptionsForTenant
    intent: List all notification subscriptions
    question: Which notification targets and events are set up for my tenant?
  - id: addTargetAndEventsSubscriptions
    intent: Add a notification target and events
    question: How do I start getting notifications to a new email or webhook?
  - id: subscribeExistingNotificationTargetToEvent
    intent: Attach an event to an existing notification target
    question: How do I start receiving notifications for an event on a target I already have?
  - id: unsubscribeTargetOrEvent
    intent: Unsubscribe a notification target from an event
    question: How do I stop getting notifications for an event on a target?
  phrasing_ops: 4
  slug: dealhub-notifications-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Opportunity API from DealHub — 4 operation(s) for opportunity.
  name: DealHub Opportunity API
  phrasing_intents:
  - id: createOpportunity
    intent: Create a standalone opportunity
    question: How do I create a new opportunity record that isn't tied to an order?
  - id: updateOpportunity
    intent: Update a standalone opportunity
    question: Can I change the stage of an existing opportunity?
  - id: resetOpportunityClosedState
    intent: Reopen a closed opportunity
    question: How do I reopen an opportunity that was closed?
  - id: getOpportunitiesByAccountCrmId
    intent: List opportunities for an account
    question: Which opportunities belong to an account in the CRM?
  phrasing_ops: 4
  slug: dealhub-opportunity-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Order API from DealHub — 3 operation(s) for order.
  name: DealHub Order API
  phrasing_intents:
  - id: getOrder_1
    intent: Get an order by identifier
    question: How do I look up a subscription order by its identifier?
  - id: getMemoizedInvoiceItems
    intent: Compute memoized invoice items for an order
    question: How do I compute the memoized invoice items for a subscription order?
  - id: postBillableOrder
    intent: Create a billable subscription order
    question: How do I create a new billable order for a subscription?
  phrasing_ops: 3
  slug: dealhub-order-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Orders API from DealHub — 22 operation(s) for orders.
  name: DealHub Orders API
  phrasing_intents:
  - id: updateCompositeOrderStatus
    intent: Set a composite order's status
    question: How do I mark a composite order as submitted or executed?
  - id: getCompositeOrder
    intent: Get a composite order
    question: What are the details of a composite order?
  - id: deleteCompositeOrder
    intent: Delete a composite order
    question: How do I delete a composite order?
  - id: executeOrder
    intent: Mark a composite order as executed
    question: How do I mark a composite order as executed?
  - id: getCompositeOrderDocument
    intent: Download a composite order form PDF
    question: How do I download the PDF of a composite order form?
  - id: createCompositeOrderDocument
    intent: Generate a composite order form PDF
    question: How do I generate a composite order form PDF?
  - id: getOpportunities
    intent: List opportunities for an account
    question: Which opportunities are associated with an account?
  - id: getOpportunityByCrmOpportunityId
    intent: Get an opportunity by CRM ID
    question: What are the details of an opportunity in the CRM?
  phrasing_ops: 29
  slug: dealhub-orders-api
- baseURL: https://api.dealhub.io
  baseurl_source: declared
  description: Endpoints for integrating Partner Relationship Management (PRM) systems.
  name: DealHub Partner Integration API
  phrasing_intents:
  - id: authenticatePartnerUser
    intent: Authenticate a partner user
    question: How does a partner user log in to DealHub from their CRM?
  - id: createPartnerQuote
    intent: Get a link to create a quote
    question: How does a partner user create a new quote for an opportunity?
  - id: openPartnerQuote
    intent: Get a link to open an existing quote
    question: How does a partner user open an existing quote?
  - id: openPartnerOpportunity
    intent: Get a link to view an opportunity's quotes
    question: How does a partner user see all quotes on an opportunity?
  phrasing_ops: 4
  slug: dealhub-partner-integration-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Payments API from DealHub — 17 operation(s) for payments.
  name: DealHub Payments API
  phrasing_intents:
  - id: getBankAccount
    intent: Get a payment bank account
    question: How do I look up a bank account used for payments?
  - id: deleteBankAccount
    intent: Delete a payment bank account
    question: How do I remove a bank account from my payments?
  - id: manualPaymentRetry
    intent: Retry a failed payment
    question: How do I retry a payment that failed?
  - id: getPaymentIntegrations
    intent: List payment integrations
    question: Which payment gateways are set up for my tenant?
  - id: getLedgerAccountsForPaymentBankAccount
    intent: Get ledger accounts for a bank account
    question: Which cash and expense ledger accounts can a payment bank account map to?
  - id: processPaymentForInvoice
    intent: Pay an invoice automatically
    question: How does an automatic payment get processed for an invoice?
  - id: getPaymentRetryConfig
    intent: Get the payment retry configuration
    question: What retry policy does the tenant use for payments?
  - id: upsertPaymentRetryConfig
    intent: Create or update a payment retry config
    question: How do I change the retry policy for payments?
  phrasing_ops: 21
  slug: dealhub-payments-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Platform Feature API from DealHub — 1 operation(s) for platform feature.
  name: DealHub Platform Feature API
  phrasing_intents:
  - id: isAccountingFeatureEnabled
    intent: Check whether accounting is enabled
    question: Is the accounting feature turned on for my tenant?
  phrasing_ops: 1
  slug: dealhub-platform-feature-api
- baseURL: https://api.dealhub.io
  baseurl_source: declared
  description: Endpoints for exporting Playbook configuration and data in JSON format, and for generating a Generate Quote API request template based on the Playbook structure.
  name: DealHub Playbook API
  phrasing_intents:
  - id: exportPlaybookData
    intent: Export a playbook's configuration
    question: How do I export the configuration of a playbook in a specific version?
  - id: getGenerateQuoteTemplate
    intent: Get a quote template for a playbook
    question: What does a blank quote request look like for a playbook in a version?
  phrasing_ops: 2
  slug: dealhub-playbook-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Prismatic API from DealHub — 6 operation(s) for prismatic.
  name: DealHub Prismatic API
  phrasing_intents:
  - id: getSchema
    intent: Get the Prismatic field schema for an object type
    question: What fields does Prismatic expect for an account or invoice?
  - id: getAppUrl
    intent: Get the Prismatic app URL
    question: Is the Prismatic feature enabled for my tenant?
  - id: generateMarketplaceJwt
    intent: Generate a JWT for the embedded marketplace
    question: How do I authenticate my user with the embedded Prismatic marketplace?
  - id: syncInvoice
    intent: Trigger a Prismatic invoice sync
    question: How do I force Prismatic to sync a specific invoice?
  - id: isSyncInvoiceEnabled
    intent: Check whether Prismatic invoice sync is enabled
    question: Is Prismatic invoice sync turned on for my tenant?
  - id: syncInvoices
    intent: Trigger Prismatic invoice syncs for several invoices
    question: Can I sync multiple invoices with Prismatic in one request?
  phrasing_ops: 6
  slug: dealhub-prismatic-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Product Catalog API from DealHub — 29 operation(s) for product catalog.
  name: DealHub Product Catalog API
  phrasing_intents:
  - id: getCharge
    intent: Get a charge's details
    question: What are the details of a specific charge?
  - id: getRevRecFieldsAsCsv
    intent: Download charge revenue recognition fields as CSV
    question: Can I export the revenue recognition fields for my charges as a CSV?
  - id: backfillRevRecFields
    intent: Backfill revenue recognition fields on charges
    question: How do I fill in missing revenue recognition fields on a batch of charges?
  - id: getChargeLedgerAccounts
    intent: Get the ledger accounts mapped to a charge
    question: Which ledger accounts are mapped to a particular charge?
  - id: mapLedgerAccountsToCharge
    intent: Map ledger accounts to a charge
    question: How do I assign ledger accounts to a charge on a plan?
  - id: getReplacedPlans
    intent: List plans that replace a plan
    question: Which plans replace a given plan?
  - id: getPlans
    intent: List a product's plans
    question: What plans exist for a product?
  - id: addPlan
    intent: Create a plan
    question: How do I create a new plan for a product?
  phrasing_ops: 42
  slug: dealhub-product-catalog-api
- baseURL: https://api.dealhub.io
  baseurl_source: declared
  description: The Product Hierarchy (Beta) API from DealHub — 1 operation(s) for product hierarchy (beta).
  name: DealHub Product Hierarchy (Beta) API
  phrasing_intents:
  - id: getProductHierarchy
    intent: Get a version's product hierarchy
    question: What products, bundles and labels are in a version's product hierarchy?
  - id: updateProductHierarchy
    intent: Create or update a version's product hierarchy
    question: How do I build a product hierarchy for a draft version?
  - id: deleteFromProductHierarchy
    intent: Delete items from a version's product hierarchy
    question: How do I remove products or bundles from a draft version's hierarchy?
  phrasing_ops: 3
  slug: dealhub-product-hierarchy-beta-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Product Provisioning API from DealHub — 1 operation(s) for product provisioning.
  name: DealHub Product Provisioning API
  phrasing_intents:
  - id: syncSkus
    intent: Sync product SKUs to the provisioning system
    question: How do I push my product SKUs into the provisioning system?
  phrasing_ops: 1
  slug: dealhub-product-provisioning-api
- baseURL: https://api.dealhub.io
  baseurl_source: declared
  description: Endpoints for retrieving and managing quotes, opportunities, and related documents.
  name: DealHub Quote Management API
  phrasing_intents:
  - id: getQuoteById
    intent: Get a quote by its ID
    question: How do I fetch one quote's details by its DealHub ID?
  - id: getQuotes
    intent: List quotes
    question: Which quotes are linked to a given CRM opportunity?
  - id: createOpportunity
    intent: Create a renewal opportunity
    question: How do I create a new opportunity for renewal automation?
  - id: getQuoteDocument
    intent: Download a submitted quote as a document
    question: How do I download the PDF of a submitted quote?
  - id: getDealRoomSigners
    intent: List who signed a contract in a DealRoom
    question: Who has signed the contract in a DealRoom for a given opportunity?
  phrasing_ops: 5
  slug: dealhub-quote-management-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Refunds API from DealHub — 2 operation(s) for refunds.
  name: DealHub Refunds API
  phrasing_intents:
  - id: getRefunds
    intent: List refunds for an account
    question: How do I see all refunds issued to an account?
  - id: createAndApplyRefund
    intent: Refund a payment
    question: How do I issue a refund for a credit memo?
  - id: getRefundById
    intent: Retrieve a refund by its ID
    question: What are the details of a refund when I only have its refund ID?
  phrasing_ops: 3
  slug: dealhub-refunds-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Reports API from DealHub — 4 operation(s) for reports.
  name: DealHub Reports API
  phrasing_intents:
  - id: run
    intent: Run a report and return it as CSV
    question: How do I get a report's CSV output right away?
  - id: generate
    intent: Generate a report for later download
    question: Can I kick off a report and fetch its result later?
  - id: getReportOutput
    intent: Download a generated report's CSV
    question: How do I download the CSV of a report I generated earlier?
  - id: getPredefinedReportDefs
    intent: List the reports available to my tenant
    question: Which reports can I run against my tenant?
  phrasing_ops: 4
  slug: dealhub-reports-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Revenue Enablement API from DealHub — 8 operation(s) for revenue enablement.
  name: DealHub Revenue Enablement API
  phrasing_intents:
  - id: enableRevenueRecognition
    intent: Enable revenue recognition
    question: Can I turn on revenue recognition for my subscriptions?
  - id: doesOpenAccountingPeriodExist
    intent: Check whether an accounting period is open
    question: Is there an open accounting period right now?
  - id: areAllChargesTaggedWithRevenueRules
    intent: Check all charges have revenue rules
    question: Are all charges tagged with revenue rules?
  - id: areAllChargesTaggedWithGLAccounts
    intent: Check all charges have GL accounts
    question: Are all charges tagged with general ledger accounts?
  - id: doAllOrderLinesHaveSchedules
    intent: Check all order lines have schedules
    question: Do all order lines have revenue schedules?
  - id: areAccountingEventsPresentForAllTransactionTypes
    intent: Check accounting events for all transaction types
    question: Are accounting events generated for every transaction type?
  - id: getRevenueEnablementProgress
    intent: Get revenue enablement progress
    question: What is the current progress toward revenue recognition?
  - id: upsertRevenueEnablementProgress
    intent: Update revenue enablement progress
    question: How do I record that revenue schedules were reviewed?
  phrasing_ops: 9
  slug: dealhub-revenue-enablement-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Revenue Recognition API from DealHub — 9 operation(s) for revenue recognition.
  name: DealHub Revenue Recognition API
  phrasing_intents:
  - id: getRecognitionEventsBySubscriptionIdChargeId
    intent: Get revenue recognition events for a charge
    question: How do I see the revenue recognition events for one subscription charge?
  - id: createRecognitionEvent
    intent: Record a revenue recognition event
    question: How do I record that a subscription deliverable was completed?
  - id: getRecognitionRuleById
    intent: List revenue recognition rules
    question: What revenue recognition rules are configured?
  - id: addRecognitionRule
    intent: Create a revenue recognition rule
    question: How do I set up a rule that recognizes revenue when a deliverable is completed?
  - id: getRecognitionRuleById_1
    intent: Look up a revenue recognition rule
    question: Which revenue recognition rule applies to a specific subscription?
  - id: deleteRule
    intent: Delete a revenue recognition rule
    question: How do I delete a revenue recognition rule?
  - id: createBulkRevenueRecognition
    intent: Run a bulk revenue recognition
    question: How do I recognize revenue across many subscriptions at once?
  - id: getBulkRevenueRecognition
    intent: Get a bulk revenue recognition
    question: What is the status of a bulk revenue recognition I started?
  phrasing_ops: 11
  slug: dealhub-revenue-recognition-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Search API from DealHub — 1 operation(s) for search.
  name: DealHub Search API
  phrasing_intents:
  - id: search
    intent: Run a search query
    question: How do I run a search query against the resource hub?
  - id: searchPost
    intent: Run a large raw search query
    question: How do I search many deals with a long JSON query body?
  phrasing_ops: 2
  slug: dealhub-search-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Settings API from DealHub — 22 operation(s) for settings.
  name: DealHub Settings API
  phrasing_intents:
  - id: getTermSection
    intent: Get a predefined terms section
    question: What does a specific predefined terms section contain?
  - id: updateTermSection
    intent: Update a predefined terms section
    question: How do I rename or move a terms section?
  - id: deleteTermSection
    intent: Delete a predefined terms section
    question: How do I remove a terms section?
  - id: getTermSections
    intent: List predefined terms sections
    question: Which predefined terms sections exist?
  - id: addTermSection
    intent: Add a predefined terms section
    question: How do I add a new terms section?
  - id: getTaxRateStrategy
    intent: Get a tax rate strategy for a country
    question: What tax rate strategy applies to a country?
  - id: updateTaxRateStrategy
    intent: Update a tax rate strategy
    question: How do I change the tax rate a strategy uses?
  - id: deleteTaxRateStrategy
    intent: Delete a tax rate strategy
    question: How do I remove a tax rate strategy?
  phrasing_ops: 44
  slug: dealhub-settings-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Subscriptions API from DealHub — 20 operation(s) for subscriptions.
  name: DealHub Subscriptions API
  phrasing_intents:
  - id: getSubscriptionById
    intent: Get a subscription's details
    question: What are the details of a subscription?
  - id: updateSubscription
    intent: Update a subscription's details
    question: Can I change the billing contact on a subscription?
  - id: getDraftAmendment
    intent: Generate a draft amendment for a subscription
    question: Can I generate a draft amendment order for a subscription?
  - id: getDraftRenewal
    intent: Generate a draft renewal for a subscription
    question: Can I generate a draft renewal order for a subscription?
  - id: subscriptionModifiable
    intent: Check whether a subscription can be deleted
    question: Is a particular subscription still allowed to be deleted?
  - id: subscriptionReversible
    intent: Check whether a subscription can be reverted
    question: Can I roll back a subscription to a previous version?
  - id: getSubscriptionBillingPeriods
    intent: List a subscription's billing periods
    question: What billing periods has a subscription had?
  - id: sendTestNotificationsForSubscription
    intent: Send test notifications for a subscription
    question: Can I send test notifications for a subscription?
  phrasing_ops: 21
  slug: dealhub-subscriptions-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The TemplateScript API from DealHub — 1 operation(s) for templatescript.
  name: DealHub Template Script API
  phrasing_intents:
  - id: getTemplateScripts
    intent: List template scripts
    question: Which template scripts are available for a given type?
  - id: addTemplateScript
    intent: Add a template script
    question: How do I add a new template script for a type?
  - id: disableTemplateScript
    intent: Disable a template script
    question: How do I disable a template script so it stops running?
  phrasing_ops: 3
  slug: dealhub-templatescript-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Tenant API from DealHub — 1 operation(s) for tenant.
  name: DealHub Tenant API
  phrasing_intents:
  - id: createRevHubTenant
    intent: Create a RevHub tenant
    question: How do I create a new RevHub tenant for a customer?
  phrasing_ops: 1
  slug: dealhub-tenant-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Usage API from DealHub — 11 operation(s) for usage.
  name: DealHub Usage API
  phrasing_intents:
  - id: bankTransactionsMatch
    intent: Match bank transactions to invoices
    question: How do I match bank transactions to the invoices they paid?
  - id: addAndApplyBulkPaymentsCsv
    intent: Apply bulk payments from a CSV
    question: Can I upload a CSV of payments and apply them to invoices in one go?
  - id: performOnDemandUsageAggregation
    intent: Aggregate raw usage records on demand
    question: Can I trigger usage aggregation for raw usage records that haven't been processed yet?
  - id: uploadSubscriptionUsageCSV
    intent: Upload subscription usage records from a CSV
    question: How do I load usage records for subscriptions from a CSV file?
  - id: addUsage
    intent: Load a single usage record
    question: Can I add one usage record for a subscription?
  - id: getUsageAggregatesForSubscription
    intent: Get aggregated usage for a subscription
    question: How much usage has a subscription used between two dates?
  - id: getUsageStatsForSubscription
    intent: Get prepaid drawdown stats for a subscription
    question: How much of a subscription's prepaid drawdown has been used?
  - id: getUsageStatsForSubscriptionCsv
    intent: Export a subscription's drawdown stats as CSV
    question: Can I download a subscription's prepaid drawdown stats as a CSV?
  phrasing_ops: 11
  slug: dealhub-usage-api
- baseURL: https://api.dealhub.io
  baseurl_source: declared
  description: Endpoints for retrieving and managing user data.
  name: DealHub User Management API
  phrasing_intents:
  - id: getUserByLogin
    intent: Look up a user by login name
    question: How do I find a user's profile from their login name?
  - id: getUserById
    intent: Look up a user by ID
    question: Can I fetch a user's details when I only have their user ID?
  - id: getUsers
    intent: List users
    question: Can I list only active or only inactive users?
  - id: updateUsersV1
    intent: Update existing users (v1)
    question: How do I change an existing user's details with the v1 endpoint?
  - id: createOrUpdateUsersV2
    intent: Create or update users (v2)
    question: Can I create new users and update existing ones in one call?
  phrasing_ops: 5
  slug: dealhub-user-management-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Users API from DealHub — 10 operation(s) for users.
  name: DealHub Users API
  phrasing_intents:
  - id: getUserGroups
    intent: List user groups
    question: Which user groups exist in the system?
  - id: addUserGroup
    intent: Create a user group
    question: How do I create a new user group?
  - id: updateUserGroup
    intent: Update a user group
    question: How do I rename an existing user group?
  - id: getUserGroup
    intent: Get a user group
    question: What users belong to a particular user group?
  - id: deleteUserGroup
    intent: Delete a user group
    question: How do I delete a user group?
  - id: uploadCSV
    intent: Bulk load users from a CSV
    question: How do I add many users at once from a CSV file?
  - id: resendEmailForExistingUser
    intent: Resend a user's welcome email
    question: A user didn't register within 24 hours; how do I resend their welcome email?
  - id: getUsers
    intent: List users
    question: Who are all the users in the system?
  phrasing_ops: 15
  slug: dealhub-users-api
- baseURL: https://api.dealhub.io
  baseurl_source: declared
  description: Endpoints for retrieving, creating, and managing versions.
  name: DealHub Version Management API
  phrasing_intents:
  - id: getVersionById
    intent: Look up a version by ID
    question: How do I fetch a version when I only have its DealHub ID?
  - id: getVersionByName
    intent: Look up a version by name
    question: Can I find a version using its name instead of its ID?
  - id: getVersions
    intent: List versions
    question: Which versions exist in the catalog?
  - id: duplicateVersion
    intent: Duplicate a version
    question: How do I copy a version into a new one with a different name?
  - id: activateVersion
    intent: Activate a draft version
    question: How do I promote a draft version to active?
  phrasing_ops: 5
  slug: dealhub-version-management-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Bank Transactions API from DealHub — 3 operation(s) for bank transactions.
  name: DealHub Bank Transactions API
  phrasing_intents:
  - id: getBankTransactionPotentialInvoices
    intent: List bank transactions with potential invoices
    question: Which bank transactions have potential invoices?
  - id: deleteBankTransaction
    intent: Delete a bank transaction record
    question: How do I remove a bank transaction record?
  - id: bankTransactionsCsv
    intent: Import bank transactions from a CSV
    question: How do I import bank transactions from a CSV file?
  phrasing_ops: 3
  slug: dealhub-bank-transactions-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Metrics/Reporting API from DealHub — 3 operation(s) for metrics/reporting.
  name: DealHub Metrics/Reporting API
  phrasing_intents:
  - id: getExternalArrMetrics
    intent: Get an external ARR metrics request
    question: What does a specific external ARR metrics request contain?
  - id: getExternalArrMetrics_1
    intent: List external ARR metrics requests
    question: Which external ARR metrics requests have been submitted?
  - id: addExternalArrMetrics
    intent: Request external ARR metrics
    question: How do I request external ARR metrics for a period?
  - id: populateArrMetricsForSubscription
    intent: Generate ARR metrics for a subscription
    question: How do I regenerate ARR metrics for a subscription?
  phrasing_ops: 4
  slug: dealhub-metrics-reporting-api
- baseURL: https://api.app.subskribe.com
  baseurl_source: contract
  description: The Rate Card API from DealHub — 5 operation(s) for rate card.
  name: DealHub Rate Card API
  phrasing_intents:
  - id: updateRateCardCsv
    intent: Replace a rate card's price table from CSV
    question: How do I replace the price table of an existing rate card with a CSV?
  - id: getRateCards
    intent: List rate cards
    question: Which rate cards are stored in the system?
  - id: addRateCardCsv
    intent: Create a rate card from a CSV price table
    question: How do I create a new rate card from a CSV price table?
  - id: getPriceAttributesCsv
    intent: Export price attributes as CSV
    question: How do I download the price attributes defined in the system as a CSV?
  - id: importPriceAttributes
    intent: Import price attributes from a CSV
    question: How do I import new price attributes into the system from a CSV?
  - id: getRateCardPriceTable
    intent: Get a rate card's price table
    question: What prices are in a particular rate card?
  phrasing_ops: 6
  slug: dealhub-rate-card-api
artifact_total: 86
asyncapis:
- description: ''
  name: Dealhub Webhooks
  slug: dealhub-webhooks
collections:
- collection_type: open
  name: Callout API
  slug: open-dealhub-callout-api
- collection_type: open
  name: CRM API
  slug: open-dealhub-crm-api
- collection_type: open
  name: CRM Import API
  slug: open-dealhub-crm-import-api
- collection_type: open
  name: External Query
  slug: open-dealhub-external-query
- collection_type: open
  name: Headless API
  slug: open-dealhub-headless-api
- collection_type: open
  name: Partner API
  slug: open-dealhub-partner-api
- collection_type: open
  name: Pricing API
  slug: open-dealhub-pricing-api
- collection_type: open
  name: Quote API
  slug: open-dealhub-quote-api
- collection_type: open
  name: Subskribe API
  slug: open-dealhub-subskribe-api
- collection_type: open
  name: User API
  slug: open-dealhub-user-api
- collection_type: open
  name: Version API
  slug: open-dealhub-version-api
common:
- group: other
  href: https://artifacts.apis.io/dealhub/capabilities/dealhub-capability-edges.yml
  title: DealHub Business Capability Map
  type: CapabilityMap
  url: capabilities/dealhub-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/dealhub/overlays/dealhub-quote-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dealhub-quote-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dealhub/overlays/dealhub-headless-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dealhub-headless-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dealhub/overlays/dealhub-crm-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dealhub-crm-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dealhub/overlays/dealhub-user-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dealhub-user-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dealhub/overlays/dealhub-partner-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dealhub-partner-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dealhub/overlays/dealhub-pricing-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dealhub-pricing-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dealhub/overlays/dealhub-version-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dealhub-version-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dealhub/overlays/dealhub-subskribe-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dealhub-subskribe-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dealhub/overlays/dealhub-external-query-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dealhub-external-query-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dealhub/overlays/dealhub-callout-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dealhub-callout-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/dealhub/security/dealhub-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dealhub-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://dealhub.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.dealhub.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.dealhub.io/docs/introduction-to-dealhub-apis
- group: docs
  title: ''
  type: APIReference
  url: https://developers.dealhub.io/reference/getquotebyid
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.dealhub.io/docs/introduction-to-dealhub-apis
- group: auth
  href: https://artifacts.apis.io/dealhub/authentication/dealhub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dealhub-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://dealhub.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://dealhub.io/pricing/
- group: commercial
  href: https://artifacts.apis.io/dealhub/plans/dealhub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dealhub-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dealhub/rate-limits/dealhub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dealhub-rate-limits.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dealhub.io/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dealhub.io/enterprise-subscription-agreement-msa/
- group: auth
  title: ''
  type: Trust
  url: https://trust.dealhub.io/
- group: auth
  title: ''
  type: Compliance
  url: https://dealhub.io/security/
- group: auth
  title: ''
  type: Security
  url: https://dealhub.io/security/
- group: auth
  href: https://artifacts.apis.io/dealhub/security/dealhub-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dealhub-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dealhub/security/dealhub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dealhub-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://support.dealhub.io/support/home/
- group: start
  title: ''
  type: Login
  url: https://login.dealhub.io/
- group: design
  href: https://artifacts.apis.io/dealhub/asyncapi/dealhub-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dealhub-webhooks.yml
- group: design
  href: https://artifacts.apis.io/dealhub/errors/dealhub-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dealhub-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dealhub/lifecycle/dealhub-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dealhub-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dealhub/conventions/dealhub-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dealhub-conventions.yml
- group: design
  href: https://artifacts.apis.io/dealhub/data-model/dealhub-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dealhub-data-model.yml
- group: design
  href: https://artifacts.apis.io/dealhub/conformance/dealhub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dealhub-conformance.yml
- group: build
  href: https://artifacts.apis.io/dealhub/packages/dealhub-packages.yml
  title: ''
  type: Packages
  url: packages/dealhub-packages.yml
- group: agent
  href: https://artifacts.apis.io/dealhub/mcp/dealhub-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dealhub-mcp.yml
- group: build
  href: https://artifacts.apis.io/dealhub/mcp/dealhub-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/dealhub-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dealhub/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/dealhub/llms/dealhub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dealhub-llms.txt
- group: commercial
  href: https://artifacts.apis.io/dealhub/terms/dealhub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dealhub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dealhub/privacy/dealhub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dealhub-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dealhub/compliance/dealhub-compliance.yml
  title: ''
  type: Attestations
  url: compliance/dealhub-compliance.yml
- group: other
  href: https://artifacts.apis.io/dealhub/eligibility/dealhub-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dealhub-eligibility.yml
created: '2026-08-12'
description: 'DealHub is an agentic quote-to-revenue platform that unifies CPQ (Configure, Price, Quote), CLM (contract lifecycle management), DealRoom digital sales rooms, subscription management, usage-based billing and revenue recognition. The platform is governed by the customer''s CRM — with native connectors for Salesforce, HubSpot and Microsoft Dynamics — and centers the quoting experience on a guided-selling Playbook that generates products, calculates pricing and applies discount and approval workflows automatically. DealHub publishes a public developer portal at developers.dealhub.io covering eleven OpenAPI 3.0.3 contracts: Quote, Headless Quote, Actions, CRM, CRM Import, User, Partner, Pricing and Version APIs on api.dealhub.io, the Subskribe billing and revenue API acquired with Subskribe on api.app.subskribe.com, plus two inbound callback contracts (External Query and Callouts) that customers implement so DealHub can pull real-time data and pricing from an external system during
  quote generation.'
finops:
- has_sources: true
  method: derived
  name: DealHub Finops
  primary_unit: ''
  service_category: ''
  slug: dealhub-finops
  template: true
image: https://cms.dealhub.io/wp-content/uploads/2026/02/HP-Thumbnail-1.png
layout: provider
mcp_servers:
- description: Remote MCP server at developers.dealhub.io over HTTP.
  name: DealHub MCP Server
  slug: dealhub-developer-docs
modified: '2026-08-12'
name: DealHub
nav: Providers
network: true
overview: 'DealHub publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 62 APIs, including CRM Import API, Account API, Accounting API, and 59 more. Tagged areas include Company, CPQ, Quote-to-Cash, Contract Lifecycle Management, and Subscription Management.


  The DealHub catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  DealHub''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, pricing, support, and 39 more developer resources.'
plans:
- name: DealHub Plans Pricing
  plan_count: 2
  slug: dealhub-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: DealHub Rate Limits
  slug: dealhub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: DealHub API Rules
  rule_count: 50
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 16
  slug: dealhub-rules
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 50.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.02
  coverage:
    artifact_dirs: 37
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 53.1
    developer_ergonomics: 50.6
    discoverability: 80.0
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.0
  provenance:
    conformance: derived
    contracts:
      callable: 98.4
      derived: 0
      marker_coverage: 0.0
      total: 62
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/dealhub/dealhub-2026-08-17T080848.png
security:
- kind: authentication
  name: DealHub Authentication
  slug: dealhub-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: DealHub Domain Security
  slug: dealhub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: DealHub Vulnerability Disclosure
  slug: dealhub-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: DealHub Trust Center
  slug: dealhub-trust-center
  summary_line: ISO 42001, ISO 27701, ISO 27001, ISO 22301, SOC 1 Type II, SOC 2 Type II, CSA STAR Level 1, CSA STAR for AI Level 1
skill_count: 3
skills:
- name: Hand a CRM user into DealHub and import CRM accounts
  slug: dealhub-crm-handoff-and-import
  url: https://artifacts.apis.io/dealhub/skills/dealhub-crm-handoff-and-import.md
- name: Generate and publish a DealHub quote headlessly
  slug: dealhub-headless-quote-generation
  url: https://artifacts.apis.io/dealhub/skills/dealhub-headless-quote-generation.md
- name: Manage DealHub Versions and the product catalog
  slug: dealhub-version-and-catalog-management
  url: https://artifacts.apis.io/dealhub/skills/dealhub-version-and-catalog-management.md
slug: dealhub
tags:
- Company
- CPQ
- Quote-to-Cash
- Contract Lifecycle Management
- Subscription Management
- Billing
- Revenue Operations
- Sales
- Pricing
- Usage-Based Billing
- Revenue Recognition
- Sales Enablement
website: https://dealhub.io/
---
