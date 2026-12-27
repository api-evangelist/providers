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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 0
  name: Atlar Agentic Access
  operation_count: 106
  slug: atlar-agentic-access
  summary_line: 106 operations · 44 acting
api_count: 2
apis:
- baseURL: https://api.atlar.com
  baseurl_source: declared
  description: Accounts are financial accounts held by your organization.
  name: Atlar Accounts API
  phrasing_intents:
  - id: getFinancialDataV2Accounts
    intent: List bank accounts
    question: What bank accounts are connected to my Atlar organization?
  - id: getFinancialDataV2AccountsById
    intent: Get a bank account
    question: How do I look up the details of one specific bank account?
  - id: patchFinancialDataV2AccountsById
    intent: Update a bank account
    question: Can I change the settings or alias on an existing bank account?
  - id: getFinancialDataV2AccountsByIdBalances
    intent: List an account's balances
    question: What is the current balance on one of my bank accounts?
  - id: getFinancialDataV2betaAccountsByIdEndOfDaySummaries
    intent: List end-of-day summaries
    question: Where can I see a per-booked-date end-of-day summary for an account?
  phrasing_ops: 5
  slug: atlar-accounts-api
- baseURL: https://api.atlar.com
  baseurl_source: declared
  description: Audit logs for IAM-related user events, such as login, logout, and password reset.
  name: Atlar Audit logs API
  phrasing_intents:
  - id: getIamV2betaAuditLogEntries
    intent: List audit log entries
    question: Who did what in my Atlar organization, according to the audit log?
  phrasing_ops: 1
  slug: atlar-audit-logs-api
- baseURL: https://api.atlar.com
  baseurl_source: declared
  description: Connections represent your technical connections set up by Atlar to your third-party providers such as banks, PSPs, and ERPs.
  name: Atlar Connections API
  phrasing_intents:
  - id: getConnectivityV2betaConnections
    intent: List bank connections
    question: Which bank connections are set up for my organization?
  - id: getConnectivityV2betaConnectionsByCidReports
    intent: List a connection's reports
    question: What reports has a bank connection delivered in a given period?
  - id: postConnectivityV2betaConnectionsByCidReports
    intent: Upload a bank report manually
    question: How do I manually upload a camt.053 or MT940 file instead of automating a connection?
  - id: getConnectivityV2betaConnectionsByCidReportsByIdBankStatements
    intent: List bank statements in a report
    question: Which bank statements are contained in a particular connection report?
  - id: getConnectivityV2betaConnectionsByCidReportsByIdContent
    intent: Download a connection report's content
    question: How do I download the raw content of a whole connection report?
  - id: getConnectivityV2betaConnectionsByCidReportsByRidBankStatementsByIdContent
    intent: Download a single bank statement
    question: Can I download just one bank statement from a report rather than the whole file?
  phrasing_ops: 6
  slug: atlar-connections-api
- baseURL: https://api.atlar.com
  baseurl_source: declared
  description: Counterparties are entities that the account holder has a relationship with.
  name: Atlar Counterparties API
  phrasing_intents:
  - id: postPaymentsV2Counterparties
    intent: Create a counterparty
    question: How do I add a new supplier or customer to pay or collect from?
  - id: getPaymentsV2Counterparties
    intent: List counterparties
    question: Which counterparties do I have saved for payments?
  - id: getPaymentsV2CounterpartiesById
    intent: Get a counterparty
    question: How can I see the full record of one counterparty?
  - id: patchPaymentsV2CounterpartiesById
    intent: Update a counterparty
    question: How do I change the address or name on an existing counterparty?
  - id: deletePaymentsV2CounterpartiesById
    intent: Delete a counterparty
    question: Can I remove a counterparty I no longer pay?
  - id: getPaymentsV2CounterpartiesByIdEvents
    intent: List a counterparty's events
    question: What changes have happened to a counterparty over time?
  phrasing_ops: 6
  slug: atlar-counterparties-api
