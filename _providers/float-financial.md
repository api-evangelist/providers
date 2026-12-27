---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 31.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.floatfinancial.com
  baseurl_source: declared
  description: The Account Transactions API from Float Financial — 2 operation(s) for account transactions.
  name: Float Financial Account Transactions API
  phrasing_intents:
  - id: getAccountTransactions
    intent: List an account's transactions
    question: How do I see the transactions on a Float account?
  - id: getAccountTransactionByTransactionId
    intent: Get one account transaction
    question: How do I look up a single transaction on an account?
  phrasing_ops: 2
  slug: float-financial-account-transactions-api
- baseURL: https://api.floatfinancial.com
  baseurl_source: declared
  description: The Accounting Connections API from Float Financial — 2 operation(s) for accounting connections.
  name: Float Financial Accounting Connections API
  phrasing_intents:
  - id: getAccountingConnections
    intent: List accounting connections
    question: Which accounting software connections are set up for my business?
  - id: createAccountingConnection
    intent: Connect an accounting system
    question: How do I connect my accounting software to Float?
  - id: updateAccountingConnection
    intent: Rename an accounting connection
    question: Can I rename an existing accounting connection?
  - id: deleteAccountingConnection
    intent: Disconnect an accounting connection
    question: How do I disconnect an accounting system from Float?
  phrasing_ops: 4
  slug: float-financial-accounting-connections-api
- baseURL: https://api.floatfinancial.com
  baseurl_source: declared
  description: The Accounts API from Float Financial — 2 operation(s) for accounts.
  name: Float Financial Accounts API
  phrasing_intents:
  - id: getAccounts
    intent: List accounts
    question: Which accounts have I set up in Float?
  - id: getAccountById
    intent: Get an account
    question: Can I look up one account by its ID?
  phrasing_ops: 2
  slug: float-financial-accounts-api
- baseURL: https://api.floatfinancial.com
  baseurl_source: declared
  description: The Approval Policies API from Float Financial — 2 operation(s) for approval policies.
  name: Float Financial Approval Policies API
  phrasing_intents:
  - id: getApprovalPolicies
    intent: List approval policies
    question: Which approval policies exist for my Float account?
  - id: getApprovalPolicyById
    intent: Get an approval policy
    question: How do I look up one approval policy by ID?
  phrasing_ops: 2
  slug: float-financial-approval-policies-api
- baseURL: https://api.floatfinancial.com
  baseurl_source: declared
  description: The Bill Attachments API from Float Financial — 2 operation(s) for bill attachments.
  name: Float Financial Bill Attachments API
  phrasing_intents:
  - id: getBillAttachments
    intent: List attachments on a bill
    question: What attachments have been uploaded to a bill?
  - id: getBillAttachmentById
    intent: Get one bill attachment
    question: How do I fetch a single attachment on a bill?
  phrasing_ops: 2
  slug: float-financial-bill-attachments-api
- baseURL: https://api.floatfinancial.com
  baseurl_source: declared
  description: The Bills API from Float Financial — 3 operation(s) for bills.
  name: Float Financial Bills API
  phrasing_intents:
  - id: getBills
    intent: List bills
    question: How do I list bills that were created within a date range?
  - id: patchBills
    intent: Update many bills at once
    question: Can I change the status of several bills in one request?
  - id: getBillById
    intent: Retrieve a bill
    question: What is the status of one bill?
  - id: patchBill
    intent: Update a bill's status
    question: How do I mark a single bill as paid?
  - id: markBillAsSynced
    intent: Mark a bill as synced
    question: How do I tell Float a bill was synced to my accounting system?
  phrasing_ops: 5
  slug: float-financial-bills-api
- baseURL: https://api.floatfinancial.com
  baseurl_source: declared
  description: The Card Limits API from Float Financial — 2 operation(s) for card limits.
  name: Float Financial Card Limits API
  phrasing_intents:
  - id: getCardLimits
    intent: List card spending limits
    question: What spending limits are set on my cards?
  - id: createCardLimit
    intent: Set a card spending limit
    question: How do I cap how much a card can spend?
  - id: getCardLimitById
    intent: Get one card limit
    question: What amount and expiry does a specific card limit have?
  phrasing_ops: 3
  slug: float-financial-card-limits-api
