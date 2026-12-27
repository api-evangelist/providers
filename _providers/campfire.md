---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 235
  human_in_the_loop: 2
  name: Campfire Agentic Access
  operation_count: 368
  slug: campfire-agentic-access
  summary_line: 368 operations · 235 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.meetcampfire.com
  baseurl_source: declared
  description: Operations related to billing and the AP subledger.
  name: Campfire Accounts Payable API
  phrasing_intents:
  - id: coa_api_v1_bill_retrieve
    intent: List accounting bills
    question: Which bills are still unpaid in my accounting system?
  - id: coa_api_v1_bill_create
    intent: Create an accounting bill
    question: How do I record a new vendor bill with line items?
  - id: list_bill_drafts
    intent: List bills I haven't finalized
    question: Which bills still exist as drafts before I approve them?
  - id: create_bill_draft
    intent: Upload a bill draft from a file
    question: How do I upload a scanned receipt as a bill draft?
  - id: get_bill_draft
    intent: Retrieve a bill draft
    question: What vendor and amount does a particular bill draft show?
  - id: update_bill_draft
    intent: Replace a bill draft completely
    question: Can I overwrite a draft bill with a vendor, date and amounts I just extracted?
  - id: partial_update_bill_draft
    intent: Correct one field on a bill draft
    question: Can I fix just the due date on a draft bill?
  - id: abandon_bill_draft
    intent: Delete a bill draft
    question: How do I throw away a bill draft I no longer need?
  phrasing_ops: 39
  slug: campfire-accounts-payable-api
- baseURL: https://api.meetcampfire.com
  baseurl_source: declared
  description: Operations related to invoicing and the AR subledger
  name: Campfire Accounts Receivable API
  phrasing_intents:
  - id: coa_api_v1_credit_memo_list
    intent: List credit memos
    question: Which credit memos have been issued to a client?
  - id: coa_api_v1_credit_memo_create
    intent: Create a credit memo
    question: How do I issue a credit memo for a customer?
  - id: coa_api_v1_credit_memo_mark_used_create
    intent: Apply a transaction to a credit memo
    question: How do I apply an existing transaction to a credit memo?
  - id: coa_api_v1_credit_memo_payment_void_create
    intent: Undo a payment on a credit memo
    question: Can I reverse a payment that was marked on a credit memo?
  - id: coa_api_v1_credit_memo_payment_void_destroy
    intent: Delete a credit memo payment
    question: How do I remove a payment application from a credit memo?
  - id: coa_api_v1_credit_memo_reopen_create
    intent: Reopen a voided credit memo
    question: How do I undo a voided credit memo?
  - id: coa_api_v1_credit_memo_void_create
    intent: Void a credit memo
    question: How do I void an issued credit memo?
  - id: coa_api_v1_credit_memo_retrieve
    intent: Retrieve a credit memo
    question: What are the line items and payments on a credit memo?
  phrasing_ops: 41
  slug: campfire-accounts-receivable-api
- baseURL: https://api.meetcampfire.com
  baseurl_source: declared
  description: The Bank Reconciliation API from Campfire — 6 operation(s) for bank reconciliation.
  name: Campfire Bank Reconciliation API
  phrasing_intents:
  - id: coa_api_v2_reconciliation_list
    intent: List bank reconciliation reports
    question: Which bank reconciliation reports exist for a given account?
  - id: coa_api_v2_reconciliation_create
    intent: Create a bank reconciliation report
    question: How do I reconcile a bank statement with my general ledger?
  - id: coa_api_v2_reconciliation_retrieve
    intent: Get a bank reconciliation report
    question: What are the totals and status of a specific reconciliation report?
  - id: coa_api_v2_reconciliation_update
    intent: Replace a bank reconciliation report
    question: How do I overwrite a reconciliation report with new totals?
  - id: coa_api_v2_reconciliation_partial_update
    intent: Partially update a reconciliation report
    question: Can I change just the status of a reconciliation report?
  - id: coa_api_v2_reconciliation_destroy
    intent: Delete a bank reconciliation report
    question: How do I delete a reconciliation report?
  - id: coa_api_v2_reconciliation_bulk_match_transactions_create
    intent: Match many GL transactions to statement lines
    question: Can I match several general ledger transactions to statement lines in one request?
  - id: coa_api_v2_reconciliation_source_transactions_list
    intent: List GL transactions for a reconciliation
    question: Which general ledger transactions are available for a reconciliation?
  phrasing_ops: 10
  slug: campfire-bank-reconciliation-api
