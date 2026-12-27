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
  trial: false
  try_now: true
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Forex Agentic Access
  operation_count: 5
  slug: forex-agentic-access
  summary_line: 5 operations
api_count: 7
apis:
- description: Foreign exchange rates and currency conversion API.
  name: Fixer.io API
  slug: fixer
- description: Free currency conversion API with 161 currencies.
  name: ExchangeRate-API
  slug: exchangerate-api
- description: Accurate and reliable foreign exchange rates API.
  name: CurrencyAPI
  slug: currencyapi
- description: Free and open-source API for current and historical forex rates.
  name: Frankfurter API
  slug: frankfurter
- baseURL: https://openexchangerates.org/api
  baseurl_source: declared
  description: The Account API from Forex — 1 operation(s) for account.
  name: Forex Account API
  slug: forex-account-api
- baseURL: https://openexchangerates.org/api
  baseurl_source: declared
  description: The Rates API from Forex — 3 operation(s) for rates.
  name: Forex Rates API
  slug: forex-rates-api
- baseURL: https://openexchangerates.org/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Reference API from Forex — 1 operation(s) for reference.
  name: Forex Reference API
  slug: forex-reference-api
artifact_total: 18
collections:
- collection_type: open
  name: Open Exchange Rates Account API
  slug: open-forex-account-api
- collection_type: open
  name: Open Exchange Account Rates API
  slug: open-forex-rates-api
- collection_type: open
  name: Open Exchange Rates Account Reference API
  slug: open-forex-reference-api
- collection_type: open
  name: Open Exchange Rates API
  slug: open-forex
common:
- group: commercial
  href: https://artifacts.apis.io/forex/plans/forex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/forex-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/forex/rate-limits/forex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/forex-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/forex/finops/forex-finops.yml
  title: ''
  type: FinOps
  url: finops/forex-finops.yml
- group: agent
  href: https://artifacts.apis.io/forex/agentic-access/forex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/forex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/forex/security/forex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forex-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/forex/authentication/forex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/forex-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/forex/terms/forex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/forex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/forex/eligibility/forex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/forex-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/forex/data-license/forex-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/forex-data-license.yml
created: '2024-01-15'
description: A collection of foreign exchange and currency conversion APIs.
finops:
- has_sources: false
  method: generated
  name: Forex Finops
  primary_unit: request
  service_category: API
  slug: forex-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/forex.png
layout: provider
modified: '2026-05-19'
name: Forex
nav: Providers
network: true
overview: 'Forex is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Account API, Rates API, Reference API, and 4 more. Tagged areas include Currency, Exchange Rates, Financial Data, Foreign Exchange, and Trading.


  The Forex catalog on APIs.io includes 1 Spectral governance ruleset.


  Forex''s developer surface includes authentication and 8 more developer resources.'
plans:
- name: Forex Plans Pricing
  plan_count: 3
  slug: forex-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: Forex Rate Limits
  slug: forex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Forex API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: forex-rules
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 20.6
      score: 16.1
      weight: 0.15
    base: 32.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.58
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 13.6
    contract_quality: 50.0
    developer_ergonomics: 15.1
    discoverability: 62.5
    operational_transparency: 19.0
  previous_composite: 31.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/forex/forex-2026-06-20T181424.png
security:
- kind: authentication
  name: Forex Authentication
  slug: forex-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Forex Domain Security
  slug: forex-domain-security
  summary_line: TLSv1.3 · DMARC
slug: forex
tags:
- Currency
- Exchange Rates
- Financial Data
- Foreign Exchange
- Trading
---
