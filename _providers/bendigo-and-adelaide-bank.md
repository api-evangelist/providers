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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Bendigo and Adelaide Bank Agentic Access
  operation_count: 39
  slug: bendigo-and-adelaide-bank-agentic-access
  summary_line: 39 operations · 6 acting
api_count: 2
apis:
- baseURL: https://api.up.com.au/api/v1
  baseurl_source: declared
  description: 'Accounts represent the underlying store used to track balances and the transactions that have occurred to modify those balances over time. Up currently has three types of account: `SAVER`—used to earn'
  name: Bendigo and Adelaide Bank Accounts API
  phrasing_intents:
  - id: getAccounts
    intent: List my accounts
    question: Which accounts do I have in Up?
  - id: getAccountsById
    intent: Get an account
    question: How do I look up one account by its ID?
  phrasing_ops: 2
  slug: bendigo-and-adelaide-bank-accounts-api
- baseURL: https://api.up.com.au/api/v1
  baseurl_source: declared
  description: Attachments represent uploaded files that are attached to transactions, these are commonly receipts.
  name: Bendigo and Adelaide Bank Attachments API
  phrasing_intents:
  - id: getAttachments
    intent: List account attachments
    question: Which attachments have been uploaded to my account?
  - id: getAttachmentsById
    intent: Retrieve an account attachment
    question: How do I fetch one attachment by its ID?
  phrasing_ops: 2
  slug: bendigo-and-adelaide-bank-attachments-api
- baseURL: https://mtls.dh.example.com/cds-au/v1
  baseurl_source: spec
  description: Banking Account Balance endpoints
  name: Bendigo and Adelaide Bank Banking Account Balances API
  phrasing_intents:
  - id: listBankingBalancesBulk
    intent: Get balances for many accounts
    question: How do I get the current balances for all of a customer's accounts in one call?
  - id: listBankingBalancesSpecificAccounts
    intent: Get balances for a list of accounts
    question: How do I get balances for a specific set of account IDs in one request?
  - id: getBankingBalance
    intent: Get one account's balance
    question: What is the current balance of a single bank account?
  phrasing_ops: 3
  slug: bendigo-and-adelaide-bank-banking-account-balances-api
- baseURL: https://mtls.dh.example.com/cds-au/v1
  baseurl_source: spec
  description: Banking Account Direct Debit endpoints
  name: Bendigo and Adelaide Bank Banking Account Direct Debits API
  phrasing_intents:
  - id: listDirectDebits
    intent: List direct debit authorisations for one account
    question: Which direct debit authorisations are set up on a single bank account?
  - id: listDirectDebitsBulk
    intent: List direct debit authorisations across accounts
    question: What direct debit authorisations exist across all my accounts?
  - id: listDirectDebitsSpecificAccounts
    intent: List direct debit authorisations for a list of accounts
    question: Can I get direct debit authorisations for several specific accounts in one request?
  phrasing_ops: 3
  slug: bendigo-and-adelaide-bank-banking-account-direct-debits-api
- baseURL: https://mtls.dh.example.com/cds-au/v1
  baseurl_source: spec
  description: Banking Account Scheduled Payment endpoints
  name: Bendigo and Adelaide Bank Banking Account Scheduled Payments API
  phrasing_intents:
  - id: listScheduledPayments
    intent: List scheduled payments for one account
    question: What scheduled payments are set up on one of my accounts?
  - id: listScheduledPaymentsBulk
    intent: List scheduled payments across several accounts
    question: Which accounts are paying out on a schedule across my whole bank?
  - id: listScheduledPaymentsSpecificAccounts
    intent: List scheduled payments for a list of accounts
    question: Can I get scheduled payments for a specific set of accounts in one request?
  - id: listInstalmentPlans
    intent: List instalment plans on one account
    question: What instalment plans are set up on a single account?
  - id: listInstalmentPlansBulk
    intent: List instalment plans across several accounts
    question: Which accounts have instalment plans across my bank?
  phrasing_ops: 5
  slug: bendigo-and-adelaide-bank-banking-account-scheduled-payments-api