- baseURL: https://api.meetcampfire.com
  baseurl_source: declared
  description: Operations related to accounts, transactions, and other bank-related data.
  name: Campfire Cash Management API
  phrasing_intents:
  - id: list_accounts
    intent: List bank accounts
    question: Which bank accounts does Campfire hold?
  - id: create_account
    intent: Create a bank account
    question: How do I add a new bank account for a customer?
  - id: ca_api_account_retrieve
    intent: Get a bank account
    question: What type and status is a particular bank account?
  - id: ca_api_account_update
    intent: Replace a bank account
    question: How do I overwrite a bank account's full record?
  - id: ca_api_account_partial_update
    intent: Change fields on a bank account
    question: Can I rename a bank account without resending the whole record?
  - id: ca_api_account_destroy
    intent: Delete a bank account
    question: How do I delete a bank account?
  - id: ca_api_bank_feed_create
    intent: Ingest bank feed data
    question: How do I import a bank statement into Campfire?
  - id: list_bank_transactions
    intent: List bank transactions
    question: What transactions have been posted to my bank accounts?
  phrasing_ops: 13
  slug: campfire-cash-management-api
- baseURL: https://api.meetcampfire.com
  baseurl_source: declared
  description: The coa API from Campfire — 1 operation(s) for coa.
  name: Campfire Coa API
  phrasing_intents:
  - id: coa_api_entity_attachment_create
    intent: Upload an invoice email attachment to an entity
    question: How do I attach an invoice email to an entity?
  phrasing_ops: 1
  slug: campfire-coa-api
- baseURL: https://api.meetcampfire.com
  baseurl_source: declared
  description: The Company Objects API from Campfire — 21 operation(s) for company objects.
  name: Campfire Company Objects API
  phrasing_intents:
  - id: ca_api_v1_custom_fields_list
    intent: List custom fields for an app and model
    question: What custom fields exist on a given app and model?
  - id: ca_api_v1_custom_fields_create
    intent: Create a custom field
    question: How do I add a custom field to an app and model?
  - id: ca_api_v1_custom_fields_retrieve
    intent: Get a custom field
    question: What type and label does a custom field have?
  - id: ca_api_v1_custom_fields_update
    intent: Replace a custom field
    question: How do I fully replace a custom field's type and label?
  - id: ca_api_v1_custom_fields_partial_update
    intent: Edit part of a custom field
    question: Can I rename a custom field after it has been created?
  - id: ca_api_v1_custom_fields_destroy
    intent: Delete a custom field
    question: How do I delete a custom field I created?
  - id: coa_api_account_list
    intent: List chart of accounts
    question: What chart of accounts does my company have?
  - id: coa_api_account_create
    intent: Create a chart of accounts entry
    question: How do I add a new chart of accounts entry?
  phrasing_ops: 59
  slug: campfire-company-objects-api
- baseURL: https://api.meetcampfire.com
  baseurl_source: declared
  description: Operations related to core accounting data, such as the chart of accounts, entity management, and the general ledger.
  name: Campfire Core Accounting API
  phrasing_intents:
  - id: coa_api_budgets_list
    intent: List accounting budgets
    question: Can I list only the budgets deleted in the last quarter?
  - id: coa_api_budgets_create
    intent: Create a budget
    question: How do I create a new budget for a customer?
  - id: coa_api_budgets_accounts_list
    intent: List accounts in a budget
    question: What accounts are in a given budget?
  - id: coa_api_budgets_accounts_create
    intent: Add an account to a budget
    question: How do I add a department account to a budget?
  - id: coa_api_budgets_accounts_retrieve
    intent: Get one budget account
    question: How do I look up a single account in a budget?
  - id: coa_api_budgets_accounts_update
    intent: Replace a budget account
    question: How do I overwrite an existing budget account's amount?
  - id: coa_api_budgets_accounts_partial_update
    intent: Change some fields of a budget account
    question: Can I change just the amount on a budget account?
  - id: coa_api_budgets_accounts_destroy
    intent: Delete a budget account
    question: How do I delete an account from a budget?
  phrasing_ops: 73
  slug: campfire-core-accounting-api