- baseURL: https://api.floatfinancial.com
  baseurl_source: declared
  description: The Card Transactions API from Float Financial — 2 operation(s) for card transactions.
  name: Float Financial Card Transactions API
  phrasing_intents:
  - id: getTransactions
    intent: List card transactions
    question: Which card transactions are still in review?
  - id: patchTransactions
    intent: Update several card transactions
    question: How do I change the status of a batch of card transactions?
  - id: getTransactionById
    intent: Get a card transaction
    question: What are the details of one card transaction?
  - id: patchTransaction
    intent: Update a card transaction
    question: Can I change the posting date type of a card transaction?
  phrasing_ops: 4
  slug: float-financial-card-transactions-api
- baseURL: https://api.floatfinancial.com
  baseurl_source: declared
  description: The Cards API from Float Financial — 2 operation(s) for cards.
  name: Float Financial Cards API
  phrasing_intents:
  - id: getCards
    intent: List cards
    question: Which cards have been created recently?
  - id: createCard
    intent: Create a card
    question: How do I create a new card for a user?
  - id: getCardById
    intent: Retrieve a card
    question: What limits and vendor does a specific card have?
  phrasing_ops: 3
  slug: float-financial-cards-api
- baseURL: https://api.floatfinancial.com
  baseurl_source: declared
  description: The Custom Fields API from Float Financial — 4 operation(s) for custom fields.
  name: Float Financial Custom Fields API
  phrasing_intents:
  - id: getCustomFields
    intent: List custom fields
    question: What custom fields have been added to Float?
  - id: createCustomFields
    intent: Create custom fields
    question: How do I add new custom fields to Float?
  - id: deleteCustomFields
    intent: Delete all custom fields
    question: How do I remove every custom field at once?
  - id: getCustomFieldById
    intent: Get a custom field
    question: What are the details of one custom field?
  - id: updateCustomField
    intent: Rename or relabel a custom field
    question: How do I rename an existing custom field?
  - id: deleteCustomFieldById
    intent: Delete a custom field
    question: How do I delete a single custom field?
  - id: createCustomFieldOptions
    intent: Add options to a custom field
    question: How do I add choices to a custom field?
  - id: updateCustomFieldOption
    intent: Rename or hide a custom field option
    question: How do I rename a choice on a custom field?
  phrasing_ops: 9
  slug: float-financial-custom-fields-api
- baseURL: https://api.floatfinancial.com
  baseurl_source: declared
  description: The GL Codes API from Float Financial — 2 operation(s) for gl codes.
  name: Float Financial GL Codes API
  phrasing_intents:
  - id: getGLCodes
    intent: List general ledger codes
    question: What general ledger codes exist in Float?
  - id: createGLCodes
    intent: Create general ledger codes
    question: How do I bulk import new general ledger codes?
  - id: getGLCodeById
    intent: Get a general ledger code
    question: What are the details of one GL code?
  - id: updateGLCode
    intent: Update a general ledger code
    question: How do I change the account number on an existing GL code?
  phrasing_ops: 4
  slug: float-financial-gl-codes-api
- baseURL: https://api.floatfinancial.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Meta API from Float Financial — 1 operation(s) for meta.
  name: Float Financial Meta API
  phrasing_intents:
  - id: getOpenAPI
    intent: Get the Float API OpenAPI schema
    question: Where is the OpenAPI schema for the Float API?
  phrasing_ops: 1
  slug: float-financial-meta-api
- baseURL: https://api.floatfinancial.com
  baseurl_source: declared
  description: The Payments API from Float Financial — 2 operation(s) for payments.
  name: Float Financial Payments API
  phrasing_intents:
  - id: getPayments
    intent: List payments
    question: Which payments have been processed in the last day?
  - id: getPaymentById
    intent: Get a payment
    question: What are the details of one payment?
  phrasing_ops: 2
  slug: float-financial-payments-api
