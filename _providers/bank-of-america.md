---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Bank of America Agentic Access
  operation_count: 11
  slug: bank-of-america-agentic-access
  summary_line: 11 operations · 2 acting
api_count: 2
apis:
- baseURL: https://api.bankofamerica.com/cashpro/v1
  baseurl_source: declared
  description: The Accounts API from Bank of America — 2 operation(s) for accounts.
  name: Bank of America Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List CashPro accounts
    question: Which checking and savings accounts does my CashPro client have?
  - id: getAccount
    intent: Get a CashPro account's balance
    question: What is the current balance of one of my CashPro accounts?
  phrasing_ops: 2
  slug: bank-of-america-accounts-api
- baseURL: https://api.bankofamerica.com/cashpro/v1
  baseurl_source: declared
  description: The Balances API from Bank of America — 1 operation(s) for balances.
  name: Bank of America Balances API
  phrasing_intents:
  - id: getAccountBalances
    intent: Get a cash account's balances
    question: What is the current and available balance of a cash account?
  phrasing_ops: 1
  slug: bank-of-america-balances-api
- baseURL: https://api.bankofamerica.com
  baseurl_source: contract
  description: Banking operations
  name: Bank of America Banking API
  phrasing_intents:
  - id: getStatus
    intent: Check the API status
    question: Is the API up and running right now?
  phrasing_ops: 1
  slug: bank-of-america-banking-api
- baseURL: https://api.bankofamerica.com/cashpro/v1
  baseurl_source: declared
  description: The Payments API from Bank of America — 2 operation(s) for payments.
  name: Bank of America Payments API
  phrasing_intents:
  - id: initiatePayment
    intent: Initiate a payment
    question: How do I send a wire or ACH payment from my account?
  - id: listPayments
    intent: List payment transactions
    question: Which payments went out between two dates?
  - id: getPayment
    intent: Get a payment's status
    question: Has my payment been processed yet?
  - id: cancelPayment
    intent: Cancel a pending payment
    question: Can I stop a payment that hasn't gone out yet?
  phrasing_ops: 4
  slug: bank-of-america-payments-api
- baseURL: https://api.bankofamerica.com/cashpro/v1
  baseurl_source: declared
  description: The Statements API from Bank of America — 2 operation(s) for statements.
  name: Bank of America Statements API
  phrasing_intents:
  - id: listStatements
    intent: List account statements
    question: Which account statements are available for download?
  - id: getStatement
    intent: Get an account statement
    question: How do I download a specific statement?
  phrasing_ops: 2
  slug: bank-of-america-statements-api
- baseURL: https://api.bankofamerica.com/cashpro/v1
  baseurl_source: declared
  description: The Transactions API from Bank of America — 1 operation(s) for transactions.
  name: Bank of America Transactions API
  phrasing_intents:
  - id: listTransactions
    intent: List transactions for an account
    question: What transactions have posted to an account this month?
  phrasing_ops: 1
  slug: bank-of-america-transactions-api
artifact_total: 96
collections:
- collection_type: open
  name: Bank of America Accounts API
  slug: open-bank-of-america-accounts-api
- collection_type: open
  name: Bank of America Accounts Balances API
  slug: open-bank-of-america-balances-api
- collection_type: open
  name: Bank of America Accounts Banking API
  slug: open-bank-of-america-banking-api
- collection_type: open
  name: Bank of America API
  slug: open-bank-of-america-bofa-api
- collection_type: open
  name: Bank of America CashPro API
  slug: open-bank-of-america-cashpro-api
- collection_type: open
  name: Bank of America Accounts Payments API
  slug: open-bank-of-america-payments-api
- collection_type: open
  name: Bank of America Accounts Statements API
  slug: open-bank-of-america-statements-api
- collection_type: open
  name: Bank of America Accounts Transactions API
  slug: open-bank-of-america-transactions-api
common:
- group: agent
  href: https://artifacts.apis.io/bank-of-america/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bank-of-america/rules/bank-of-america-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bank-of-america-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bank-of-america/rules/bank-of-america-rules.yml
  title: ''
  type: Spectral
  url: rules/bank-of-america-rules.yml