- baseURL: https://api.meetcampfire.com
  baseurl_source: declared
  description: The Custom Fields API from Campfire — 1 operation(s) for custom fields.
  name: Campfire Custom Fields API
  phrasing_intents:
  - id: ca_api_v1_custom_fields_reorder_create
    intent: Reorder custom fields
    question: How do I change the display order of my custom fields?
  phrasing_ops: 1
  slug: campfire-custom-fields-api
- baseURL: https://api.meetcampfire.com
  baseurl_source: declared
  description: Operations related to financial statement generation and data aggregation.
  name: Campfire Financial Statements API
  phrasing_intents:
  - id: ca_api_balance_sheet_comparative_retrieve
    intent: Compare budget vs actual balance sheets
    question: How do I compare budgeted vs actual balance sheet totals?
  - id: ca_api_cash_basis_retrieve
    intent: Get cash-basis income statement
    question: How do I get a cash-basis income statement for a date range?
  - id: ca_api_cash_basis_operating_statement_retrieve
    intent: Get cash-basis operating statement
    question: How do I see operating performance on a cash basis?
  - id: ca_api_cash_operating_statement_transactions_retrieve
    intent: List cash operating transactions
    question: Which transactions make up the cash operating statement?
  - id: ca_api_get_balance_sheet_retrieve
    intent: Get ending balance sheet balances
    question: What are the ending account balances for each period?
  - id: ca_api_get_cash_flow_retrieve
    intent: Get cash flow statement
    question: How much cash did we generate this period?
  - id: ca_api_get_cash_flow_activity_retrieve
    intent: Get cash flow activity
    question: What transactions drove our cash flow?
  - id: ca_api_get_cash_flow_v2_retrieve
    intent: Get the sectioned cash flow statement
    question: How much cash did my business generate from operating activities this month?
  phrasing_ops: 12
  slug: campfire-financial-statements-api
- baseURL: https://api.meetcampfire.com
  baseurl_source: declared
  description: The Integrations API from Campfire — 3 operation(s) for integrations.
  name: Campfire Integrations API
  phrasing_intents:
  - id: integrations_api_v1_webhook_list
    intent: List webhooks
    question: Which webhooks are registered for my account?
  - id: integrations_api_v1_webhook_create
    intent: Create a webhook
    question: How do I register a new webhook URL for my account?
  - id: integrations_api_v1_webhook_retrieve
    intent: Get a webhook
    question: What URL and token does a specific webhook have?
  - id: integrations_api_v1_webhook_update
    intent: Replace a webhook
    question: How do I overwrite a webhook's URL and token in full?
  - id: integrations_api_v1_webhook_partial_update
    intent: Update a webhook's URL or topics
    question: Can I change just a webhook's URL without resending everything?
  - id: integrations_api_v1_webhook_destroy
    intent: Delete a webhook
    question: How do I remove a webhook I no longer need?
  - id: integrations_api_v1_webhook_events_list
    intent: List events sent to a webhook
    question: Which events has a webhook received?
  phrasing_ops: 7
  slug: campfire-integrations-api