- baseURL: https://mtls.dh.example.com/cds-au/v1
  baseurl_source: spec
  description: Banking Account Transaction endpoints
  name: Bendigo and Adelaide Bank Banking Account Transactions API
  phrasing_intents:
  - id: listBankingTransactions
    intent: List transactions on an account
    question: What has been spent and received on my bank account recently?
  - id: getBankingTransactionDetail
    intent: Get a transaction's details
    question: What are the full details of one specific transaction?
  phrasing_ops: 2
  slug: bendigo-and-adelaide-bank-banking-account-transactions-api
- baseURL: https://mtls.dh.example.com/cds-au/v1
  baseurl_source: spec
  description: Banking Account endpoints
  name: Bendigo and Adelaide Bank Banking Accounts API
  phrasing_intents:
  - id: listBankingAccounts
    intent: List a customer's bank accounts
    question: Which bank accounts does a customer hold?
  - id: getBankingAccountDetail
    intent: Get a single bank account's details
    question: What are the details of one specific bank account?
  phrasing_ops: 2
  slug: bendigo-and-adelaide-bank-banking-accounts-api
- baseURL: https://mtls.dh.example.com/cds-au/v1
  baseurl_source: spec
  description: Banking Payee endpoints
  name: Bendigo and Adelaide Bank Banking Payees API
  phrasing_intents:
  - id: listBankingPayees
    intent: List pre-registered payees
    question: Which people or businesses have I saved as payees?
  - id: getBankingPayeeDetail
    intent: Get a payee's details
    question: What details are stored for one of my payees?
  phrasing_ops: 2
  slug: bendigo-and-adelaide-bank-banking-payees-api
- baseURL: https://api.cdr.bendigobank.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Product endpoints
  name: Bendigo and Adelaide Bank Banking Products API
  phrasing_intents:
  - id: listBankingProducts
    intent: List bank products openly offered
    question: What savings and transaction accounts are currently on offer?
  - id: getBankingProductDetail
    intent: Get a bank product's details
    question: What features and fees does a specific account offer?
  phrasing_ops: 2
  slug: bendigo-and-adelaide-bank-banking-products-api
- baseURL: https://api.up.com.au/api/v1
  baseurl_source: declared
  description: Categories enable understanding where your money goes by driving powerful insights in Up. All categories in Up are pre-defined and are automatically assigned to new purchases in most cases. A parent-c
  name: Bendigo and Adelaide Bank Categories API
  phrasing_intents:
  - id: getCategories
    intent: List transaction categories
    question: What categories are available for my transactions?
  - id: getCategoriesById
    intent: Retrieve a transaction category
    question: How do I look up one category by its ID?
  - id: patchTransactionsByTransactionIdRelationshipsCategory
    intent: Categorize a transaction
    question: How do I assign a category to a transaction?
  phrasing_ops: 3
  slug: bendigo-and-adelaide-bank-categories-api
- baseURL: https://api.up.com.au/api/v1
  baseurl_source: declared
  description: 'Tags are custom labels that can be associated with transactions on Up. Within the Up application, tags provide additional insight into spending. For example, you could have a "Take Away" tag that you '
  name: Bendigo and Adelaide Bank Tags API
  phrasing_intents:
  - id: getTags
    intent: List transaction tags
    question: What tags have I used on my transactions?
  - id: postTransactionsByTransactionIdRelationshipsTags
    intent: Tag a transaction
    question: How do I tag a transaction with a category?
  - id: deleteTransactionsByTransactionIdRelationshipsTags
    intent: Untag a transaction
    question: Can I remove a tag from a transaction?
  phrasing_ops: 3
  slug: bendigo-and-adelaide-bank-tags-api