- baseURL: https://api.floatfinancial.com
  baseurl_source: declared
  description: The Receipts API from Float Financial — 2 operation(s) for receipts.
  name: Float Financial Receipts API
  phrasing_intents:
  - id: getReceipts
    intent: List all receipts
    question: Which receipts have been issued across my Float account?
  - id: getReceiptById
    intent: Get a receipt by ID
    question: How do I fetch one receipt when I know its ID?
  phrasing_ops: 2
  slug: float-financial-receipts-api
- baseURL: https://api.floatfinancial.com
  baseurl_source: declared
  description: The Reimbursements API from Float Financial — 3 operation(s) for reimbursements.
  name: Float Financial Reimbursements API
  phrasing_intents:
  - id: getReimbursements
    intent: List reimbursement reports
    question: Which employee reimbursements were submitted this month?
  - id: patchReimbursements
    intent: Update several reimbursements at once
    question: Can I mark a batch of reimbursements as paid in one request?
  - id: getReimbursement
    intent: Retrieve one reimbursement report
    question: What are the details of a specific reimbursement?
  - id: patchReimbursement
    intent: Mark a reimbursement as paid or change its posting date
    question: How do I mark a single reimbursement as paid?
  - id: markReimbursementAsSynced
    intent: Mark a reimbursement as synced to an external system
    question: How do I tell Float a reimbursement was posted to the accounting system?
  phrasing_ops: 5
  slug: float-financial-reimbursements-api
- baseURL: https://api.floatfinancial.com
  baseurl_source: declared
  description: The Submission Policies API from Float Financial — 2 operation(s) for submission policies.
  name: Float Financial Submission Policies API
  phrasing_intents:
  - id: getSubmissionPolicies
    intent: List submission policies
    question: What submission policies are available for my account?
  - id: getSubmissionPolicyById
    intent: Get a submission policy
    question: How do I look up one submission policy by its ID?
  phrasing_ops: 2
  slug: float-financial-submission-policies-api
- baseURL: https://api.floatfinancial.com
  baseurl_source: declared
  description: The Subsidiaries API from Float Financial — 2 operation(s) for subsidiaries.
  name: Float Financial Subsidiaries API
  phrasing_intents:
  - id: getSubsidiaries
    intent: List subsidiaries
    question: Which subsidiaries does Float have?
  - id: getSubsidiaryById
    intent: Get a subsidiary
    question: How do I look up one subsidiary by ID?
  phrasing_ops: 2
  slug: float-financial-subsidiaries-api
- baseURL: https://api.floatfinancial.com
  baseurl_source: declared
  description: The Tax Codes API from Float Financial — 2 operation(s) for tax codes.
  name: Float Financial Tax Codes API
  phrasing_intents:
  - id: getTaxCodes
    intent: List tax codes
    question: What tax codes are set up in my Float account?
  - id: createTaxCodes
    intent: Create tax codes
    question: How do I add new tax codes to Float?
  - id: getTaxCodeById
    intent: Retrieve a tax code
    question: What are the components of one tax code?
  - id: updateTaxCode
    intent: Update a tax code
    question: Can I change the name or external ID of a tax code?
  - id: deleteTaxCodeById
    intent: Delete a tax code
    question: How do I remove a tax code I no longer use?
  phrasing_ops: 5
  slug: float-financial-tax-codes-api
- baseURL: https://api.floatfinancial.com
  baseurl_source: declared
  description: The Tax Components API from Float Financial — 1 operation(s) for tax components.
  name: Float Financial Tax Components API
  phrasing_intents:
  - id: tax_components_retrieve
    intent: List tax components
    question: What tax components are available?
  phrasing_ops: 1
  slug: float-financial-tax-components-api
- baseURL: https://api.floatfinancial.com
  baseurl_source: declared
  description: The Teams API from Float Financial — 2 operation(s) for teams.
  name: Float Financial Teams API
  phrasing_intents:
  - id: getTeams
    intent: List teams
    question: Which teams exist in Float?
  - id: getTeamById
    intent: Get a team
    question: How do I look up one team by ID?
  phrasing_ops: 2
  slug: float-financial-teams-api
