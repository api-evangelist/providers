---
access_model:
  confidence: medium
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 23.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Scotiabank Agentic Access
  operation_count: 13
  slug: scotiabank-agentic-access
  summary_line: 13 operations · 6 acting
api_count: 1
apis:
- description: Enables businesses to initiate secure, one-time wire transfers between accounts in the same currency (CAD or USD), domestically within Canada and the U.S., or internationally. Uses the SWIFT GPI-enabl
  name: Wire Payments API
  slug: wire-payments
- description: Provides fast payment capabilities for business transactions via INTERAC e-Transfer for business. Customers can send up to $25,000 per transaction in real time.
  name: Real-time Payments API
  slug: real-time-payments
- description: Supports creation and submission of Electronic Funds Transfers (EFTs), including inquiring on payment and file status, deleting, updating, and recalling or reversing payments.
  name: EFT Payment API
  slug: eft-payments
- description: Provides the ability to retrieve account balance for the current day or any prior day along with enriched transaction data for the two years prior, and view a list of eligible deposit accounts.
  name: Account Balance and Transactions API
  slug: account-balance-transactions
- description: Assists clients in determining the validity of an account number's format and indicates the likelihood of account ownership match for Scotiabank accounts.
  name: Account Validation API
  slug: account-validation
- description: Provides the capability to inquire on the status of wire payments using unique reference numbers, offering real-time payment tracking powered by SWIFT GPI.
  name: Payment Track and Trace API
  slug: payment-track-trace
- baseURL: https://developer.api.scotiabank.com
  baseurl_source: spec
  description: The Account Validation API from Scotiabank — 1 operation(s) for account validation.
  name: Scotiabank Account Validation API
  slug: scotiabank-account-validation-api
- baseURL: https://developer.api.scotiabank.com
  baseurl_source: spec
  description: The Accounts API from Scotiabank — 3 operation(s) for accounts.
  name: Scotiabank Accounts API
  slug: scotiabank-accounts-api
- baseURL: https://developer.api.scotiabank.com
  baseurl_source: spec
  description: The EFT Payments API from Scotiabank — 2 operation(s) for eft payments.
  name: Scotiabank EFT Payments API
  slug: scotiabank-eft-payments-api
- baseURL: https://developer.api.scotiabank.com
  baseurl_source: spec
  description: The Payment Tracking API from Scotiabank — 1 operation(s) for payment tracking.
  name: Scotiabank Payment Tracking API
  slug: scotiabank-payment-tracking-api
- baseURL: https://developer.api.scotiabank.com
  baseurl_source: spec
  description: The Real-Time Payments API from Scotiabank — 1 operation(s) for real-time payments.
  name: Scotiabank Real-Time Payments API
  slug: scotiabank-real-time-payments-api
- baseURL: https://developer.api.scotiabank.com
  baseurl_source: spec
  description: The Request for Payment API from Scotiabank — 1 operation(s) for request for payment.
  name: Scotiabank Request for Payment API
  slug: scotiabank-request-for-payment-api
- baseURL: https://developer.api.scotiabank.com
  baseurl_source: spec
  description: The Wire Payments API from Scotiabank — 2 operation(s) for wire payments.
  name: Scotiabank Wire Payments API
  slug: scotiabank-wire-payments-api
artifact_total: 50
collections:
- collection_type: open
  name: Scotiabank Scotia TranXact APIs Account Validation API
  slug: open-scotiabank-account-validation-api
- collection_type: open
  name: Scotiabank Scotia TranXact APIs Account Validation Accounts API
  slug: open-scotiabank-accounts-api
- collection_type: open
  name: Scotiabank Scotia TranXact APIs Account Validation EFT Payments API
  slug: open-scotiabank-eft-payments-api
- collection_type: open
  name: Scotiabank Scotia TranXact APIs Account Validation Payment Tracking API
  slug: open-scotiabank-payment-tracking-api
- collection_type: open
  name: Scotiabank Scotia TranXact APIs Account Validation Real-Time Payments API
  slug: open-scotiabank-real-time-payments-api
- collection_type: open
  name: Scotiabank Scotia TranXact APIs Account Validation Request for Payment API
  slug: open-scotiabank-request-for-payment-api
- collection_type: open
  name: Scotiabank Scotia TranXact APIs
  slug: open-scotiabank-tranxact
- collection_type: open
  name: Scotiabank Scotia TranXact APIs Account Validation Wire Payments API
  slug: open-scotiabank-wire-payments-api
common:
- group: commercial
  href: https://artifacts.apis.io/scotiabank/plans/scotiabank-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scotiabank-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/scotiabank/rate-limits/scotiabank-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scotiabank-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scotiabank/finops/scotiabank-finops.yml
  title: ''
  type: FinOps
  url: finops/scotiabank-finops.yml
