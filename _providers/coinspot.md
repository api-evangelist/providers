---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://www.coinspot.com.au/api/v2
  baseurl_source: declared
  description: The Public API API from CoinSpot — 13 operation(s) for public api.
  name: CoinSpot Public API
  slug: coinspot-public-api-api
- baseURL: https://www.coinspot.com.au/api/v2
  baseurl_source: declared
  description: The Read Only API API from CoinSpot — 14 operation(s) for read only api.
  name: CoinSpot Read Only API
  slug: coinspot-read-only-api-api
- baseURL: https://www.coinspot.com.au/api/v2
  baseurl_source: declared
  description: The Trading API API from CoinSpot — 22 operation(s) for trading api.
  name: CoinSpot Trading API
  slug: coinspot-trading-api-api
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/coinspot/rate-limits/coinspot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coinspot-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coinspot/plans/coinspot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coinspot-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coinspot/rules/coinspot-rules.yml
  title: ''
  type: Spectral
  url: rules/coinspot-rules.yml
- group: design
  href: https://artifacts.apis.io/coinspot/vocabulary/coinspot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coinspot-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/coinspot/conventions/coinspot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coinspot-conventions.yml
- group: auth
  href: https://artifacts.apis.io/coinspot/authentication/coinspot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coinspot-authentication.yml
- group: operate
  href: https://artifacts.apis.io/coinspot/lifecycle/coinspot-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/coinspot-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coinspot/lifecycle/coinspot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coinspot-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coinspot/errors/coinspot-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/coinspot-error-codes.yml
- group: design
  href: https://artifacts.apis.io/coinspot/errors/coinspot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coinspot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coinspot/conformance/coinspot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coinspot-conformance.yml
- group: auth
  href: https://artifacts.apis.io/coinspot/well-known/coinspot-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/coinspot-security.txt
- group: agent
  href: https://artifacts.apis.io/coinspot/well-known/coinspot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coinspot-well-known.yml
- group: other
  href: https://artifacts.apis.io/coinspot/hosts/coinspot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coinspot-hosts.yml
- group: other
  href: https://artifacts.apis.io/coinspot/vendors/coinspot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coinspot-vendors.yml
- group: build
  href: https://artifacts.apis.io/coinspot/packages/coinspot-packages.yml
  title: ''
  type: SDKs
  url: packages/coinspot-packages.yml
- group: build
  href: https://artifacts.apis.io/coinspot/packages/coinspot-packages.yml
  title: ''
  type: Packages
  url: packages/coinspot-packages.yml
- group: auth
  href: https://artifacts.apis.io/coinspot/security/coinspot-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coinspot-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coinspot/security/coinspot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coinspot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.coinspot.com.au
- group: docs
  title: ''
  type: Documentation
  url: https://www.coinspot.com.au/v2/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.coinspot.com.au/v2/api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.coinspot.com.au/fees
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coinspot.com.au/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coinspot.com.au/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.coinspot.com.au/contact
- group: company
  title: ''
  type: Blog
  url: https://www.coinspot.com.au/blog
- group: start
  title: ''
  type: Login
  url: https://www.coinspot.com.au/login
- group: start
  title: ''
  type: SignUp
  url: https://www.coinspot.com.au/Register
- group: company
  title: ''
  type: Newsroom
  url: https://www.coinspot.com.au/press
- group: auth
  title: ''
  type: Security
  url: https://www.coinspot.com.au/Security
- group: commercial
  href: https://artifacts.apis.io/coinspot/terms/coinspot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coinspot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coinspot/privacy/coinspot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coinspot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coinspot/eligibility/coinspot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coinspot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coinspot/ai-preferences/coinspot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coinspot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coinspot/data-license/coinspot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coinspot-data-license.yml
created: '2026-10-13'
description: 'CoinSpot is an Australian cryptocurrency exchange (coinspot.com.au, member since 2014) offering buy/sell, swap, market and OTC trading across hundreds of coins. It publishes the CoinSpot API V2 (BETA): an unauthenticated Public API for latest prices and order books, a full-access trading API (quotes, market and instant orders, cancels, coin withdrawals) and a Read Only API for balances and history, all signed with HMAC-SHA512. The legacy V1 API remains active.'
finops:
- has_sources: true
  method: derived
  name: CoinSpot Finops
  primary_unit: ''
  service_category: ''
  slug: coinspot-finops
  template: true
image: https://www.coinspot.com.au/public/img/rocket-thumb.png
layout: provider
modified: '2026-10-13'
name: CoinSpot
nav: Providers
network: true
overview: 'CoinSpot is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Public API, Read Only API, and Trading API. Tagged areas include Company, Cryptocurrency, Exchange, Trading, and Australia.


  The CoinSpot catalog on APIs.io includes 1 Spectral governance ruleset.


  CoinSpot''s developer surface includes authentication, documentation, API reference, pricing, support, engineering blog, signup flow, and 29 more developer resources.'
plans:
- name: CoinSpot Plans Pricing
  plan_count: 5
  slug: coinspot-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: CoinSpot Rate Limits
  slug: coinspot-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: CoinSpot API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: coinspot-rules
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.25
      facet: regulatory
      mean: 20.6
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.89
  coverage:
    artifact_dirs: 27
    catalog_earned: 65.8
    catalog_earned_first_party: 20.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 15.9
    developer_ergonomics: 41.9
    discoverability: 83.9
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 44.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/coinspot/coinspot-2026-11-03T124821.png
security:
- kind: authentication
  name: CoinSpot Authentication
  slug: coinspot-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CoinSpot Domain Security
  slug: coinspot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CoinSpot Vulnerability Disclosure
  slug: coinspot-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: coinspot
tags:
- Company
- Cryptocurrency
- Exchange
- Trading
- Australia
- Bitcoin
- Market Data
website: https://www.coinspot.com.au
---