- baseURL: https://api.up.com.au/api/v1
  baseurl_source: declared
  description: Transactions represent the movement of money into and out of an account. They have many characteristics that vary depending on the kind of transaction. Transactions may be temporarily `HELD` (pending)
  name: Bendigo and Adelaide Bank Transactions API
  phrasing_intents:
  - id: getTransactions
    intent: List all my transactions
    question: How do I see every transaction across all my accounts?
  - id: getTransactionsById
    intent: Get one transaction
    question: How do I look up a single transaction by its ID?
  - id: getAccountsByAccountIdTransactions
    intent: List transactions for one account
    question: How do I see only the transactions on one account?
  phrasing_ops: 3
  slug: bendigo-and-adelaide-bank-transactions-api
- baseURL: https://api.up.com.au/api/v1
  baseurl_source: declared
  description: 'Some endpoints exist not to expose data, but to test the API itself. Currently there is only one endpoint in this group: ping!'
  name: Bendigo and Adelaide Bank Utility endpoints API
  phrasing_intents:
  - id: getUtilPing
    intent: Ping the utility API
    question: Is my authentication to the Up utility API working?
  phrasing_ops: 1
  slug: bendigo-and-adelaide-bank-utility-endpoints-api
- baseURL: https://api.up.com.au/api/v1
  baseurl_source: declared
  description: Webhooks provide a mechanism for a configured URL to receive events when transaction activity occurs on Up. You can think of webhooks as being like push notifications for your server-side application.
  name: Bendigo and Adelaide Bank Webhooks API
  phrasing_intents:
  - id: getWebhooks
    intent: List webhooks
    question: Which webhooks are configured for my account?
  - id: postWebhooks
    intent: Create a webhook
    question: How do I receive transaction events as they happen?
  - id: getWebhooksById
    intent: Retrieve a webhook
    question: What URL and status does a particular webhook have?
  - id: deleteWebhooksById
    intent: Delete a webhook
    question: How do I stop transaction events going to a URL?
  - id: postWebhooksByWebhookIdPing
    intent: Ping a webhook
    question: Can I test my webhook URL before relying on it?
  - id: getWebhooksByWebhookIdLogs
    intent: List a webhook's delivery logs
    question: Did my webhook receive the events I sent?
  phrasing_ops: 6
  slug: bendigo-and-adelaide-bank-webhooks-api
