---
access_model:
  confidence: medium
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
  - security
  - '{''url'': ''https://www.bnymellon.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.bny.com/corporate/global/en.html — a different registrable domain (bnymellon.com -> bny.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: BNY Mellon Agentic Access
  operation_count: 9
  slug: bank-of-new-york-mellon-agentic-access
  summary_line: 9 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.bnymellon.com/treasury/v4
  baseurl_source: declared
  description: The Accounts API from BNY Mellon — 2 operation(s) for accounts.
  name: BNY Mellon Accounts API
  slug: bank-of-new-york-mellon-accounts-api
- baseURL: https://api.bnymellon.com/treasury/v4
  baseurl_source: declared
  description: The Balances API from BNY Mellon — 1 operation(s) for balances.
  name: BNY Mellon Balances API
  slug: bank-of-new-york-mellon-balances-api
- baseURL: https://api.bnymellon.com/treasury/v4
  baseurl_source: declared
  description: The Funds Transfers API from BNY Mellon — 2 operation(s) for funds transfers.
  name: BNY Mellon Funds Transfers API
  slug: bank-of-new-york-mellon-funds-transfers-api
- baseURL: https://api.bnymellon.com/treasury/v4
  baseurl_source: declared
  description: The Payments API from BNY Mellon — 2 operation(s) for payments.
  name: BNY Mellon Payments API
  slug: bank-of-new-york-mellon-payments-api
- baseURL: https://api.bnymellon.com/treasury/v4
  baseurl_source: declared
  description: The Transactions API from BNY Mellon — 1 operation(s) for transactions.
  name: BNY Mellon Transactions API
  slug: bank-of-new-york-mellon-transactions-api
artifact_total: 79
collections:
- collection_type: open
  name: BNY Mellon Treasury Services Accounts API
  slug: open-bank-of-new-york-mellon-accounts-api
- collection_type: open
  name: BNY Mellon Treasury Services Accounts Balances API
  slug: open-bank-of-new-york-mellon-balances-api
- collection_type: open
  name: BNY Mellon Treasury Services Accounts Funds Transfers API
  slug: open-bank-of-new-york-mellon-funds-transfers-api
- collection_type: open
  name: BNY Mellon Treasury Services Accounts Payments API
  slug: open-bank-of-new-york-mellon-payments-api
- collection_type: open
  name: BNY Mellon Treasury Services Accounts Transactions API
  slug: open-bank-of-new-york-mellon-transactions-api
- collection_type: open
  name: BNY Mellon Treasury Services API
  slug: open-bny-mellon-treasury-services-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/bny-mellon/overview
- group: commercial
  href: https://artifacts.apis.io/bank-of-new-york-mellon/plans/bank-of-new-york-mellon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bank-of-new-york-mellon-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bank-of-new-york-mellon/rate-limits/bank-of-new-york-mellon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bank-of-new-york-mellon-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bank-of-new-york-mellon/finops/bank-of-new-york-mellon-finops.yml
  title: ''
  type: FinOps
  url: finops/bank-of-new-york-mellon-finops.yml
- group: other
  href: https://artifacts.apis.io/bank-of-new-york-mellon/capabilities/bank-of-new-york-mellon-capability-edges.yml
  title: BNY Mellon Business Capability Map
  type: CapabilityMap
  url: capabilities/bank-of-new-york-mellon-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bank-of-new-york-mellon/agentic-access/bank-of-new-york-mellon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bank-of-new-york-mellon-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bank-of-new-york-mellon/security/bank-of-new-york-mellon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bank-of-new-york-mellon-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bank-of-new-york-mellon/authentication/bank-of-new-york-mellon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bank-of-new-york-mellon-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bank-of-new-york-mellon/scopes/bank-of-new-york-mellon-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bank-of-new-york-mellon-scopes.yml
- group: company
  title: ''
  type: Blog
  url: https://www.bny.com/corporate/global/en/insights.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BNYMellon
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bny-mellon
- group: company
  title: BNY Mellon
  type: Website
  url: https://www.bnymellon.com/
- group: docs
  title: Treasury API Central
  type: Documentation
  url: https://marketplace.bnymellon.com/treasury/api-central/