- baseURL: https://api.atlar.com
  baseurl_source: declared
  description: Credit transfers are payments initiated by a debtor to transfer funds to a creditor's account.
  name: Atlar Credit Transfers API
  phrasing_intents:
  - id: postPaymentsV2CreditTransfers
    intent: Send a credit transfer
    question: How do I pay a supplier from one of my bank accounts?
  - id: getPaymentsV2CreditTransfers
    intent: List outgoing credit transfers
    question: Which outgoing payments have I sent recently?
  - id: getPaymentsV2CreditTransfersById
    intent: Get a credit transfer
    question: What's the current status of a specific outgoing payment?
  - id: patchPaymentsV2CreditTransfersById
    intent: Update a credit transfer
    question: Can I move the execution date of a payment that hasn't been submitted yet?
  - id: getPaymentsV2CreditTransfersByIdEvents
    intent: List a credit transfer's events
    question: What happened to an outgoing payment step by step?
  - id: postPaymentsV2CreditTransfers{id}:approve
    intent: Approve a credit transfer
    question: How do I approve a single outgoing payment waiting on me?
  - id: postPaymentsV2CreditTransfers{id}:reject
    intent: Reject a credit transfer
    question: Can I reject an individual outgoing payment and give a reason?
  - id: postPaymentsV2betaCreditTransferBatches
    intent: Create a credit transfer batch
    question: How do I upload a CSV or JSON file of many supplier payments at once?
  phrasing_ops: 13
  slug: atlar-credit-transfers-api
- baseURL: https://api.atlar.com
  baseurl_source: declared
  description: Direct debits are payments initiated by a creditor to collect funds from a debtor's account.
  name: Atlar Direct Debits API
  phrasing_intents:
  - id: postPaymentsV2DirectDebits
    intent: Collect a direct debit
    question: How do I pull money from a customer's account by direct debit?
  - id: getPaymentsV2DirectDebits
    intent: List direct debits
    question: Which direct debit collections have I made?
  - id: getPaymentsV2DirectDebitsById
    intent: Get a direct debit
    question: What's the status of one direct debit collection?
  - id: getPaymentsV2DirectDebitsByIdEvents
    intent: List a direct debit's events
    question: What has happened to a direct debit since it was created?
  - id: postPaymentsV2DirectDebits{id}:approve
    intent: Approve a direct debit
    question: How do I approve a single direct debit awaiting sign-off?
  - id: postPaymentsV2DirectDebits{id}:reject
    intent: Reject a direct debit
    question: Can I reject one pending direct debit collection?
  - id: postPaymentsV2betaDirectDebitBatches
    intent: Create a direct debit batch
    question: How do I submit many direct debit collections in one file?
  - id: getPaymentsV2betaDirectDebitBatches
    intent: List direct debit batches
    question: Which direct debit batches have been created?
  phrasing_ops: 12
  slug: atlar-direct-debits-api
- baseURL: https://api.atlar.com
  baseurl_source: declared
  description: Documents represent accounting transactions from your ERP system. Such as invoices, payments, credit memos, and journal entries.
  name: Atlar Documents API
  phrasing_intents:
  - id: postAccountingV2betaDocuments
    intent: Create an accounting document
    question: How do I push an invoice or bill into Atlar for reconciliation?
  - id: getAccountingV2betaDocuments
    intent: List accounting documents
    question: Which invoices and accounting documents are in Atlar?
  - id: getAccountingV2betaDocumentsById
    intent: Get an accounting document
    question: How can I view a single invoice record?
  - id: patchAccountingV2betaDocumentsById
    intent: Update an accounting document
    question: Can I change the remaining amount on an existing invoice?
  - id: deleteAccountingV2betaDocumentsById
    intent: Delete an accounting document
    question: Can I remove an accounting document that was created by mistake?
  - id: getAccountingV2betaDocuments:batch
    intent: Get several documents at once
    question: Can I fetch many accounting documents in one request?
  phrasing_ops: 6
  slug: atlar-documents-api
- baseURL: https://api.atlar.com
  baseurl_source: declared
  description: Entities are legal entities, e.g. companies.
  name: Atlar Entities API
  phrasing_intents:
  - id: postFinancialDataV2Entities
    intent: Create a legal entity
    question: How do I add a new subsidiary to Atlar?
  - id: getFinancialDataV2Entities
    intent: List legal entities
    question: Which legal entities exist in my organization?
  - id: getFinancialDataV2EntitiesById
    intent: Get a legal entity
    question: What details are stored for one legal entity?
  - id: deleteFinancialDataV2EntitiesById
    intent: Delete a legal entity
    question: Can I delete an entity that still has accounts?
  - id: patchFinancialDataV2EntitiesById
    intent: Update a legal entity
    question: How do I rename or re-address a legal entity?
  phrasing_ops: 5
  slug: atlar-entities-api