artifact_total: 73
asyncapis:
- description: Real-time webhook event callbacks delivered by Up to a subscriber-configured HTTPS URL when transaction activity occurs on an Up account. Each delivery carries an X-Up-Authenticity-Signature header (S
  name: Up Developer API Webhooks
  slug: bendigo-and-adelaide-bank-up-webhooks-asyncapi
collections:
- collection_type: open
  name: CDR Banking Accounts API
  slug: open-bendigo-and-adelaide-bank-accounts-api
- collection_type: open
  name: CDR Banking Accounts Attachments API
  slug: open-bendigo-and-adelaide-bank-attachments-api
- collection_type: open
  name: CDR Banking Accounts Banking Account Balances API
  slug: open-bendigo-and-adelaide-bank-banking-account-balances-api
- collection_type: open
  name: CDR Banking Accounts Banking Account Direct Debits API
  slug: open-bendigo-and-adelaide-bank-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Accounts Banking Account Scheduled Payments API
  slug: open-bendigo-and-adelaide-bank-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Accounts Banking Account Transactions API
  slug: open-bendigo-and-adelaide-bank-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Accounts API
  slug: open-bendigo-and-adelaide-bank-banking-accounts-api
- collection_type: open
  name: CDR Banking Accounts Banking Payees API
  slug: open-bendigo-and-adelaide-bank-banking-payees-api
- collection_type: open
  name: CDR Banking Accounts Banking Products API
  slug: open-bendigo-and-adelaide-bank-banking-products-api
- collection_type: open
  name: CDR Banking Accounts Categories API
  slug: open-bendigo-and-adelaide-bank-categories-api
- collection_type: open
  name: CDR Banking Accounts Tags API
  slug: open-bendigo-and-adelaide-bank-tags-api
- collection_type: open
  name: CDR Banking Accounts Transactions API
  slug: open-bendigo-and-adelaide-bank-transactions-api
- collection_type: open
  name: CDR Banking Accounts Utility endpoints API
  slug: open-bendigo-and-adelaide-bank-utility-endpoints-api
- collection_type: open
  name: CDR Banking Accounts Webhooks API
  slug: open-bendigo-and-adelaide-bank-webhooks-api
common:
- group: agent
  href: https://artifacts.apis.io/bendigo-and-adelaide-bank/agentic-access/bendigo-and-adelaide-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bendigo-and-adelaide-bank-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/bendigo-and-adelaide-bank/rate-limits/bendigo-and-adelaide-bank-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bendigo-and-adelaide-bank-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/bendigo-and-adelaide-bank/rules/bendigo-and-adelaide-bank-rules.yml
  title: ''
  type: Spectral
  url: rules/bendigo-and-adelaide-bank-rules.yml
- group: design
  href: https://artifacts.apis.io/bendigo-and-adelaide-bank/json-ld/bendigo-and-adelaide-bank-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bendigo-and-adelaide-bank-context.jsonld
- group: design
  href: https://artifacts.apis.io/bendigo-and-adelaide-bank/vocabulary/bendigo-and-adelaide-bank-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bendigo-and-adelaide-bank-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/bendigo-and-adelaide-bank/changelog/bendigo-and-adelaide-bank-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bendigo-and-adelaide-bank-changelog.yml
- group: design
  href: https://artifacts.apis.io/bendigo-and-adelaide-bank/errors/bendigo-and-adelaide-bank-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/bendigo-and-adelaide-bank-error-codes.yml
- group: other
  href: https://artifacts.apis.io/bendigo-and-adelaide-bank/overlays/bendigo-and-adelaide-bank-accounts-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bendigo-and-adelaide-bank-accounts-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bendigo-and-adelaide-bank/llms/bendigo-and-adelaide-bank-up-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bendigo-and-adelaide-bank-up-llms.txt
- group: other
  href: https://artifacts.apis.io/bendigo-and-adelaide-bank/hosts/bendigo-and-adelaide-bank-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bendigo-and-adelaide-bank-hosts.yml
- group: build
  href: https://artifacts.apis.io/bendigo-and-adelaide-bank/integrations/bendigo-and-adelaide-bank-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/bendigo-and-adelaide-bank-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bendigo-and-adelaide-bank/vendors/bendigo-and-adelaide-bank-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bendigo-and-adelaide-bank-vendors.yml
- group: build
  href: https://artifacts.apis.io/bendigo-and-adelaide-bank/packages/bendigo-and-adelaide-bank-packages.yml
  title: ''
  type: SDKs
  url: packages/bendigo-and-adelaide-bank-packages.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.bendigobank.com.au/about-us/leadership/
- group: other
  href: https://artifacts.apis.io/bendigo-and-adelaide-bank/capabilities/bendigo-and-adelaide-bank-capability-edges.yml
  title: Bendigo and Adelaide Bank Business Capability Map
  type: X-CapabilityMap
  url: capabilities/bendigo-and-adelaide-bank-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/up-banking/api/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/up-banking/api/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/bendigo-and-adelaide-bank/security/bendigo-and-adelaide-bank-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bendigo-and-adelaide-bank-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bendigo-and-adelaide-bank/security/bendigo-and-adelaide-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bendigo-and-adelaide-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bendigobank.com.au/
- group: company
  title: ''
  type: CorporateWebsite
  url: https://www.bendigoadelaide.com.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.bendigoadelaide.com.au/banking-products-api/
- group: start
  title: ''
  type: Portal
  url: https://developer.up.com.au/
- group: other
  title: ''
  type: ConsumerDataRight
  url: https://www.bendigobank.com.au/open-banking/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bendigoadelaide.com.au/banking-products-api/
- group: other
  title: ''
  type: APIStandards
  url: https://consumerdatastandardsaustralia.github.io/standards/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bendigobank.com.au/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bendigobank.com.au/privacy-policy/
- group: other
  title: ''
  type: CDRPolicy
  url: https://www.bendigobank.com.au/privacy-policy/consumer-data-right-policy/
- group: operate
  title: ''
  type: Support
  url: https://www.bendigobank.com.au/contact-us/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.bendigobank.com.au/support/
- group: start
  title: ''
  type: Login
  url: https://app.bendigobank.com.au/
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.bendigobank.com.au/about-us/investor-centre/
- group: company
  title: ''
  type: Blog
  url: https://www.bendigobank.com.au/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://www.bendigobank.com.au/media/
- group: auth
  href: https://artifacts.apis.io/bendigo-and-adelaide-bank/authentication/bendigo-and-adelaide-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bendigo-and-adelaide-bank-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bendigo-and-adelaide-bank/scopes/bendigo-and-adelaide-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bendigo-and-adelaide-bank-scopes.yml
- group: agent
  href: https://artifacts.apis.io/bendigo-and-adelaide-bank/well-known/bendigo-and-adelaide-bank-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bendigo-and-adelaide-bank-well-known.yml
- group: design
  href: https://artifacts.apis.io/bendigo-and-adelaide-bank/conformance/bendigo-and-adelaide-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bendigo-and-adelaide-bank-conformance.yml
- group: design
  href: https://artifacts.apis.io/bendigo-and-adelaide-bank/errors/bendigo-and-adelaide-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bendigo-and-adelaide-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bendigo-and-adelaide-bank/lifecycle/bendigo-and-adelaide-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bendigo-and-adelaide-bank-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://consumerdatastandardsaustralia.github.io/standards/#versioning
- group: design
  href: https://artifacts.apis.io/bendigo-and-adelaide-bank/conventions/bendigo-and-adelaide-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bendigo-and-adelaide-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/bendigo-and-adelaide-bank/data-model/bendigo-and-adelaide-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bendigo-and-adelaide-bank-data-model.yml
- group: build
  href: https://artifacts.apis.io/bendigo-and-adelaide-bank/packages/bendigo-and-adelaide-bank-packages.yml
  title: ''
  type: Packages
  url: packages/bendigo-and-adelaide-bank-packages.yml
- group: agent
  href: https://artifacts.apis.io/bendigo-and-adelaide-bank/mcp/bendigo-and-adelaide-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bendigo-and-adelaide-bank-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bendigo-and-adelaide-bank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://www.bendigobank.com.au/security/
- group: commercial
  href: https://artifacts.apis.io/bendigo-and-adelaide-bank/terms/bendigo-and-adelaide-bank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bendigo-and-adelaide-bank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bendigo-and-adelaide-bank/eligibility/bendigo-and-adelaide-bank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bendigo-and-adelaide-bank-eligibility.yml
coverage:
  checked: '2026-12-22'
  detail: No public OpenAPI or other machine-readable contract found despite probing known spec URLs.
  evidence:
  - status: 404
    url: https://api.up.com.au/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-20'
description: Bendigo and Adelaide Bank Limited (ASX:BEN) is one of Australia's largest retail banks, formed by the 2007 merger of the community-focused Bendigo Bank and the wholesale-strong Adelaide Bank, and headquartered in Bendigo, Victoria. The group serves millions of customers through the Bendigo Bank, Adelaide Bank, Rural Bank, and Up (neobank) brands, with a distinctive Community Bank branch-franchise model. As an authorised deposit-taking institution and accredited Consumer Data Right (CDR) data holder, the bank exposes public, unauthenticated Product Reference Data (PRD) APIs conforming to the Australian Consumer Data Standards, alongside the authenticated CDR consumer data-sharing surface governed by the ACCC/DSB rules.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bendigo-and-adelaide-bank.png
json_schemas:
- name: CreateWebhookRequest
  property_count: 1
  slug: bendigo-and-adelaide-bank-create-webhook-request
- name: CreateWebhookResponse
  property_count: 1
  slug: bendigo-and-adelaide-bank-create-webhook-response
- name: GetAccountResponse
  property_count: 1
  slug: bendigo-and-adelaide-bank-get-account-response
- name: GetAttachmentResponse
  property_count: 1
  slug: bendigo-and-adelaide-bank-get-attachment-response
- name: GetCategoryResponse
  property_count: 1
  slug: bendigo-and-adelaide-bank-get-category-response
- name: GetTransactionResponse
  property_count: 1
  slug: bendigo-and-adelaide-bank-get-transaction-response
- name: GetWebhookResponse
  property_count: 1
  slug: bendigo-and-adelaide-bank-get-webhook-response
- name: ListAccountsResponse
  property_count: 2
  slug: bendigo-and-adelaide-bank-list-accounts-response
- name: ListAttachmentsResponse
  property_count: 2
  slug: bendigo-and-adelaide-bank-list-attachments-response
- name: ListCategoriesResponse
  property_count: 1
  slug: bendigo-and-adelaide-bank-list-categories-response
- name: ListTagsResponse
  property_count: 2
  slug: bendigo-and-adelaide-bank-list-tags-response
- name: ListTransactionsResponse
  property_count: 2
  slug: bendigo-and-adelaide-bank-list-transactions-response
- name: ListWebhookDeliveryLogsResponse
  property_count: 2
  slug: bendigo-and-adelaide-bank-list-webhook-delivery-logs-response
- name: ListWebhooksResponse
  property_count: 2
  slug: bendigo-and-adelaide-bank-list-webhooks-response
- name: PingResponse
  property_count: 1
  slug: bendigo-and-adelaide-bank-ping-response
- name: ResponseBankingAccountByIdV5
  property_count: 3
  slug: bendigo-and-adelaide-bank-response-banking-account-by-id-v5
- name: ResponseBankingAccountListV3
  property_count: 3
  slug: bendigo-and-adelaide-bank-response-banking-account-list-v3
- name: ResponseBankingAccountsBalanceById
  property_count: 3
  slug: bendigo-and-adelaide-bank-response-banking-accounts-balance-by-id
- name: ResponseBankingAccountsBalanceList
  property_count: 3
  slug: bendigo-and-adelaide-bank-response-banking-accounts-balance-list
- name: ResponseBankingDirectDebitAuthorisationList
  property_count: 3
  slug: bendigo-and-adelaide-bank-response-banking-direct-debit-authorisation-list
- name: ResponseBankingInstalmentPlanList
  property_count: 3
  slug: bendigo-and-adelaide-bank-response-banking-instalment-plan-list
- name: ResponseBankingPayeeByIdV2
  property_count: 3
  slug: bendigo-and-adelaide-bank-response-banking-payee-by-id-v2
- name: ResponseBankingPayeeListV2
  property_count: 3
  slug: bendigo-and-adelaide-bank-response-banking-payee-list-v2
- name: ResponseBankingProductByIdV7
  property_count: 3
  slug: bendigo-and-adelaide-bank-response-banking-product-by-id-v7
- name: ResponseBankingProductListV4
  property_count: 3
  slug: bendigo-and-adelaide-bank-response-banking-product-list-v4
- name: ResponseBankingScheduledPaymentsListV2
  property_count: 3
  slug: bendigo-and-adelaide-bank-response-banking-scheduled-payments-list-v2
- name: ResponseBankingTransactionByIdV3
  property_count: 3
  slug: bendigo-and-adelaide-bank-response-banking-transaction-by-id-v3
- name: ResponseBankingTransactionListV2
  property_count: 3
  slug: bendigo-and-adelaide-bank-response-banking-transaction-list-v2
- name: UpdateTransactionCategoryRequest
  property_count: 1
  slug: bendigo-and-adelaide-bank-update-transaction-category-request
- name: UpdateTransactionTagsRequest
  property_count: 1
  slug: bendigo-and-adelaide-bank-update-transaction-tags-request
- name: WebhookEventCallback
  property_count: 1
  slug: bendigo-and-adelaide-bank-webhook-event-callback
jsonld:
- class_count: 120
  name: Bendigo And Adelaide Bank Context
  property_count: 289
  slug: bendigo-and-adelaide-bank-context
layout: provider
modified: '2026-10-20'
name: Bendigo and Adelaide Bank
nav: Providers
network: true
overview: 'Bendigo and Adelaide Bank publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Accounts API, Attachments API, Banking Account Balances API, and 11 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Data Right.


  The Bendigo and Adelaide Bank catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Bendigo and Adelaide Bank''s developer surface includes changelog, developer portal, documentation, support, engineering blog, authentication, and 44 more developer resources.'
plans:
- name: Bendigo and Adelaide Bank Plans Pricing
  plan_count: 0
  slug: bendigo-and-adelaide-bank-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 8
  name: Bendigo and Adelaide Bank Rate Limits
  slug: bendigo-and-adelaide-bank-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Bendigo and Adelaide Bank API Rules
  rule_count: 67
  severity_counts:
    error: 54
    hint: 0
    info: 5
    warn: 8
  slug: bendigo-and-adelaide-bank-rules
scopes:
- name: Bendigo and Adelaide Bank Scopes
  scope_count: 10
  slug: bendigo-and-adelaide-bank-scopes
  summary_line: 10 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.14
      facet: regulatory
      mean: 20.4
      score: 48.0
      weight: 0.15
    - against: base
      contribution: -5.4
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.03
  coverage:
    artifact_dirs: 42
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 35.6
    contract_quality: 69.1
    developer_ergonomics: 56.4
    discoverability: 67.9
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  open_source:
    applies: true
    score: 0.0
  previous_composite: 52.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 50.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: AU
      standard: cdr-banking
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 48.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bendigo-and-adelaide-bank/bendigo-and-adelaide-bank-2026-07-21T114715.png
security:
- kind: authentication
  name: Bendigo and Adelaide Bank Authentication
  slug: bendigo-and-adelaide-bank-authentication
  summary_line: none/openIdConnect/oauth2/mutualTLS · 3 schemes
- kind: domain-security
  name: Bendigo and Adelaide Bank Domain Security
  slug: bendigo-and-adelaide-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bendigo and Adelaide Bank Vulnerability Disclosure
  slug: bendigo-and-adelaide-bank-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 4
skills:
- name: browse-banking-products
  slug: bendigo-and-adelaide-bank-browse-products
  url: https://artifacts.apis.io/bendigo-and-adelaide-bank/skills/bendigo-and-adelaide-bank-browse-products.md
- name: cdr-read-account-data
  slug: bendigo-and-adelaide-bank-cdr-read-account-data
  url: https://artifacts.apis.io/bendigo-and-adelaide-bank/skills/bendigo-and-adelaide-bank-cdr-read-account-data.md
- name: up-manage-webhooks
  slug: bendigo-and-adelaide-bank-up-manage-webhooks
  url: https://artifacts.apis.io/bendigo-and-adelaide-bank/skills/bendigo-and-adelaide-bank-up-manage-webhooks.md
- name: up-review-and-categorize-transactions
  slug: bendigo-and-adelaide-bank-up-review-and-categorize-transactions
  url: https://artifacts.apis.io/bendigo-and-adelaide-bank/skills/bendigo-and-adelaide-bank-up-review-and-categorize-transactions.md
slug: bendigo-and-adelaide-bank
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Data Right
- Consumer Banking
- Australia
- Product Reference Data
website: https://www.bendigobank.com.au/
---