- baseURL: https://api.floatfinancial.com
  baseurl_source: declared
  description: The Users API from Float Financial — 2 operation(s) for users.
  name: Float Financial Users API
  phrasing_intents:
  - id: getUsers
    intent: List users
    question: How do I list all users in the system?
  - id: createUser
    intent: Create a user
    question: How do I add a new employee to the system?
  - id: getUserById
    intent: Retrieve a user
    question: How do I look up one user by ID?
  phrasing_ops: 3
  slug: float-financial-users-api
- baseURL: https://api.floatfinancial.com
  baseurl_source: declared
  description: The Vendors API from Float Financial — 2 operation(s) for vendors.
  name: Float Financial Vendors API
  phrasing_intents:
  - id: getVendors
    intent: List vendors
    question: Which vendors have been added to Float recently?
  - id: createVendors
    intent: Create vendors
    question: How do I add new vendors to Float?
  - id: getVendorById
    intent: Retrieve a vendor
    question: How do I look up one vendor by ID?
  - id: patchVendor
    intent: Update a vendor
    question: How do I rename an existing vendor?
  phrasing_ops: 4
  slug: float-financial-vendors-api
- baseURL: https://api.floatfinancial.com
  baseurl_source: declared
  description: The Webhooks API from Float Financial — 1 operation(s) for webhooks.
  name: Float Financial Webhooks API
  phrasing_intents:
  - id: getWebhookSubscriptions
    intent: List webhook subscriptions
    question: Which webhook subscriptions are set up to receive card transaction events?
  - id: createWebhookSubscription
    intent: Subscribe a URL to card transaction events
    question: How do I get card transaction events sent to my own HTTPS endpoint?
  phrasing_ops: 2
  slug: float-financial-webhooks-api
artifact_total: 36
asyncapis:
- description: ''
  name: Float Financial Webhooks
  slug: float-financial-webhooks
common:
- group: other
  href: https://artifacts.apis.io/float-financial/capabilities/float-financial-capability-edges.yml
  title: Float Financial Business Capability Map
  type: CapabilityMap
  url: capabilities/float-financial-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/float-financial/security/float-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/float-financial-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/float-financial/authentication/float-financial-authentication.yml
  title: ''
  type: Authentication
  url: authentication/float-financial-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://floatfinancial.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.floatfinancial.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.floatfinancial.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.floatfinancial.com/reference/gettransactions
- group: start
  title: ''
  type: GettingStarted
  url: https://help.floatfinancial.com/hc/en-us/articles/38048585600404-Get-Started-with-Float-s-Public-API
- group: operate
  title: ''
  type: Support
  url: https://help.floatfinancial.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://floatfinancial.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/floatfinancial
- group: commercial
  title: ''
  type: Pricing
  url: https://floatfinancial.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.floatfinancial.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.floatfinancial.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://floatfinancial.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://floatfinancial.com/legal#float-financial-solutions-privacy-policy
- group: auth
  href: https://artifacts.apis.io/float-financial/security/float-financial-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/float-financial-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/float-financial/conformance/float-financial-conformance.yml
  title: ''
  type: Compliance
  url: conformance/float-financial-conformance.yml
- group: design
  href: https://artifacts.apis.io/float-financial/conformance/float-financial-conformance.yml
  title: ''
  type: Conformance
  url: conformance/float-financial-conformance.yml
- group: auth
  href: https://artifacts.apis.io/float-financial/security/float-financial-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/float-financial-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/float-financial/security/float-financial-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/float-financial-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/float-financial/llms/float-financial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/float-financial-llms.txt
- group: build
  href: https://artifacts.apis.io/float-financial/packages/float-financial-packages.yml
  title: ''
  type: Packages
  url: packages/float-financial-packages.yml
- group: design
  href: https://artifacts.apis.io/float-financial/conventions/float-financial-conventions.yml
  title: ''
  type: Conventions
  url: conventions/float-financial-conventions.yml
- group: design
  href: https://artifacts.apis.io/float-financial/conventions/float-financial-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/float-financial-conventions.yml
- group: design
  href: https://artifacts.apis.io/float-financial/errors/float-financial-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/float-financial-problem-types.yml
- group: design
  href: https://artifacts.apis.io/float-financial/lifecycle/float-financial-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/float-financial-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/float-financial/changelog/float-financial-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/float-financial-changelog.yml