- baseURL: https://api.atlar.com
  baseurl_source: declared
  description: Webhooks are automated notifications sent to a specified URL in response to events or changes.
  name: Atlar Events (webhooks) API
  slug: atlar-events-webhooks-api
- baseURL: https://api.atlar.com
  baseurl_source: declared
  description: External accounts are financial accounts held by counterparties at financial institutions.
  name: Atlar External Accounts API
  phrasing_intents:
  - id: postPaymentsV2ExternalAccounts
    intent: Add a counterparty bank account
    question: How do I save a supplier's bank details?
  - id: getPaymentsV2ExternalAccounts
    intent: List external accounts
    question: Which counterparty bank accounts do I have on file?
  - id: getPaymentsV2ExternalAccountsById
    intent: Get an external account
    question: What bank details are stored on one external account?
  - id: patchPaymentsV2ExternalAccountsById
    intent: Update an external account
    question: Can I change the alias or routing on a counterparty account?
  - id: deletePaymentsV2ExternalAccountsById
    intent: Delete an external account
    question: Can I remove outdated bank details for a counterparty?
  phrasing_ops: 5
  slug: atlar-external-accounts-api
- baseURL: https://api.atlar.com
  baseurl_source: declared
  description: Forecasted transactions are transactions that are expected to occur in the future. They can be used to predict future cash flows.
  name: Atlar Forecasted Transactions API
  phrasing_intents:
  - id: postAnalyticsV2betaForecastedTransactions
    intent: Create a forecasted transaction
    question: How do I add an expected payment to my cash forecast?
  - id: getAnalyticsV2betaForecastedTransactions
    intent: List forecasted transactions
    question: What cash flows are forecast for my accounts?
  - id: getAnalyticsV2betaForecastedTransactionsById
    intent: Get a forecasted transaction
    question: How do I view one forecast entry?
  - id: deleteAnalyticsV2betaForecastedTransactionsById
    intent: Delete a forecasted transaction
    question: Can I remove a forecast that won't happen?
  - id: patchAnalyticsV2betaForecastedTransactionsById
    intent: Update a forecasted transaction
    question: Can I adjust the amount or date of an existing forecast?
  - id: getAnalyticsV2betaForecastedTransactionsByIdEvents
    intent: List a forecast's events
    question: What changes were made to a forecast over time?
  phrasing_ops: 6
  slug: atlar-forecasted-transactions-api
- baseURL: https://api.atlar.com
  baseurl_source: declared
  description: A GL account represents a general ledger account in your ERP system.
  name: Atlar GL Accounts API
  phrasing_intents:
  - id: postAccountingV2betaGlAccounts
    intent: Create a general ledger account
    question: How do I add a ledger account from my ERP?
  - id: getAccountingV2betaGlAccounts
    intent: List general ledger accounts
    question: Which GL accounts are in my chart of accounts?
  - id: getAccountingV2betaGlAccountsById
    intent: Get a general ledger account
    question: How can I see one ledger account's details?
  - id: patchAccountingV2betaGlAccountsById
    intent: Update a general ledger account
    question: Can I mark a ledger account inactive?
  phrasing_ops: 4
  slug: atlar-gl-accounts-api
- baseURL: https://api.atlar.com
  baseurl_source: declared
  description: A GL entity represents a legal entity in your ERP system. It can have a one-to-one relationship with an Atlar Entity.
  name: Atlar GL Entities API
  phrasing_intents:
  - id: postAccountingV2betaGlEntities
    intent: Create a GL entity
    question: How do I register an ERP subsidiary as a GL entity?
  - id: getAccountingV2betaGlEntities
    intent: List GL entities
    question: Which accounting-system entities are synced to Atlar?
  - id: getAccountingV2betaGlEntitiesById
    intent: Get a GL entity
    question: How do I view one GL entity?
  - id: patchAccountingV2betaGlEntitiesById
    intent: Update a GL entity
    question: Can I rename a GL entity?
  phrasing_ops: 4
  slug: atlar-gl-entities-api