- group: design
  href: https://artifacts.apis.io/bank-of-america/rules/bank-of-america-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bank-of-america-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bank-of-america/vocabulary/bank-of-america-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bank-of-america-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bank-of-america/data-model/bank-of-america-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bank-of-america-data-model.yml
- group: design
  href: https://artifacts.apis.io/bank-of-america/errors/bank-of-america-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bank-of-america-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bank-of-america/conformance/bank-of-america-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bank-of-america-conformance.yml
- group: other
  href: https://artifacts.apis.io/bank-of-america/overlays/bank-of-america-accounts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bank-of-america-accounts-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bank-of-america/hosts/bank-of-america-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bank-of-america-hosts.yml
- group: build
  href: https://artifacts.apis.io/bank-of-america/integrations/bank-of-america-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/bank-of-america-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bank-of-america/vendors/bank-of-america-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bank-of-america-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://secure.bankofamerica.com/login/sign-in/signOnV2Screen.go?reason=securitycenter&version=21.09&screen=ProfileAndSettings:SecurityCenterHome&channel=desktop&cm_sp=MobileSecurity-_-NotAssigned-_-M1T0LT7101_YNISecurityMeter2023_YNICta
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/bank-of-america/overview
- group: commercial
  href: https://artifacts.apis.io/bank-of-america/plans/bank-of-america-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bank-of-america-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bank-of-america/rate-limits/bank-of-america-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bank-of-america-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bank-of-america/finops/bank-of-america-finops.yml
  title: ''
  type: FinOps
  url: finops/bank-of-america-finops.yml
- group: other
  href: https://artifacts.apis.io/bank-of-america/capabilities/bank-of-america-capability-edges.yml
  title: Bank of America Business Capability Map
  type: CapabilityMap
  url: capabilities/bank-of-america-capability-edges.yml
- group: operate
  title: ''
  type: Support
  url: https://www.bankofamerica.com/help/overview/
- group: agent
  href: https://artifacts.apis.io/bank-of-america/agentic-access/bank-of-america-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bank-of-america-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bank-of-america/security/bank-of-america-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bank-of-america-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bank-of-america/authentication/bank-of-america-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bank-of-america-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bank-of-america/scopes/bank-of-america-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bank-of-america-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bank-of-america
- group: company
  title: Bank of America
  type: Website
  url: https://www.bankofamerica.com/
- group: docs
  title: CashPro Developer Studio
  type: Documentation
  url: https://developer.bankofamerica.com/
- group: start
  title: Developer Portal
  type: Signup
  url: https://developer.bankofamerica.com/
- group: company
  title: Newsroom
  type: Blog
  url: https://newsroom.bankofamerica.com/
- group: commercial
  title: Digital Banking Agreement
  type: TermsOfService
  url: https://www.bankofamerica.com/online-banking/digital-banking-agreement.go
- group: design
  href: https://artifacts.apis.io/bank-of-america/rules/bank-of-america-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/bank-of-america-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bank-of-america/vocabulary/bank-of-america-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/bank-of-america-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/bank-of-america/json-ld/bank-of-america-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bank-of-america-context.jsonld
created: '2024-01-01'
description: Bank of America is a multinational investment bank and financial services holding company providing consumer banking, wealth management, corporate banking, and investment banking services worldwide. The CashPro Developer Studio provides REST APIs for corporate treasury clients to automate account management, payments, balance reporting, and statement access, supporting over 350 payment types and integration with TMS and ERP platforms.
examples:
- key_count: 8
  name: Account Example
  slug: account-example
- key_count: 4
  name: Accountlistresponse Example
  slug: accountlistresponse-example
- key_count: 6
  name: Balance Example
  slug: balance-example
- key_count: 2
  name: Balanceresponse Example
  slug: balanceresponse-example
- key_count: 6
  name: Beneficiary Example
  slug: beneficiary-example
- key_count: 4
  name: Errorresponse Example
  slug: errorresponse-example
- key_count: 4
  name: Paymentlistresponse Example
  slug: paymentlistresponse-example
- key_count: 8
  name: Paymentrequest Example
  slug: paymentrequest-example
- key_count: 10
  name: Paymentresponse Example
  slug: paymentresponse-example