- group: docs
  title: BNY Developer Marketplace
  type: Documentation
  url: https://developer.bny.com/app/
- group: commercial
  title: Privacy Notice
  type: PrivacyPolicy
  url: https://www.bnymellon.com/us/en/disclaimers/privacy-notice.html
- group: design
  href: https://artifacts.apis.io/bank-of-new-york-mellon/rules/bny-mellon-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/bny-mellon-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bank-of-new-york-mellon/vocabulary/bny-mellon-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/bny-mellon-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/bank-of-new-york-mellon/json-ld/bny-mellon-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bny-mellon-context.jsonld
created: '2024-01-01'
description: BNY Mellon is a global investments company providing asset servicing, asset management, wealth management, treasury services, and clearance and collateral management for institutions and individuals. The BNY Mellon Marketplace (marketplace.bnymellon.com) and developer portal (developer.bny.com) provide Treasury Services APIs for corporate clients to automate payments, account management, balance reporting, and funds transfers.
examples:
- key_count: 7
  name: Account Example
  slug: account-example
- key_count: 2
  name: Accountlistresponse Example
  slug: accountlistresponse-example
- key_count: 7
  name: Balance Example
  slug: balance-example
- key_count: 2
  name: Balanceresponse Example
  slug: balanceresponse-example
- key_count: 4
  name: Errorresponse Example
  slug: errorresponse-example
- key_count: 7
  name: Fundstransferrequest Example
  slug: fundstransferrequest-example
- key_count: 9
  name: Fundstransferresponse Example
  slug: fundstransferresponse-example
- key_count: 2
  name: Paymentlistresponse Example
  slug: paymentlistresponse-example
- key_count: 11
  name: Paymentrequest Example
  slug: paymentrequest-example
- key_count: 9
  name: Paymentresponse Example
  slug: paymentresponse-example
- key_count: 10
  name: Transaction Example
  slug: transaction-example
- key_count: 3
  name: Transactionlistresponse Example
  slug: transactionlistresponse-example
features:
- description: Access institutional account details and metadata.
  name: Account Management
- description: Real-time and intraday account balance queries.
  name: Balance Reporting
- description: Detailed transaction history with date range filtering.
  name: Transaction History
- description: Initiate wire, ACH, SWIFT, and CHIPS payments globally.
  name: Payment Initiation
- description: Internal account-to-account funds transfer management.
  name: Funds Transfers
- description: Client credentials OAuth2 flow for secure API access.
  name: OAuth2 Security
- description: UAT sandbox for developer testing and integration validation.
  name: Sandbox Environment
- description: Support for payments and balances across multiple currencies.
  name: Multi-Currency
finops:
- has_sources: false
  method: generated
  name: BNY Mellon Finops
  primary_unit: request
  service_category: API
  slug: bank-of-new-york-mellon-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bank-of-new-york-mellon.png
integrations:
- name: SAP
- name: Oracle
- name: Kyriba
- name: FIS Quantum
- name: ION Treasury
- name: Workday
- name: Reval
json_schemas:
- name: Account
  property_count: 7
  slug: account
- name: AccountListResponse
  property_count: 2
  slug: accountlistresponse
- name: Balance
  property_count: 7
  slug: balance
- name: BalanceResponse
  property_count: 2
  slug: balanceresponse
- name: ErrorResponse
  property_count: 4
  slug: errorresponse
- name: FundsTransferRequest
  property_count: 7
  slug: fundstransferrequest
- name: FundsTransferResponse
  property_count: 9
  slug: fundstransferresponse
- name: PaymentListResponse
  property_count: 2
  slug: paymentlistresponse
- name: PaymentRequest
  property_count: 11
  slug: paymentrequest
- name: PaymentResponse
  property_count: 9
  slug: paymentresponse
- name: Transaction
  property_count: 10
  slug: transaction
- name: TransactionListResponse
  property_count: 3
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
- name: Errorresponse Structure
  property_count: 0
  slug: errorresponse-structure
- name: Fundstransferrequest Structure
  property_count: 0
  slug: fundstransferrequest-structure
- name: Fundstransferresponse Structure
  property_count: 0
  slug: fundstransferresponse-structure
- name: Paymentlistresponse Structure
  property_count: 0
  slug: paymentlistresponse-structure