- group: design
  href: https://artifacts.apis.io/float-financial/data-model/float-financial-data-model.yml
  title: ''
  type: DataModel
  url: data-model/float-financial-data-model.yml
- group: design
  href: https://artifacts.apis.io/float-financial/asyncapi/float-financial-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/float-financial-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/float-financial/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/float-financial/overlays/float-financial-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/float-financial-openapi-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/float-financial/plans/float-financial-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/float-financial-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/float-financial/rate-limits/float-financial-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/float-financial-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/float-financial/terms/float-financial-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/float-financial-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/float-financial/privacy/float-financial-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/float-financial-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/float-financial/compliance/float-financial-compliance.yml
  title: ''
  type: Attestations
  url: compliance/float-financial-compliance.yml
- group: other
  href: https://artifacts.apis.io/float-financial/eligibility/float-financial-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/float-financial-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/float-financial/data-license/float-financial-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/float-financial-data-license.yml
created: '2026-08-16'
description: Float Financial Solutions Inc. is a Toronto-based Canadian business finance platform combining corporate charge cards, high-yield business accounts, expense management, accounts payable / bill pay, employee reimbursements and multi-currency FX into one spend management product for Canadian companies. Founded in 2019 and used by thousands of Canadian businesses, Float publishes a REST "Float Public API" at api.floatfinancial.com that exposes card and account transactions, cards and card limits, bills and bill attachments, payments, reimbursements, receipts, vendors, GL codes, tax codes and components, custom fields, subsidiaries, teams, users, approval and submission policies, accounting connections and webhook subscriptions — designed primarily for finance teams building custom accounting/ERP integrations where Float's packaged QuickBooks Online, Xero and NetSuite connectors do not fit.
finops:
- has_sources: true
  method: derived
  name: Float Financial Finops
  primary_unit: user
  service_category: ''
  slug: float-financial-finops
  template: false
image: https://floatfinancial.com/favicon.ico
layout: provider
modified: '2026-08-16'
name: Float Financial
nav: Providers
network: true
overview: 'Float Financial publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Account Transactions API, Accounting Connections API, Accounts API, and 20 more. Tagged areas include Spend Management, Corporate Cards, Expense Management, Accounts Payable, and Bill Pay.


  The Float Financial catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Float Financial''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: Float Financial Plans Pricing
  plan_count: 3
  slug: float-financial-plans-pricing
- name: Float Financial Price Estimates
  plan_count: 0
  slug: float-financial-price-estimates
random_paper: 32
rate_limits:
- limit_count: 0
  name: Float Financial Rate Limits
  slug: float-financial-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Float Financial API Rules
  rule_count: 53
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 12
  slug: float-financial-rules
score:
  band: strong
  composite: 62.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 19.5
      score: 32.5
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 56.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.06
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 31.8
    contract_quality: 59.0
    developer_ergonomics: 44.8
    discoverability: 73.2
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 62.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 32.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/float-financial/float-financial-2026-08-17T080932.png
security:
- kind: authentication
  name: Float Financial Authentication
  slug: float-financial-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Float Financial Domain Security
  slug: float-financial-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Float Financial Vulnerability Disclosure
  slug: float-financial-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Float Financial Trust Center
  slug: float-financial-trust-center
  summary_line: SOC 2 Type 2, PCI DSS
skill_count: 3
skills:
- name: float-financial-accounting-sync
  slug: float-financial-accounting-sync
  url: https://artifacts.apis.io/float-financial/skills/float-financial-accounting-sync.md
- name: float-financial-spend-reporting
  slug: float-financial-spend-reporting
  url: https://artifacts.apis.io/float-financial/skills/float-financial-spend-reporting.md
- name: float-financial-webhook-consumer
  slug: float-financial-webhook-consumer
  url: https://artifacts.apis.io/float-financial/skills/float-financial-webhook-consumer.md
slug: float-financial
tags:
- Spend Management
- Corporate Cards
- Expense Management
- Accounts Payable
- Bill Pay
- Reimbursement
- Business Banking
- Accounting Integration
- Fintech
- Canada
- Payments
- ERP Integration
website: https://floatfinancial.com/
---