- baseURL: https://api.atlar.com
  baseurl_source: declared
  description: Investments are financial assets held by your organization.
  name: Atlar Investments API
  phrasing_intents:
  - id: getFinancialDataV2betaPortfolios
    intent: List investment portfolios
    question: Which investment portfolios does my company hold?
  - id: getFinancialDataV2betaPortfoliosById
    intent: Get an investment portfolio
    question: How do I view a single portfolio?
  - id: getFinancialDataV2betaPortfoliosByIdHoldings
    intent: List a portfolio's holdings
    question: What holdings are in a given portfolio?
  - id: getFinancialDataV2betaPortfoliosByPidHoldingsByHidActivities
    intent: List holding activities
    question: What purchases, redemptions and dividends hit an investment holding?
  - id: getFinancialDataV2betaPortfoliosByPidHoldingsByHidActivitiesById
    intent: Get a holding activity
    question: How do I look at one dividend or purchase on a holding?
  - id: getFinancialDataV2betaPortfoliosByPidHoldingsByHidPositions
    intent: List a holding's positions
    question: What positions make up an investment holding?
  - id: getFinancialDataV2betaPortfoliosByPidHoldingsByHidPositionsById
    intent: Get a position
    question: How do I view a single position on a holding?
  - id: getFinancialDataV2betaPortfoliosByPidHoldingsById
    intent: Get a holding
    question: How do I look up one holding in a portfolio?
  phrasing_ops: 8
  slug: atlar-investments-api
- baseURL: https://api.atlar.com
  baseurl_source: declared
  description: Mandates are authorizations given by a debtor to a creditor to collect funds from the account.
  name: Atlar Mandates API
  phrasing_intents:
  - id: postPaymentsV2Mandates
    intent: Create a direct debit mandate
    question: How do I register a customer's direct debit authorization?
  - id: getPaymentsV2Mandates
    intent: List direct debit mandates
    question: Which direct debit mandates do I have?
  - id: getPaymentsV2MandatesById
    intent: Get a mandate
    question: Is a given direct debit mandate still active?
  - id: getPaymentsV2MandatesByIdEvents
    intent: List a mandate's events
    question: What happened to a mandate since it was created?
  - id: postPaymentsV2Mandates{id}:cancel
    intent: Cancel a mandate
    question: Can I cancel a customer's direct debit mandate?
  phrasing_ops: 5
  slug: atlar-mandates-api
- baseURL: https://api.atlar.com
  baseurl_source: declared
  description: OAuth 2.0 endpoints.
  name: Atlar OAuth API
  phrasing_intents:
  - id: postIamV2Oauth2Token
    intent: Get an OAuth 2.0 access token
    question: How do I get an access token for the Atlar API?
  phrasing_ops: 1
  slug: atlar-oauth-api
- baseURL: https://api.atlar.com
  baseurl_source: declared
  description: Pending transactions are indications of movement of funds that may be booked on an account.
  name: Atlar Pending Transactions API
  phrasing_intents:
  - id: getFinancialDataV2PendingTransactions
    intent: List pending transactions
    question: Which transactions are still pending on my accounts?
  - id: getFinancialDataV2PendingTransactionsById
    intent: Get a pending transaction
    question: How do I view one pending transaction?
  - id: getFinancialDataV2PendingTransactionsByIdEvents
    intent: List a pending transaction's events
    question: What changes happened to a pending transaction?
  - id: patchFinancialDataV2betaPendingTransactionsById
    intent: Update a pending transaction
    question: Can I edit a pending transaction before it books?
  phrasing_ops: 4
  slug: atlar-pending-transactions-api
- baseURL: https://api.atlar.com
  baseurl_source: declared
  description: Regulatory reporting codes required for cross-border payments to certain countries.
  name: Atlar Regulatory Reporting API
  phrasing_intents:
  - id: getPaymentsV2RegulatoryReportingCodes
    intent: List regulatory reporting codes
    question: Which regulatory reporting codes apply to payments in a given country?
  phrasing_ops: 1
  slug: atlar-regulatory-reporting-api