- key_count: 9
  name: Statement Example
  slug: statement-example
- key_count: 2
  name: Statementlistresponse Example
  slug: statementlistresponse-example
- key_count: 10
  name: Transaction Example
  slug: transaction-example
- key_count: 4
  name: Transactionlistresponse Example
  slug: transactionlistresponse-example
features:
- description: Programmatic access to CashPro account details and metadata.
  name: Account Management
- description: Real-time ledger, available, and collected balance queries.
  name: Balance Reporting
- description: Paginated transaction history with date range filtering.
  name: Transaction History
- description: Initiate payments across 350+ payment types including ACH, wire, SWIFT, and RTP.
  name: Payment Initiation
- description: Real-time payment status monitoring and cancellation support.
  name: Payment Status Tracking
- description: Programmatic retrieval of monthly account statements.
  name: Statement Access
- description: Client credentials OAuth2 flow for secure API access.
  name: OAuth2 Security
- description: Pre-built connectors for 28+ Treasury Management and ERP platforms.
  name: TMS/ERP Integration
- description: Developer sandbox for testing and accelerated onboarding.
  name: Sandbox Environment
finops:
- has_sources: true
  method: generated
  name: Bank of America Finops
  primary_unit: transaction
  service_category: Corporate Banking / Treasury Services
  slug: bank-of-america-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bank-of-america.png
integrations:
- name: SAP
- name: Oracle
- name: Kyriba
- name: Sage Intacct
- name: Microsoft Dynamics
- name: Coupa
- name: Workday
json_schemas:
- name: Account
  property_count: 8
  slug: account
- name: AccountListResponse
  property_count: 4
  slug: accountlistresponse
- name: Balance
  property_count: 6
  slug: balance
- name: BalanceResponse
  property_count: 2
  slug: balanceresponse
- name: AccountListResponse
  property_count: 4
  slug: bank-of-america-account-list-response
- name: Account
  property_count: 8
  slug: bank-of-america-account
- name: BalanceResponse
  property_count: 2
  slug: bank-of-america-balance-response
- name: PaymentListResponse
  property_count: 4
  slug: bank-of-america-payment-list-response
- name: PaymentRequest
  property_count: 8
  slug: bank-of-america-payment-request
- name: PaymentResponse
  property_count: 10
  slug: bank-of-america-payment-response
- name: StatementListResponse
  property_count: 2
  slug: bank-of-america-statement-list-response
- name: Statement
  property_count: 9
  slug: bank-of-america-statement
- name: TransactionListResponse
  property_count: 4
  slug: bank-of-america-transaction-list-response
- name: Beneficiary
  property_count: 6
  slug: beneficiary
- name: ErrorResponse
  property_count: 4
  slug: errorresponse
- name: PaymentListResponse
  property_count: 4
  slug: paymentlistresponse
- name: PaymentRequest
  property_count: 8
  slug: paymentrequest
- name: PaymentResponse
  property_count: 10
  slug: paymentresponse
- name: Statement
  property_count: 9
  slug: statement
- name: StatementListResponse
  property_count: 2
  slug: statementlistresponse
- name: Transaction
  property_count: 10
  slug: transaction
- name: TransactionListResponse
  property_count: 4
  slug: transactionlistresponse
json_structures:
- name: Account Structure
  property_count: 0
  slug: account-structure
- name: Accountlistresponse Structure
  property_count: 0
  slug: accountlistresponse-structure
- name: Balance Structure
  property_count: 0
  slug: balance-structure
- name: Balanceresponse Structure
  property_count: 0
  slug: balanceresponse-structure
- name: Beneficiary Structure
  property_count: 0
  slug: beneficiary-structure
- name: Errorresponse Structure
  property_count: 0
  slug: errorresponse-structure
- name: Paymentlistresponse Structure
  property_count: 0
  slug: paymentlistresponse-structure
- name: Paymentrequest Structure
  property_count: 0
  slug: paymentrequest-structure
- name: Paymentresponse Structure
  property_count: 0
  slug: paymentresponse-structure
- name: Statement Structure
  property_count: 0
  slug: statement-structure
- name: Statementlistresponse Structure
  property_count: 0
  slug: statementlistresponse-structure