- baseURL: https://api.meetcampfire.com
  baseurl_source: declared
  description: Operations related to revenue recognition, contract management, and contract data aggregation.
  name: Campfire Revenue Recognition API
  phrasing_intents:
  - id: list_contracts
    intent: List revenue recognition contracts
    question: Which contracts are in revenue recognition, active or deleted?
  - id: create_contract
    intent: Create a revenue recognition contract
    question: How do I create a contract that auto-renews?
  - id: list_contract_bundles
    intent: List bundles within a contract
    question: What bundles are in a given contract?
  - id: create_contract_bundle
    intent: Add a bundle to a contract
    question: How do I add a usage bundle to a contract?
  - id: rr_api_v1_contracts_bundles_retrieve
    intent: Get a contract bundle
    question: What are the lines and dates of a contract bundle?
  - id: rr_api_v1_contracts_bundles_update
    intent: Replace a contract bundle
    question: How do I overwrite a contract bundle's lines and dates?
  - id: rr_api_v1_contracts_bundles_partial_update
    intent: Change some fields of a contract bundle
    question: Can I rename a contract bundle without touching its lines?
  - id: rr_api_v1_contracts_bundles_destroy
    intent: Delete a contract bundle
    question: How do I delete a bundle from a contract?
  phrasing_ops: 86
  slug: campfire-revenue-recognition-api
- baseURL: https://api.meetcampfire.com
  baseurl_source: declared
  description: Operations related to system and accounting settings configuration.
  name: Campfire Settings API
  phrasing_intents:
  - id: ca_api_file_list
    intent: List files
    question: Which files have been uploaded to Campfire?
  - id: ca_api_file_retrieve
    intent: Get a file
    question: What are the details of a file?
  - id: ca_api_file_update
    intent: Replace a file record
    question: How do I overwrite a file record with a new URL?
  - id: ca_api_file_partial_update
    intent: Patch a file
    question: Can I change just a file's name?
  - id: ca_api_file_destroy
    intent: Delete a file
    question: How do I delete a file?
  - id: get_file_temp_download_url
    intent: Get a temporary download URL for a file
    question: How do I download a file without exposing its S3 path?
  - id: ca_api_file_upload_create
    intent: Upload a file
    question: How do I upload a file to Campfire?
  - id: ca_api_user_currency_list
    intent: List customer currencies
    question: What currencies are set up for my customer?
  phrasing_ops: 26
  slug: campfire-settings-api
artifact_total: 88
asyncapis:
- description: ''
  name: Campfire Webhooks
  slug: campfire-webhooks
collections:
- collection_type: open
  name: Campfire Developer APIs Accounts Payable API
  slug: open-campfire-accounts-payable-api
- collection_type: open
  name: Campfire Developer APIs Accounts Payable Accounts Receivable API
  slug: open-campfire-accounts-receivable-api
- collection_type: open
  name: Campfire Developer APIs Accounts Payable Bank Reconciliation API
  slug: open-campfire-bank-reconciliation-api
- collection_type: open
  name: Campfire Developer APIs Accounts Payable Cash Management API
  slug: open-campfire-cash-management-api
- collection_type: open
  name: Campfire Developer APIs Accounts Payable coa API
  slug: open-campfire-coa-api
- collection_type: open
  name: Campfire Developer APIs Accounts Payable Company Objects API
  slug: open-campfire-company-objects-api
- collection_type: open
  name: Campfire Developer APIs Accounts Payable Core Accounting API
  slug: open-campfire-core-accounting-api
- collection_type: open
  name: Campfire Developer APIs Accounts Payable Custom Fields API
  slug: open-campfire-custom-fields-api
- collection_type: open
  name: Campfire Developer APIs Accounts Payable Financial Statements API
  slug: open-campfire-financial-statements-api
- collection_type: open
  name: Campfire Developer APIs Accounts Payable Integrations API
  slug: open-campfire-integrations-api
- collection_type: open
  name: Campfire Developer APIs Accounts Payable Revenue Recognition API
  slug: open-campfire-revenue-recognition-api
- collection_type: open
  name: Campfire Developer APIs Accounts Payable Settings API
  slug: open-campfire-settings-api
common:
- group: build
  href: https://artifacts.apis.io/campfire/mcp/campfire-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/campfire-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/campfire/rules/campfire-rules.yml
  title: ''
  type: Spectral
  url: rules/campfire-rules.yml
- group: design
  href: https://artifacts.apis.io/campfire/json-ld/campfire-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/campfire-context.jsonld