- baseURL: https://api.atlar.com
  baseurl_source: declared
  description: Transactions are movements of funds that have been booked on an account.
  name: Atlar Transactions API
  phrasing_intents:
  - id: getFinancialDataV2Transactions
    intent: List booked transactions
    question: Which booked transactions hit my bank accounts?
  - id: getFinancialDataV2TransactionsById
    intent: Get a booked transaction
    question: How do I view one booked bank transaction?
  - id: patchFinancialDataV2TransactionsById
    intent: Update a booked transaction
    question: Can I edit metadata on a booked transaction?
  - id: getFinancialDataV2TransactionsByIdEvents
    intent: List a transaction's events
    question: What happened to a booked transaction over time?
  - id: getFinancialDataV2betaInternalTransfers
    intent: List internal transfers
    question: Which transfers moved money between my own accounts?
  - id: getFinancialDataV2betaInternalTransfersById
    intent: Get an internal transfer
    question: How do I view one transfer between my own accounts?
  phrasing_ops: 6
  slug: atlar-transactions-api
- baseURL: https://api.atlar.com
  baseurl_source: declared
  description: Webhook configuration.
  name: Atlar Webhooks API
  phrasing_intents:
  - id: getPlatformV2betaWebhooks
    intent: List webhooks
    question: Which webhooks are configured for my organization?
  - id: postPlatformV2betaWebhooks
    intent: Create a webhook
    question: How do I get notified when events happen in Atlar?
  - id: getPlatformV2betaWebhooksById
    intent: Get a webhook
    question: Is a given webhook verified?
  - id: deletePlatformV2betaWebhooksById
    intent: Delete a webhook
    question: Can I stop sending events to an endpoint?
  - id: patchPlatformV2betaWebhooksById
    intent: Update a webhook
    question: Does changing a webhook's URL reset its verification?
  - id: postPlatformV2betaWebhooksByIdKeys
    intent: Create a webhook signing key
    question: How do I rotate the signing key on a webhook?
  - id: getPlatformV2betaWebhooksByIdKeys
    intent: List webhook signing keys
    question: Which signing keys are active for a webhook?
  - id: deletePlatformV2betaWebhooksByIdKeysByKid
    intent: Delete a webhook signing key
    question: Can I invalidate an old webhook signing key?
  phrasing_ops: 8
  slug: atlar-webhooks-api
artifact_total: 82
asyncapis:
- description: ''
  name: Atlar Webhooks
  slug: atlar-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/atlar/finops/atlar-finops.yml
  title: ''
  type: FinOps
  url: finops/atlar-finops.yml
- group: other
  href: https://artifacts.apis.io/atlar/overlays/atlar-accounts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/atlar-accounts-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/atlar/capabilities/atlar-capability-edges.yml
  title: Atlar Business Capability Map
  type: CapabilityMap
  url: capabilities/atlar-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/atlar/plans/atlar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/atlar-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/atlar/agentic-access/atlar-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/atlar-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/atlar/rules/atlar-rules.yml
  title: ''
  type: Spectral
  url: rules/atlar-rules.yml
- group: design
  href: https://artifacts.apis.io/atlar/json-ld/atlar-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/atlar-context.jsonld
- group: design
  href: https://artifacts.apis.io/atlar/vocabulary/atlar-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/atlar-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/atlar/errors/atlar-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/atlar-problem-types.yml
- group: other
  href: https://artifacts.apis.io/atlar/hosts/atlar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atlar-hosts.yml
- group: other
  href: https://artifacts.apis.io/atlar/vendors/atlar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atlar-vendors.yml
- group: auth
  href: https://artifacts.apis.io/atlar/security/atlar-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/atlar-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/atlar/security/atlar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atlar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.atlar.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.atlar.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.atlar.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.atlar.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.atlar.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.atlar.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.atlar.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.atlar.com/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.atlar.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.atlar.com/docs/migrate-from-v1-to-v2
- group: commercial
  title: ''
  type: Pricing
  url: https://www.atlar.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.atlar.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.atlar.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.atlar.com/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://www.atlar.com/security
- group: auth
  href: https://artifacts.apis.io/atlar/authentication/atlar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/atlar-authentication.yml
- group: auth
  href: https://artifacts.apis.io/atlar/well-known/atlar-oauth-authorization-server.json
  title: ''
  type: OAuthAuthorizationServer
  url: well-known/atlar-oauth-authorization-server.json
- group: agent
  href: https://artifacts.apis.io/atlar/well-known/atlar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atlar-well-known.yml
- group: agent
  href: https://artifacts.apis.io/atlar/mcp/atlar-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/atlar-mcp.yml