- group: company
  title: ''
  type: Website
  url: https://scotiabank.com
- group: other
  href: https://artifacts.apis.io/scotiabank/capabilities/scotiabank-capability-edges.yml
  title: Scotiabank Business Capability Map
  type: CapabilityMap
  url: capabilities/scotiabank-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/scotiabank/agentic-access/scotiabank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scotiabank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/scotiabank/security/scotiabank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scotiabank-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/scotiabank/authentication/scotiabank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scotiabank-authentication.yml
- group: auth
  href: https://artifacts.apis.io/scotiabank/scopes/scotiabank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/scotiabank-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scotiabank
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/scotiabank
created: '2026-05-02'
description: Scotiabank is one of Canada's leading financial institutions and a major international bank. Through its Scotia TranXact developer portal, Scotiabank provides APIs for corporate and commercial customers to integrate banking capabilities into their treasury management, ERP, and CRM systems. APIs cover wire payments, real-time payments via INTERAC e-Transfer, EFT payments, account balance and transaction data, account validation, and payment track and trace.
examples:
- key_count: 2
  name: Scotiabank Initiate Wire Payment Example
  slug: scotiabank-initiate-wire-payment-example
finops:
- has_sources: true
  method: generated
  name: Scotiabank Finops
  primary_unit: ''
  service_category: Banking
  slug: scotiabank-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scotiabank.png
json_schemas:
- name: Account
  property_count: 5
  slug: scotiabank-account
- name: AccountBalanceResponse
  property_count: 6
  slug: scotiabank-accountbalanceresponse
- name: AccountsListResponse
  property_count: 1
  slug: scotiabank-accountslistresponse
- name: AccountValidationRequest
  property_count: 4
  slug: scotiabank-accountvalidationrequest
- name: AccountValidationResponse
  property_count: 2
  slug: scotiabank-accountvalidationresponse
- name: EFTPaymentRequest
  property_count: 6
  slug: scotiabank-eftpaymentrequest
- name: EFTPaymentResponse
  property_count: 4
  slug: scotiabank-eftpaymentresponse
- name: PaymentTrackingResponse
  property_count: 4
  slug: scotiabank-paymenttrackingresponse
- name: RealtimePaymentRequest
  property_count: 4
  slug: scotiabank-realtimepaymentrequest
- name: RealtimePaymentResponse
  property_count: 3
  slug: scotiabank-realtimepaymentresponse
- name: RequestForPaymentRequest
  property_count: 4
  slug: scotiabank-requestforpaymentrequest
- name: RequestForPaymentResponse
  property_count: 3
  slug: scotiabank-requestforpaymentresponse
- name: Scotiabank Transaction
  property_count: 15
  slug: scotiabank-transaction
- name: TransactionsListResponse
  property_count: 4
  slug: scotiabank-transactionslistresponse
- name: WirePaymentRequest
  property_count: 6
  slug: scotiabank-wirepaymentrequest
- name: WirePaymentResponse
  property_count: 6
  slug: scotiabank-wirepaymentresponse
json_structures:
- name: Scotiabank Structure
  property_count: 0
  slug: scotiabank-structure
- name: Scotiabank Wire Payment Structure
  property_count: 0
  slug: scotiabank-wire-payment-structure
jsonld:
- class_count: 0
  name: Scotiabank Context
  property_count: 16
  slug: scotiabank-context
layout: provider
modified: '2026-09-16'
name: Scotiabank
nav: Providers
network: true
overview: 'Scotiabank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account Validation API, Accounts API, EFT Payments API, and 10 more. Tagged areas include Banking, Finance, Payments, Canada, and Open Banking.


  The Scotiabank catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Scotiabank''s developer surface includes authentication and 10 more developer resources.'
plans:
- name: Scotiabank Plans Pricing
  plan_count: 1
  slug: scotiabank-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 1
  name: Scotiabank Rate Limits
  slug: scotiabank-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Scotiabank — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: scotiabank-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Scotiabank API Rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 5
  slug: scotiabank-rules
scopes:
- name: Scotiabank Scopes
  scope_count: 3
  slug: scotiabank-scopes
  summary_line: 3 scopes · clientCredentials
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.17
      facet: regulatory
      mean: 20.4
      score: 21.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.68
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.9
    catalog_earned_first_party: 0.0
    catalog_gap: 61.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 69.6
    developer_ergonomics: 41.9
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 34.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/scotiabank/scotiabank-2026-06-20T193550.png
security:
- kind: authentication
  name: Scotiabank Authentication
  slug: scotiabank-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Scotiabank Domain Security
  slug: scotiabank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scotiabank
tags:
- Banking
- Finance
- Payments
- Canada
- Open Banking
website: https://scotiabank.com
---