- group: design
  href: https://artifacts.apis.io/campfire/vocabulary/campfire-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/campfire-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/campfire/a2a/campfire-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/campfire-a2a.yml
- group: other
  href: https://artifacts.apis.io/campfire/hosts/campfire-hosts.yml
  title: ''
  type: Hosts
  url: hosts/campfire-hosts.yml
- group: build
  href: https://artifacts.apis.io/campfire/integrations/campfire-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/campfire-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/campfire/vendors/campfire-vendors.yml
  title: ''
  type: Vendors
  url: vendors/campfire-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.campfire.ai/
- group: company
  title: ''
  type: BlogRSS
  url: https://campfire.ai/rss.xml
- group: other
  href: https://artifacts.apis.io/campfire/capabilities/campfire-capability-edges.yml
  title: Campfire Business Capability Map
  type: CapabilityMap
  url: capabilities/campfire-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.campfire.ai/
- group: other
  href: https://artifacts.apis.io/campfire/overlays/campfire-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/campfire-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/campfire/security/campfire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/campfire-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/campfire/agentic-access/campfire-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/campfire-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/campfire/authentication/campfire-authentication.yml
  title: ''
  type: Authentication
  url: authentication/campfire-authentication.yml
- group: auth
  href: https://artifacts.apis.io/campfire/scopes/campfire-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/campfire-scopes.yml
- group: agent
  href: https://artifacts.apis.io/campfire/mcp/campfire-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/campfire-mcp.yml
- group: agent
  href: https://artifacts.apis.io/campfire/well-known/campfire-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/campfire-well-known.yml
- group: design
  href: https://artifacts.apis.io/campfire/conformance/campfire-conformance.yml
  title: ''
  type: Conformance
  url: conformance/campfire-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://campfire.ai/blog/announcing-soc-2-type-2-compliance-at-campfire
- group: design
  href: https://artifacts.apis.io/campfire/errors/campfire-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/campfire-problem-types.yml
- group: design
  href: https://artifacts.apis.io/campfire/lifecycle/campfire-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/campfire-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/campfire/conventions/campfire-conventions.yml
  title: ''
  type: Conventions
  url: conventions/campfire-conventions.yml
- group: design
  href: https://artifacts.apis.io/campfire/conventions/campfire-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/campfire-conventions.yml
- group: design
  href: https://artifacts.apis.io/campfire/data-model/campfire-data-model.yml
  title: ''
  type: DataModel
  url: data-model/campfire-data-model.yml
- group: design
  href: https://artifacts.apis.io/campfire/asyncapi/campfire-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/campfire-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/campfire/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/campfire/llms/campfire-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/campfire-llms.txt
- group: operate
  href: https://artifacts.apis.io/campfire/changelog/campfire-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/campfire-changelog.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.campfire.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.campfire.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.campfire.ai/api-reference/cash-management/list-bank-accounts
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.campfire.ai/quickstart
- group: operate
  title: ''
  type: Support
  url: mailto:support@meetcampfire.com
- group: company
  title: ''
  type: Blog
  url: https://campfire.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://campfire.ai/changelog
- group: start
  title: ''
  type: Login
  url: https://app.meetcampfire.com
- group: start
  title: ''
  type: SignUp
  url: https://campfire.ai/demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://campfire.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://campfire.ai/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/campfire/terms/campfire-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/campfire-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/campfire/privacy/campfire-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/campfire-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/campfire/compliance/campfire-compliance.yml
  title: ''
  type: Attestations
  url: compliance/campfire-compliance.yml
- group: other
  href: https://artifacts.apis.io/campfire/eligibility/campfire-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/campfire-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/campfire/ai-preferences/campfire-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/campfire-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/campfire/data-license/campfire-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/campfire-data-license.yml