- name: Transaction Structure
  property_count: 0
  slug: transaction-structure
- name: Transactionlistresponse Structure
  property_count: 0
  slug: transactionlistresponse-structure
jsonld:
- class_count: 0
  name: Bank Of America Context
  property_count: 65
  slug: bank-of-america-context
layout: provider
modified: '2026-05-19'
name: Bank of America
nav: Providers
network: true
overview: 'Bank of America publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Accounts API, Balances API, Banking API, and 3 more. Tagged areas include Banking, Corporate Banking, Finance, Payments, and Treasury.


  The Bank of America catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Bank of America''s developer surface includes support, authentication, documentation, signup flow, engineering blog, and 27 more developer resources.'
plans:
- name: Bank of America Plans Pricing
  plan_count: 1
  slug: bank-of-america-plans-pricing
press:
- date: ''
  title: Bank of America reports AI-driven workforce boost as ...
  url: https://www.bizjournals.com/charlotte/news/2026/01/14/bank-of-america-bac-jobs-ai-technology-labor-work.html
- date: ''
  title: 'Broadcom''s bold AI opportunity: Bank of America resets'
  url: https://www.facebook.com/sacramentobee/posts/broadcoms-bold-ai-opportunity-bank-of-america-resets-expectations/1386850996819716/
- date: ''
  title: Bank Of America Bets Big On AI With $4 Billion Investment ...
  url: https://www.benzinga.com/tech/25/04/44878856/bank-of-america-bets-big-on-ai-with-4-billion-investment-and-its-already-paying-off
- date: ''
  title: Bank of America AI CashPro Forecasting saves ...
  url: https://www.stocktitan.net/news/BAC/bof-a-s-ai-solution-cash-pro-forecasting-tm-helps-clients-navigate-xglvcv7x13mx.html
- date: ''
  title: Bank of America's Moynihan Says AI's Economic Benefit Is ' ...
  url: https://www.bloomberg.com/news/articles/2025-12-22/bofa-s-moynihan-says-ai-s-economic-benefit-is-kicking-in-more
random_paper: 37
rate_limits:
- limit_count: 1
  name: Bank of America Rate Limits
  slug: bank-of-america-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Bank of America — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: bank-of-america-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Bank of America API Rules
  rule_count: 68
  severity_counts:
    error: 63
    hint: 0
    info: 3
    warn: 2
  slug: bank-of-america-rules
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Bank of America API Rules
  rule_count: 24
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 13
  slug: bank-of-america-spectral-rules
scopes:
- name: Bank of America Scopes
  scope_count: 4
  slug: bank-of-america-scopes
  summary_line: 4 scopes · clientCredentials
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.75
      facet: regulatory
      mean: 20.4
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.62
  coverage:
    artifact_dirs: 33
    catalog_earned: 70.0
    catalog_earned_first_party: 0.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 31.8
    contract_quality: 70.9
    developer_ergonomics: 19.2
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bank-of-america/bank-of-america-2026-06-20T172951.png
security:
- kind: authentication
  name: Bank of America Authentication
  slug: bank-of-america-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Bank of America Domain Security
  slug: bank-of-america-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: bank-of-america-payments-create-and-check
  slug: bank-of-america-payments-create-and-check
  url: https://artifacts.apis.io/bank-of-america/skills/bank-of-america-payments-create-and-check.md
slug: bank-of-america
tags:
- Banking
- Corporate Banking
- Finance
- Payments
- Treasury
- Cash Pro
- Fortune 100
- Consumer Banking
use_cases:
- description: Automate daily cash positioning, balance reporting, and payment workflows.
  name: Treasury Automation
- description: Connect SAP, Oracle, or other ERP systems to Bank of America CashPro.
  name: ERP Integration
- description: Centralize payment initiation across ACH, wire, SWIFT, and real-time payment rails.
  name: Payments Hub
- description: Real-time visibility into global account balances for liquidity decisions.
  name: Liquidity Management
- description: Automated transaction download for account reconciliation workflows.
  name: Reconciliation
- description: Sweep and concentration account management via API.
  name: Cash Concentration
website: https://www.bankofamerica.com/
---
