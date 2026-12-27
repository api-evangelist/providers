---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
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
    auth_clarity: bearer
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
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 22.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Stitch Agentic Access
  operation_count: 2
  slug: stitch-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- description: Stitch Pay By Bank enables merchants to accept instant bank transfer payments directly from customers' bank accounts in South Africa and Nigeria.
  name: Stitch Pay By Bank
  slug: stitch-pay-by-bank
- description: Stitch integration with Capitec Bank's Capitec Pay payment method, enabling customers to pay via Capitec mobile banking.
  name: Stitch Capitec Pay
  slug: stitch-capitec-pay
- description: Stitch card payment processing enabling businesses to accept debit and credit card payments through the Stitch unified platform.
  name: Stitch Card Payments
  slug: stitch-card-payments
- description: Stitch DebiCheck integration providing authenticated debit orders for recurring payment collection in South Africa.
  name: Stitch DebiCheck
  slug: stitch-debicheck
- description: Stitch Manual EFT (Electronic Funds Transfer) enabling customers to pay via standard bank EFT with Stitch's streamlined reference management.
  name: Stitch Manual EFT
  slug: stitch-manual-eft
- description: Stitch Disbursements (Payouts) API enabling businesses to programmatically send funds to bank accounts, enabling mass payments, refunds, and marketplace disbursements.
  name: Stitch Disbursements
  slug: stitch-disbursements
- baseURL: https://api.stitch.money
  baseurl_source: spec
  description: OAuth 2.0 token operations.
  name: Stitch Authentication API
  slug: stitch-authentication-api
- baseURL: https://api.stitch.money
  baseurl_source: spec
  description: Payment initiation and management.
  name: Stitch Payments API
  slug: stitch-payments-api
artifact_total: 46
collections:
- collection_type: open
  name: Stitch Authentication API
  slug: open-stitch-authentication-api
- collection_type: open
  name: Stitch Authentication Disbursements API
  slug: open-stitch-disbursements-api
- collection_type: open
  name: Stitch Authentication Financial Data API
  slug: open-stitch-financial-data-api
- collection_type: open
  name: Stitch Authentication Payments API
  slug: open-stitch-payments-api
- collection_type: open
  name: Stitch API
  slug: open-stitch
common:
- group: commercial
  href: https://artifacts.apis.io/stitch/plans/stitch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stitch-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stitch/rate-limits/stitch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stitch-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stitch/finops/stitch-finops.yml
  title: ''
  type: FinOps
  url: finops/stitch-finops.yml
- group: agent
  href: https://artifacts.apis.io/stitch/agentic-access/stitch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stitch-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/stitch/security/stitch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stitch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stitch/security/stitch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stitch-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/stitch/authentication/stitch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stitch-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stitchdata
- group: company
  title: ''
  type: Website
  url: https://stitch.money/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stitch.money/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stitch-money
- group: start
  title: ''
  type: Signup
  url: https://stitch.money/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://status.stitch.money/
- group: company
  title: ''
  type: Blog
  url: https://stitch.money/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Stitch-Money
- group: company
  title: ''
  type: Blog
  url: https://stitch.money/blog/rss.xml
created: '2026-03-27'
description: Stitch is an open banking and payments API platform providing unified access to financial data and payment rails across banks and financial institutions in Africa, primarily South Africa and Nigeria. Stitch enables businesses to accept payments via multiple channels, access bank account data, and issue disbursements through a single GraphQL API.
examples:
- key_count: 6
  name: Stitch Executegraphql Example
  slug: stitch-executegraphql-example
- key_count: 2
  name: Stitch Initiate Payment Example
  slug: stitch-initiate-payment-example
features:
- 'Stitch (Talend / Qlik): hundreds of services across Data Integration'
- 'Detailed pricing: see https://www.stitchdata.com/pricing/'
- 'Service: Stitch Data Loader'
- 'Service: 130+ pre-built sources'
- 'Service: Standard ($100/mo for 5M rows)'
- 'Service: Advanced ($1,250/mo)'
- 'Service: Premium ($2,500/mo)'
- 'Service: Now part of Qlik Data Integration platform'
finops:
- has_sources: true
  method: generated
  name: Stitch Finops
  primary_unit: ''
  service_category: Data Integration
  slug: stitch-finops
  template: false
graphqls:
- description: The core Stitch API using GraphQL, available at api.stitch.money/graphql. Follows the Relay Server Specification for pagination. Supports all Stitch products including pay-ins, payouts, bank account d
  name: Stitch GraphQL API
  slug: stitch-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stitch.png
json_schemas:
- name: Stitch Bank Account
  property_count: 6
  slug: stitch-bank-account
- name: BankAccount
  property_count: 6
  slug: stitch-bankaccount
- name: Disbursement
  property_count: 6
  slug: stitch-disbursement
- name: GraphQLError
  property_count: 2
  slug: stitch-graphqlerror
- name: GraphQLRequest
  property_count: 3
  slug: stitch-graphqlrequest
- name: GraphQLResponse
  property_count: 2
  slug: stitch-graphqlresponse
- name: MoneyAmount
  property_count: 2
  slug: stitch-moneyamount
- name: Stitch Payment Initiation Request
  property_count: 7
  slug: stitch-payment
- name: PaymentInitiationRequest
  property_count: 5
  slug: stitch-paymentinitiationrequest
- name: TokenResponse
  property_count: 4
  slug: stitch-tokenresponse
json_structures:
- name: Stitch Payment Structure
  property_count: 0
  slug: stitch-payment-structure
- name: Stitch Structure
  property_count: 0
  slug: stitch-structure
jsonld:
- class_count: 20
  name: Stitch Context
  property_count: 0
  slug: stitch-context
layout: provider
modified: '2026-05-19'
name: Stitch
nav: Providers
network: true
overview: 'Stitch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Authentication API, Payments API, and 6 more. Tagged areas include Africa, Financial Data, Open Banking, Payments, and Unified API.


  The Stitch catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Stitch''s developer surface includes authentication, documentation, signup flow, engineering blog, and 12 more developer resources.'
plans:
- name: Stitch Plans Pricing
  plan_count: 3
  slug: stitch-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 2
  name: Stitch Rate Limits
  slug: stitch-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Stitch — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: stitch-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Stitch API Rules
  rule_count: 7
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 2
  slug: stitch-rules
score:
  band: thin
  composite: 36.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 20.4
      score: 23.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.72
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.5
    catalog_earned_first_party: 0.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 63.3
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    - south-africa
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 36.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/stitch/stitch-2026-06-20T194553.png
security:
- kind: authentication
  name: Stitch Authentication
  slug: stitch-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Stitch Domain Security
  slug: stitch-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Stitch Vulnerability Disclosure
  slug: stitch-vulnerability-disclosure
  summary_line: security.txt
slug: stitch
tags:
- Africa
- Financial Data
- Open Banking
- Payments
- Unified API
- South Africa
- Nigeria
website: https://stitch.money/
---