coverage:
  checked: '2026-12-12'
  detail: Docs at https://docs.campfire.ai are a JavaScript‑rendered SPA, providing no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.campfire.ai
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: Campfire is an AI-native ERP built for high-growth startups and mid-market finance teams outgrowing QuickBooks or Xero, or replacing NetSuite and Sage Intacct. It automates core accounting work — general ledger, bank reconciliation, accounts payable and receivable, revenue recognition, close management, and financial reporting — with an AI assistant (Ember). Campfire ships developer-first REST APIs (188 paths / 362 operations across Cash Management, Core Accounting, Accounts Payable/Receivable, Revenue Recognition, Financial Statements, and Integrations), an official hosted Model Context Protocol (MCP) server, and outbound webhooks. Founded 2023; backed by Accel, Ribbit Capital, Foundation Capital, Capital49, and Y Combinator.
image: https://cdn.sanity.io/images/zu7n19wi/production/97e3241f607c6a5bfab50ffb0bcdb75b63fd5071-9781x5136.png?rect=0,13,9781,5111&w=1200&h=627&fit=crop&auto=format
json_schemas:
- name: AccountingBillPayment
  property_count: 18
  slug: campfire-accounting-bill-payment
- name: AccountingBill
  property_count: 60
  slug: campfire-accounting-bill
- name: AccountingCreditMemo
  property_count: 50
  slug: campfire-accounting-credit-memo
- name: AccountingDebitMemo
  property_count: 41
  slug: campfire-accounting-debit-memo
- name: AccountingInvoice
  property_count: 112
  slug: campfire-accounting-invoice
- name: BankAccount
  property_count: 34
  slug: campfire-bank-account
- name: BankFeed
  property_count: 4
  slug: campfire-bank-feed
- name: BankTransaction
  property_count: 33
  slug: campfire-bank-transaction
- name: BillDraftRead
  property_count: 25
  slug: campfire-bill-draft-read
- name: BulkMatchTransactionRequest
  property_count: 1
  slug: campfire-bulk-match-transaction-request
- name: ChartAccount
  property_count: 37
  slug: campfire-chart-account
- name: ChartAccountSettings
  property_count: 62
  slug: campfire-chart-account-settings
- name: ChartEntity
  property_count: 51
  slug: campfire-chart-entity
- name: ChartTransaction
  property_count: 92
  slug: campfire-chart-transaction
- name: ConfirmTransactionSelectionRequest
  property_count: 2
  slug: campfire-confirm-transaction-selection-request
- name: ContractCustomer
  property_count: 82
  slug: campfire-contract-customer
- name: Contract
  property_count: 60
  slug: campfire-contract
- name: Department
  property_count: 13
  slug: campfire-department
- name: File
  property_count: 17
  slug: campfire-file
- name: FixedAssetClass
  property_count: 14
  slug: campfire-fixed-asset-class
- name: FixedAsset
  property_count: 54
  slug: campfire-fixed-asset
- name: JournalEntry
  property_count: 49
  slug: campfire-journal-entry
- name: PaginatedBankTransactionList
  property_count: 4
  slug: campfire-paginated-bank-transaction-list
- name: PaginatedReconciliationReportV2ListList
  property_count: 4
  slug: campfire-paginated-reconciliation-report-v2-list-list
- name: PaginatedReconciliationReportV2SourceTransactionListList
  property_count: 4
  slug: campfire-paginated-reconciliation-report-v2-source-transaction-list-list
- name: PatchedAccountingBill
  property_count: 60
  slug: campfire-patched-accounting-bill
- name: PatchedAccountingCreditMemo
  property_count: 50
  slug: campfire-patched-accounting-credit-memo
- name: PatchedAccountingDebitMemo
  property_count: 41
  slug: campfire-patched-accounting-debit-memo
- name: PatchedAccountingInvoice
  property_count: 112
  slug: campfire-patched-accounting-invoice
- name: PatchedBankAccount
  property_count: 34
  slug: campfire-patched-bank-account
- name: PatchedBankTransaction
  property_count: 33
  slug: campfire-patched-bank-transaction
- name: PatchedChartAccount
  property_count: 37
  slug: campfire-patched-chart-account
- name: PatchedChartAccountSettings
  property_count: 62
  slug: campfire-patched-chart-account-settings