- group: agent
  href: https://artifacts.apis.io/atlar/llms/atlar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atlar-llms.txt
- group: design
  href: https://artifacts.apis.io/atlar/conventions/atlar-conventions.yml
  title: ''
  type: Conventions
  url: conventions/atlar-conventions.yml
- group: design
  href: https://artifacts.apis.io/atlar/conventions/atlar-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/atlar-conventions.yml
- group: design
  href: https://artifacts.apis.io/atlar/errors/atlar-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/atlar-error-codes.yml
- group: design
  href: https://artifacts.apis.io/atlar/asyncapi/atlar-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/atlar-webhooks.yml
- group: design
  href: https://artifacts.apis.io/atlar/lifecycle/atlar-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/atlar-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/atlar/changelog/atlar-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/atlar-changelog.yml
- group: start
  href: https://artifacts.apis.io/atlar/sandbox/atlar-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/atlar-sandbox.yml
- group: design
  href: https://artifacts.apis.io/atlar/conformance/atlar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/atlar-conformance.yml
- group: design
  href: https://artifacts.apis.io/atlar/data-model/atlar-data-model.yml
  title: ''
  type: DataModel
  url: data-model/atlar-data-model.yml
- group: other
  href: https://artifacts.apis.io/atlar/privacy/atlar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atlar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atlar/compliance/atlar-compliance.yml
  title: ''
  type: Attestations
  url: compliance/atlar-compliance.yml
created: '2026-07-17'
description: Atlar is a treasury and payment operations platform that centralizes cash management, payments, forecasting, bank reconciliation, and debt and investment management for finance teams. It connects to banks and ERPs (NetSuite, SAP, Dynamics 365, Workday) across 100+ countries and exposes a resource-oriented JSON REST API grouped into product namespaces — financial-data (accounts, balances, transactions), payments (credit transfers, direct debits, counterparties, mandates), connectivity, IAM, analytics/forecasting and accounting. The platform is AI-native, offering a hosted MCP server, signed webhooks, OAuth 2.0 client-credentials auth, idempotency keys, cursor pagination and ETag optimistic concurrency. Atlar is SOC 2 and ISO 27001 certified. It is headquartered in Stockholm and backed by Index Ventures and General Catalyst.
finops:
- has_sources: true
  method: derived
  name: Atlar Finops
  primary_unit: ''
  service_category: ''
  slug: atlar-finops
  template: true
image: https://cdn.prod.website-files.com/656f3c6489ea21aff4dfcf78/692571712cc755c88534f173_atlar-treasury-meta-comp.png
json_schemas:
- name: AccountJSONPatchRequest
  property_count: 0
  slug: atlar-account-jsonpatch-request
- name: AccountReportingSummary
  property_count: 8
  slug: atlar-account-reporting-summary
- name: Account
  property_count: 23
  slug: atlar-account
- name: AuditLogEntry
  property_count: 11
  slug: atlar-audit-log-entry
- name: Balance
  property_count: 10
  slug: atlar-balance
- name: BankStatement
  property_count: 12
  slug: atlar-bank-statement
- name: BatchResult
  property_count: 5
  slug: atlar-batch-result
- name: ConnectionReport
  property_count: 12
  slug: atlar-connection-report
- name: Connection
  property_count: 15
  slug: atlar-connection
- name: ContentType
  property_count: 0
  slug: atlar-content-type
- name: CounterpartyJSONPatchRequest
  property_count: 0
  slug: atlar-counterparty-jsonpatch-request
- name: Counterparty
  property_count: 17
  slug: atlar-counterparty
- name: CreateConnectionReportRequest
  property_count: 1
  slug: atlar-create-connection-report-request
- name: CreateCounterpartyRequest
  property_count: 11
  slug: atlar-create-counterparty-request
- name: CreateDirectDebitRequest
  property_count: 12
  slug: atlar-create-direct-debit-request
- name: CreateDocumentRequest
  property_count: 19
  slug: atlar-create-document-request
- name: CreateEntityRequest
  property_count: 5
  slug: atlar-create-entity-request
- name: CreateExternalAccountRequest
  property_count: 7
  slug: atlar-create-external-account-request
- name: CreateForecastedTransactionRequest
  property_count: 8
  slug: atlar-create-forecasted-transaction-request
- name: CreateGLAccountRequest
  property_count: 10
  slug: atlar-create-glaccount-request
