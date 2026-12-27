---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Mono Agentic Access
  operation_count: 30
  slug: mono-co-agentic-access
  summary_line: 30 operations · 9 acting
api_count: 6
apis:
- baseURL: https://api.withmono.com
  baseurl_source: declared
  description: Account details and balance for a linked account.
  name: Mono Account Information API
  slug: mono-co-account-information-api
- baseURL: https://api.withmono.com
  baseurl_source: declared
  description: Initiate Connect account linking and exchange a code for an account id.
  name: Mono Account Linking API
  slug: mono-co-account-linking-api
- baseURL: https://api.withmono.com
  baseurl_source: declared
  description: Customers, mandates, balance inquiry, and recurring debits.
  name: Mono Direct Debit API
  slug: mono-co-direct-debit-api
- baseURL: https://api.withmono.com
  baseurl_source: declared
  description: One-time bank-to-bank payments.
  name: Mono DirectPay API
  slug: mono-co-directpay-api
- baseURL: https://api.withmono.com
  baseurl_source: declared
  description: Identity verification and income signals for a linked account.
  name: Mono Identity and Income API
  slug: mono-co-identity-and-income-api
- baseURL: https://api.withmono.com
  baseurl_source: declared
  description: Transactions and bank statements for a linked account.
  name: Mono Transactions and Statements API
  slug: mono-co-transactions-and-statements-api
- baseURL: https://api.withmono.com
  baseurl_source: declared
  description: Affordability and credit-decisioning analysis.
  name: Mono Creditworthiness API
  slug: mono-co-creditworthiness-api
- baseURL: https://api.withmono.com
  baseurl_source: declared
  description: Read financial data from a linked account.
  name: Mono Financial Data API
  slug: mono-co-financial-data-api
- baseURL: https://api.withmono.com
  baseurl_source: declared
  description: Investment holdings for a linked account.
  name: Mono Investment API
  slug: mono-co-investment-api
- baseURL: https://api.withmono.com
  baseurl_source: declared
  description: Identity and data verification for KYC/KYB.
  name: Mono Lookup API
  slug: mono-co-lookup-api
artifact_total: 57
asyncapis:
- description: ''
  name: Mono Co Webhooks
  slug: mono-co-webhooks
collections:
- collection_type: open
  name: Mono API
  slug: open-mono-africa
- collection_type: open
  name: Mono Account Information API
  slug: open-mono-co-account-information-api
- collection_type: open
  name: Mono Account Information Account Linking API
  slug: open-mono-co-account-linking-api
- collection_type: open
  name: Mono Account Information Direct Debit API
  slug: open-mono-co-direct-debit-api
- collection_type: open
  name: Mono Account Information DirectPay API
  slug: open-mono-co-directpay-api
- collection_type: open
  name: Mono Account Information Identity and Income API
  slug: open-mono-co-identity-and-income-api
- collection_type: open
  name: Mono Account Information Transactions and Statements API
  slug: open-mono-co-transactions-and-statements-api
- collection_type: open
  name: Mono API
  slug: open-mono-co
common:
- group: design
  href: https://artifacts.apis.io/mono-co/asyncapi/mono-co-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mono-co-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/mono-co/changelog/mono-co-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mono-co-changelog.yml
- group: design
  href: https://artifacts.apis.io/mono-co/rules/mono-co-rules.yml
  title: ''
  type: Spectral
  url: rules/mono-co-rules.yml
- group: design
  href: https://artifacts.apis.io/mono-co/json-ld/mono-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mono-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/mono-co/vocabulary/mono-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mono-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mono-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mono-co/data-model/mono-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mono-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/mono-co/errors/mono-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mono-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mono-co/conformance/mono-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mono-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mono-co/llms/mono-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mono-co-llms.txt
- group: auth
  href: https://artifacts.apis.io/mono-co/well-known/mono-co-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mono-co-support-security.txt
- group: agent
  href: https://artifacts.apis.io/mono-co/well-known/mono-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mono-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/mono-co/hosts/mono-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mono-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/mono-co/vendors/mono-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mono-co-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.mono.co/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mono.co
- group: start
  title: ''
  type: Login
  url: https://mono.co/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.mono.co/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mono.co/docs/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.withmono.com/v2/accounts/:id/jobs/:job-id
- group: commercial
  title: ''
  type: Pricing
  url: https://mono.co/pricing
- group: other
  href: https://artifacts.apis.io/mono-co/capabilities/mono-co-capability-edges.yml
  title: Mono Business Capability Map
  type: CapabilityMap
  url: capabilities/mono-co-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mono-co/agentic-access/mono-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mono-co-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mono-co/security/mono-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mono-co-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mono-co/authentication/mono-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mono-co-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/withmono
- group: company
  title: ''
  type: Website
  url: https://mono.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mono.co
- group: commercial
  href: https://artifacts.apis.io/mono-co/plans/mono-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mono-co-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mono-co/rate-limits/mono-co-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mono-co-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mono-co/finops/mono-co-finops.yml
  title: ''
  type: FinOps
  url: finops/mono-co-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://mono.co/blog