- name: PatchedChartEntity
  property_count: 51
  slug: campfire-patched-chart-entity
- name: PatchedChartTransaction
  property_count: 92
  slug: campfire-patched-chart-transaction
- name: PatchedContractCustomer
  property_count: 82
  slug: campfire-patched-contract-customer
- name: PatchedContract
  property_count: 60
  slug: campfire-patched-contract
- name: PatchedFile
  property_count: 17
  slug: campfire-patched-file
- name: PatchedJournalEntry
  property_count: 49
  slug: campfire-patched-journal-entry
- name: PatchedProduct
  property_count: 44
  slug: campfire-patched-product
- name: PatchedReconciliationReportV2
  property_count: 61
  slug: campfire-patched-reconciliation-report-v2
- name: PatchedRevenueTransaction
  property_count: 84
  slug: campfire-patched-revenue-transaction
- name: PatchedVendor
  property_count: 67
  slug: campfire-patched-vendor
- name: PatchedWebhook
  property_count: 9
  slug: campfire-patched-webhook
- name: Product
  property_count: 44
  slug: campfire-product
- name: ReconciliationReportV2
  property_count: 61
  slug: campfire-reconciliation-report-v2
- name: RevenueTransaction
  property_count: 84
  slug: campfire-revenue-transaction
- name: TrialBalanceResponse
  property_count: 5
  slug: campfire-trial-balance-response
- name: Vendor
  property_count: 67
  slug: campfire-vendor
- name: WebhookEvent
  property_count: 8
  slug: campfire-webhook-event
- name: Webhook
  property_count: 9
  slug: campfire-webhook
jsonld:
- class_count: 120
  name: Campfire Context
  property_count: 452
  slug: campfire-context
layout: provider
mcp_servers:
- description: 'Campfire exposes an official hosted (remote HTTP) MCP server that maps 12 tools directly onto its accounting, company-data, financial-reporting, and revenue/budget API endpoints, so AI tools (Cursor, '
  name: Campfire
  slug: campfire
modified: '2026-10-06'
name: Campfire
nav: Providers
network: true
overview: 'Campfire publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Accounts Payable API, Accounts Receivable API, Bank Reconciliation API, and 9 more. Tagged areas include Company, Accounting, ERP, Finance, and Revenue Recognition.


  The Campfire catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Campfire''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, support, engineering blog, and 40 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Campfire API Rules
  rule_count: 53
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 10
  slug: campfire-rules
scopes:
- name: Campfire Scopes
  scope_count: 3
  slug: campfire-scopes
  summary_line: 3 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 60.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.44
      facet: regulatory
      mean: 15.1
      score: 31.4
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 54.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.6
  coverage:
    artifact_dirs: 46
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 65.6
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 60.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/campfire/campfire-2026-07-25T204311.png
security:
- kind: authentication
  name: Campfire Authentication
  slug: campfire-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Campfire Domain Security
  slug: campfire-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: invoice-a-customer-and-collect-payment
  slug: campfire-invoice-and-collect
  url: https://artifacts.apis.io/campfire/skills/campfire-invoice-and-collect.md
- name: post-a-journal-entry
  slug: campfire-post-journal-entry
  url: https://artifacts.apis.io/campfire/skills/campfire-post-journal-entry.md
- name: pull-financial-statements
  slug: campfire-pull-financial-statements
  url: https://artifacts.apis.io/campfire/skills/campfire-pull-financial-statements.md
- name: record-and-pay-an-accounts-payable-bill
  slug: campfire-record-and-pay-bill
  url: https://artifacts.apis.io/campfire/skills/campfire-record-and-pay-bill.md
- name: subscribe-to-webhooks
  slug: campfire-subscribe-to-webhooks
  url: https://artifacts.apis.io/campfire/skills/campfire-subscribe-to-webhooks.md
slug: campfire
tags:
- Company
- Accounting
- ERP
- Finance
- Revenue Recognition
- Accounts Payable
- Accounts Receivable
- Artificial Intelligence
website: https://www.campfire.ai/
---