- name: CreateGLEntityRequest
  property_count: 5
  slug: atlar-create-glentity-request
- name: CreateMandateRequest
  property_count: 9
  slug: atlar-create-mandate-request
- name: CreateWebhookRequest
  property_count: 3
  slug: atlar-create-webhook-request
- name: CreditTransfer
  property_count: 30
  slug: atlar-credit-transfer
- name: DirectDebit
  property_count: 28
  slug: atlar-direct-debit
- name: Document
  property_count: 28
  slug: atlar-document
- name: EntityJSONPatchRequest
  property_count: 0
  slug: atlar-entity-jsonpatch-request
- name: Entity
  property_count: 11
  slug: atlar-entity
- name: Event
  property_count: 9
  slug: atlar-event
- name: ExternalAccountJSONPatchRequest
  property_count: 0
  slug: atlar-external-account-jsonpatch-request
- name: ExternalAccount
  property_count: 15
  slug: atlar-external-account
- name: ForecastedTransactionJSONPatchRequest
  property_count: 0
  slug: atlar-forecasted-transaction-jsonpatch-request
- name: ForecastedTransaction
  property_count: 16
  slug: atlar-forecasted-transaction
- name: GLAccountJSONPatchRequest
  property_count: 0
  slug: atlar-glaccount-jsonpatch-request
- name: GLAccount
  property_count: 18
  slug: atlar-glaccount
- name: GLEntityJSONPatchRequest
  property_count: 0
  slug: atlar-glentity-jsonpatch-request
- name: GLEntity
  property_count: 12
  slug: atlar-glentity
- name: HoldingActivity
  property_count: 16
  slug: atlar-holding-activity
- name: Holding
  property_count: 15
  slug: atlar-holding
- name: ListResponse
  property_count: 4
  slug: atlar-list-response
- name: Mandate
  property_count: 19
  slug: atlar-mandate
- name: OAuth2AccessTokenResponse
  property_count: 4
  slug: atlar-oauth2-access-token-response
- name: PaymentBatch
  property_count: 21
  slug: atlar-payment-batch
- name: PendingTransaction
  property_count: 23
  slug: atlar-pending-transaction
- name: Portfolio
  property_count: 13
  slug: atlar-portfolio
- name: Position
  property_count: 21
  slug: atlar-position
- name: RegulatoryReportingCode
  property_count: 6
  slug: atlar-regulatory-reporting-code
- name: Transaction
  property_count: 26
  slug: atlar-transaction
- name: WebhookJSONPatchRequest
  property_count: 0
  slug: atlar-webhook-jsonpatch-request
- name: Webhook
  property_count: 8
  slug: atlar-webhook
- name: WebhookSigningKey
  property_count: 2
  slug: atlar-webhook-signing-key
- name: WebhookSigningKeyWithKeyMaterial
  property_count: 3
  slug: atlar-webhook-signing-key-with-key-material
jsonld:
- class_count: 120
  name: Atlar Context
  property_count: 161
  slug: atlar-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.atlar.com over HTTP.
  name: Atlar MCP Server
  slug: atlar
modified: '2026-07-18'
name: Atlar
nav: Providers
network: true
overview: 'Atlar publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Accounts API, Audit logs API, Connections API, and 17 more. Tagged areas include Company, Fintech, Treasury, Payments, and Banking.


  The Atlar catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Atlar''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, changelog, pricing, and 37 more developer resources.'
plans:
- name: Atlar Plans Pricing
  plan_count: 4
  slug: atlar-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Atlar API Rules
  rule_count: 65
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 20
  slug: atlar-rules
score:
  band: strong
  composite: 63.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.2
      facet: regulatory
      mean: 20.4
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.41
  coverage:
    artifact_dirs: 40
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 85.0
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 63.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 20
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/atlar/atlar-2026-07-25T201542.png
security:
- kind: authentication
  name: Atlar Authentication
  slug: atlar-authentication
  summary_line: oauth2/http · 3 schemes
- kind: domain-security
  name: Atlar Domain Security
  slug: atlar-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Atlar Trust Center
  slug: atlar-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: atlar
tags:
- Company
- Fintech
- Treasury
- Payments
- Banking
- Cash Management
- Financial Operations
- ERP Integration
website: https://www.atlar.com/
---