created: '2026-06-21'
description: Mono is an African open-banking platform that lets businesses access bank and financial data and collect recurring payments through a single API. The Mono REST API at api.withmono.com covers account linking (Connect), transactions, statements, identity, income, and balance, plus DirectPay one-time payments and Direct Debit mandates, secured with a mono-sec-key header.
finops:
- has_sources: true
  method: generated
  name: Mono Finops
  primary_unit: ''
  service_category: Financial Services
  slug: mono-co-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mono-co.png
json_schemas:
- name: AccountDetails
  property_count: 2
  slug: mono-co-account-details
- name: AccountNumberLookupRequest
  property_count: 2
  slug: mono-co-account-number-lookup-request
- name: Account
  property_count: 8
  slug: mono-co-account
- name: Asset
  property_count: 6
  slug: mono-co-asset
- name: Balance
  property_count: 3
  slug: mono-co-balance
- name: BvnInitiateRequest
  property_count: 2
  slug: mono-co-bvn-initiate-request
- name: CreateCustomerRequest
  property_count: 8
  slug: mono-co-create-customer-request
- name: CreditworthinessRequest
  property_count: 4
  slug: mono-co-creditworthiness-request
- name: CreditworthinessResponse
  property_count: 2
  slug: mono-co-creditworthiness-response
- name: Customer
  property_count: 3
  slug: mono-co-customer
- name: ExchangeTokenRequest
  property_count: 1
  slug: mono-co-exchange-token-request
- name: ExchangeTokenResponse
  property_count: 1
  slug: mono-co-exchange-token-response
- name: Identity
  property_count: 3
  slug: mono-co-identity
- name: Income
  property_count: 3
  slug: mono-co-income
- name: InitiateAccountRequest
  property_count: 4
  slug: mono-co-initiate-account-request
- name: InitiateAccountResponse
  property_count: 3
  slug: mono-co-initiate-account-response
- name: InitiateMandateRequest
  property_count: 14
  slug: mono-co-initiate-mandate-request
- name: InitiateMandateResponse
  property_count: 3
  slug: mono-co-initiate-mandate-response
- name: InitiatePaymentRequest
  property_count: 8
  slug: mono-co-initiate-payment-request
- name: InitiatePaymentResponse
  property_count: 3
  slug: mono-co-initiate-payment-response
- name: PaymentStatus
  property_count: 3
  slug: mono-co-payment-status
- name: Statement
  property_count: 3
  slug: mono-co-statement
- name: StatusMessage
  property_count: 2
  slug: mono-co-status-message
- name: TransactionList
  property_count: 4
  slug: mono-co-transaction-list
- name: Transaction
  property_count: 7
  slug: mono-co-transaction
jsonld:
- class_count: 28
  name: Mono Co Context
  property_count: 54
  slug: mono-co-context
layout: provider
modified: '2026-06-21'
name: Mono
nav: Providers
network: true
overview: 'Mono publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account Information API, Account Linking API, Direct Debit API, and 7 more. Tagged areas include Open Banking, Financial Data, Payments, Direct Debit, and Africa.


  The Mono catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Mono''s developer surface includes changelog, support, getting-started guide, pricing, authentication, documentation, engineering blog, and 25 more developer resources.'
plans:
- name: Mono Plans Pricing
  plan_count: 7
  slug: mono-co-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 3
  name: Mono Rate Limits
  slug: mono-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Mono API Rules
  rule_count: 66
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 3
  slug: mono-co-rules
score:
  band: developing
  composite: 51.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.97
      facet: regulatory
      mean: 20.4
      score: 13.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.69
  coverage:
    artifact_dirs: 32
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 61.6
    developer_ergonomics: 58.7
    discoverability: 89.3
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 51.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 40.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mono-co/mono-co-2026-08-07T184212.png
security:
- kind: authentication
  name: Mono Authentication
  slug: mono-co-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Mono Domain Security
  slug: mono-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: mono-co-account-information
  slug: mono-co-account-information
  url: https://artifacts.apis.io/mono-co/skills/mono-co-account-information.md
- name: mono-co-account-linking
  slug: mono-co-account-linking
  url: https://artifacts.apis.io/mono-co/skills/mono-co-account-linking.md
- name: mono-co-direct-debit
  slug: mono-co-direct-debit
  url: https://artifacts.apis.io/mono-co/skills/mono-co-direct-debit.md
- name: mono-co-directpay-payment
  slug: mono-co-directpay-payment
  url: https://artifacts.apis.io/mono-co/skills/mono-co-directpay-payment.md
- name: mono-co-fetch-account-summary
  slug: mono-co-fetch-account-summary
  url: https://artifacts.apis.io/mono-co/skills/mono-co-fetch-account-summary.md
slug: mono-co
tags:
- Open Banking
- Financial Data
- Payments
- Direct Debit
- Africa
website: https://mono.co
---