- name: Paymentrequest Structure
  property_count: 0
  slug: paymentrequest-structure
- name: Paymentresponse Structure
  property_count: 0
  slug: paymentresponse-structure
- name: Transaction Structure
  property_count: 0
  slug: transaction-structure
- name: Transactionlistresponse Structure
  property_count: 0
  slug: transactionlistresponse-structure
jsonld:
- class_count: 0
  name: Bny Mellon Context
  property_count: 54
  slug: bny-mellon-context
layout: provider
modified: '2026-05-19'
name: BNY Mellon
nav: Providers
network: true
overview: 'BNY Mellon publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Accounts API, Balances API, Funds Transfers API, and 2 more. Tagged areas include Asset Servicing, Banking, Institutional Banking, Payments, and Treasury.


  The BNY Mellon catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  BNY Mellon''s developer surface includes authentication, engineering blog, documentation, and 16 more developer resources.'
plans:
- name: BNY Mellon Plans Pricing
  plan_count: 3
  slug: bank-of-new-york-mellon-plans-pricing
press:
- date: ''
  title: BNY, America's Oldest Bank, Signs Multiyear Deal With ...
  url: https://www.wsj.com/articles/bny-americas-oldest-bank-signs-multiyear-deal-with-openai-74987d1d
- date: ''
  title: BNY signs multiyear deal with OpenAI for AI tools
  url: https://www.linkedin.com/posts/isabelle-bousquette_my-latest-in-todays-print-edition-of-the-activity-7301076608004640768-Jybu
- date: ''
  title: BNY Mellon is all-in on digital
  url: https://www.americanbanker.com/news/bny-mellon-is-all-in-on-digital
- date: ''
  title: BNY embraces role on small lenders' AI journey
  url: https://www.bankingdive.com/news/bny-ai-community-banks-initiative-razzaque/811224/
- date: ''
  title: BNY Shares Jump 65% As AI Hiring Push Accelerates
  url: https://finance.yahoo.com/sectors/technology/articles/bny-shares-jump-65-ai-115004909.html
random_paper: 35
rate_limits:
- limit_count: 5
  name: BNY Mellon Rate Limits
  slug: bank-of-new-york-mellon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: BNY Mellon — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: bank-of-new-york-mellon-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: BNY Mellon API Rules
  rule_count: 11
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 9
  slug: bank-of-new-york-mellon-spectral-rules
- authorship: unmarked
  effective_rule_count: 16
  extends: []
  name: BNY Mellon — bny mellon rules
  rule_count: 16
  severity_counts:
    error: 10
    hint: 0
    info: 0
    warn: 6
  slug: bny-mellon-spectral-rules
scopes:
- name: BNY Mellon Scopes
  scope_count: 5
  slug: bank-of-new-york-mellon-scopes
  summary_line: 5 scopes · clientCredentials
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 20.4
      score: 20.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.24
  coverage:
    artifact_dirs: 23
    catalog_earned: 60.0
    catalog_earned_first_party: 0.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 57.3
    developer_ergonomics: 24.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 31.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bank-of-new-york-mellon/bank-of-new-york-mellon-2026-06-20T172950.png
security:
- kind: authentication
  name: BNY Mellon Authentication
  slug: bank-of-new-york-mellon-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: BNY Mellon Domain Security
  slug: bank-of-new-york-mellon-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bank-of-new-york-mellon
tags:
- Asset Servicing
- Banking
- Institutional Banking
- Payments
- Treasury
- Wire Transfers
- Fortune 500
use_cases:
- description: Automate daily cash positioning, balance queries, and payment workflows.
  name: Treasury Automation
- description: Initiate global wire, ACH, and SWIFT payments programmatically.
  name: Payment Processing
- description: Real-time account balance visibility for institutional liquidity decisions.
  name: Liquidity Management
- description: Automated transaction downloads for reconciliation and reporting.
  name: Reconciliation
- description: Connect SAP, Oracle, and other ERP/TMS systems to BNY Mellon treasury APIs.
  name: ERP Integration
- description: Integrate treasury APIs into asset servicing and custody workflows.
  name: Custody Operations
website: https://www.bnymellon.com/
---
