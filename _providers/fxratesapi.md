---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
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
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 25.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: FXRatesAPI Agentic Access
  operation_count: 5
  slug: fxratesapi-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://api.fxratesapi.com
  baseurl_source: declared
  conformant_ops: 1
  description: Convert an amount between two currencies.
  name: FXRatesAPI Convert API
  slug: fxratesapi-convert-api
- baseURL: https://api.fxratesapi.com
  baseurl_source: declared
  conformant_ops: 0
  description: List of supported currencies and their metadata.
  name: FXRatesAPI Currencies API
  slug: fxratesapi-currencies-api
- baseURL: https://api.fxratesapi.com
  baseurl_source: declared
  conformant_ops: 1
  description: Exchange rates for a specific past date.
  name: FXRatesAPI Historical Rates API
  slug: fxratesapi-historical-rates-api
- baseURL: https://api.fxratesapi.com
  baseurl_source: declared
  conformant_ops: 1
  description: Most recent exchange rates for a base currency.
  name: FXRatesAPI Latest Rates API
  slug: fxratesapi-latest-rates-api
- baseURL: https://api.fxratesapi.com
  baseurl_source: declared
  conformant_ops: 1
  description: Daily exchange rates across a date range.
  name: FXRatesAPI Time-Series API
  slug: fxratesapi-time-series-api
artifact_total: 18
collections:
- collection_type: open
  name: FXRates Convert API
  slug: open-fxratesapi-convert-api
- collection_type: open
  name: FXRates Convert Currencies API
  slug: open-fxratesapi-currencies-api
- collection_type: open
  name: FXRates Convert Historical Rates API
  slug: open-fxratesapi-historical-rates-api
- collection_type: open
  name: FXRates Convert Latest Rates API
  slug: open-fxratesapi-latest-rates-api
- collection_type: open
  name: FXRates Convert Time-Series API
  slug: open-fxratesapi-time-series-api
- collection_type: open
  name: FXRatesAPI
  slug: open-fxratesapi
common:
- group: company
  title: ''
  type: Blog
  url: https://fxratesapi.com/blog
- group: agent
  href: https://artifacts.apis.io/fxratesapi/agentic-access/fxratesapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fxratesapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fxratesapi/security/fxratesapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fxratesapi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fxratesapi/authentication/fxratesapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fxratesapi-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://fxratesapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://fxratesapi.com/docs
- group: commercial
  href: https://artifacts.apis.io/fxratesapi/plans/fxratesapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fxratesapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fxratesapi/rate-limits/fxratesapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fxratesapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fxratesapi/finops/fxratesapi-finops.yml
  title: ''
  type: FinOps
  url: finops/fxratesapi-finops.yml
created: '2026-07-12'
description: FXRatesAPI is a foreign exchange rates REST API that delivers real-time and historical currency exchange rates for 185+ fiat currencies plus major cryptocurrencies and precious metals. It exposes JSON endpoints for the latest rates, historical rates for any past date, time-series ranges, currency conversion, and a currencies list. A limited tier is usable without an API key; higher request quotas, more frequent updates, and additional base-currency switching are unlocked with a paid API key passed via the api_key query parameter or an Authorization Bearer header.
finops:
- has_sources: true
  method: generated
  name: FXRatesAPI Finops
  primary_unit: ''
  service_category: Financial Data
  slug: fxratesapi-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fxratesapi.png
layout: provider
modified: '2026-10-06'
name: FXRatesAPI
nav: Providers
network: true
overview: 'FXRatesAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Convert API, Currencies API, Historical Rates API, and 2 more. Tagged areas include Foreign Exchange, Currency, Exchange Rates, Currency Conversion, and Historical Rates.


  The FXRatesAPI catalog on APIs.io includes 1 Spectral governance ruleset.


  FXRatesAPI''s developer surface includes engineering blog, authentication, documentation, and 6 more developer resources.'
plans:
- name: FXRatesAPI Plans Pricing
  plan_count: 2
  slug: fxratesapi-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: FXRatesAPI Rate Limits
  slug: fxratesapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: FXRatesAPI API Rules
  rule_count: 66
  severity_counts:
    error: 63
    hint: 0
    info: 2
    warn: 1
  slug: fxratesapi-rules
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 21.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.34
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 21.7
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 20.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/fxratesapi/fxratesapi-2026-07-25T215340.png
security:
- kind: authentication
  name: FXRatesAPI Authentication
  slug: fxratesapi-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: FXRatesAPI Domain Security
  slug: fxratesapi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fxratesapi
tags:
- Foreign Exchange
- Currency
- Exchange Rates
- Currency Conversion
- Historical Rates
- Financial Data
- Cryptocurrency
website: https://fxratesapi.com
---
