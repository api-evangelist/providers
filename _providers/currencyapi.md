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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 49.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CurrencyAPI Agentic Access
  operation_count: 6
  slug: currencyapi-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://api.currencyapi.com/v3
  baseurl_source: declared
  description: Convert a value between currencies.
  name: CurrencyAPI Convert API
  phrasing_intents:
  - id: convertCurrency
    intent: Convert a value between currencies
    question: How do I convert US dollars into euros and pounds?
  phrasing_ops: 1
  slug: currencyapi-convert-api
- baseURL: https://api.currencyapi.com/v3
  baseurl_source: declared
  description: Supported currency metadata.
  name: CurrencyAPI Currencies API
  phrasing_intents:
  - id: listCurrencies
    intent: List supported currencies
    question: What symbols and decimal digits do supported currencies have?
  phrasing_ops: 1
  slug: currencyapi-currencies-api
- baseURL: https://api.currencyapi.com/v3
  baseurl_source: declared
  description: End-of-day historical exchange rates back to 1999.
  name: CurrencyAPI Historical API
  phrasing_intents:
  - id: getHistoricalExchangeRates
    intent: Get end-of-day exchange rates for a date
    question: What were the exchange rates on a specific day?
  phrasing_ops: 1
  slug: currencyapi-historical-api
- baseURL: https://api.currencyapi.com/v3
  baseurl_source: declared
  description: Latest foreign exchange rates.
  name: CurrencyAPI Latest API
  phrasing_intents:
  - id: getLatestExchangeRates
    intent: Get latest exchange rates
    question: What is the latest exchange rate from USD to EUR?
  phrasing_ops: 1
  slug: currencyapi-latest-api
- baseURL: https://api.currencyapi.com/v3
  baseurl_source: declared
  description: Time-series exchange rates for a datetime range.
  name: CurrencyAPI Range API
  phrasing_intents:
  - id: getRangeExchangeRates
    intent: Get exchange rates over a date range
    question: Can I get daily exchange rates for a month?
  phrasing_ops: 1
  slug: currencyapi-range-api
- baseURL: https://api.currencyapi.com/v3
  baseurl_source: declared
  description: API health and account quota status.
  name: CurrencyAPI Status API
  phrasing_intents:
  - id: getStatus
    intent: Check API status and quota usage
    question: Is the CurrencyAPI service up right now?
  phrasing_ops: 1
  slug: currencyapi-status-api
artifact_total: 20
collections:
- collection_type: open
  name: Currency Convert API
  slug: open-currencyapi-convert-api
- collection_type: open
  name: Currency Convert Currencies API
  slug: open-currencyapi-currencies-api
- collection_type: open
  name: Currency Convert Historical API
  slug: open-currencyapi-historical-api
- collection_type: open
  name: Currency Convert Latest API
  slug: open-currencyapi-latest-api
- collection_type: open
  name: Currency Convert Range API
  slug: open-currencyapi-range-api
- collection_type: open
  name: Currency Convert Status API
  slug: open-currencyapi-status-api
- collection_type: open
  name: CurrencyAPI
  slug: open-currencyapi
common:
- group: other
  href: https://artifacts.apis.io/currencyapi/capabilities/currencyapi-capability-edges.yml
  title: CurrencyAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/currencyapi-capability-edges.yml
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: agent
  href: https://artifacts.apis.io/currencyapi/agentic-access/currencyapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/currencyapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/currencyapi/security/currencyapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/currencyapi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/currencyapi/authentication/currencyapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/currencyapi-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/everapihq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/everapi
- group: company
  title: ''
  type: Website
  url: https://currencyapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://currencyapi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://currencyapi.com/docs/latest
- group: auth
  title: ''
  type: Authentication
  url: https://currencyapi.com/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://currencyapi.com/pricing
- group: commercial
  href: https://artifacts.apis.io/currencyapi/plans/currencyapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/currencyapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/currencyapi/rate-limits/currencyapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/currencyapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/currencyapi/finops/currencyapi-finops.yml
  title: ''
  type: FinOps
  url: finops/currencyapi-finops.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://currencyapi.com/.well-known/agent-skills/index.json
created: '2026-07-11'
description: CurrencyAPI (currencyapi.com, an Everapi product) is a foreign exchange rate and currency conversion REST API delivering real-time and historical exchange rates for 150+ fiat currencies, precious metals, and cryptocurrencies. A single versioned API (base https://api.currencyapi.com/v3) covers latest rates, historical rates back to 1999, time-series ranges down to minute accuracy, value conversion, currency metadata, and account quota status - authenticated with a simple apikey header and backed by published monthly plans that start with a free tier.
finops:
- has_sources: true
  method: generated
  name: CurrencyAPI Finops
  primary_unit: ''
  service_category: Financial Data APIs
  slug: currencyapi-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/currencyapi.png
layout: provider
modified: '2026-07-11'
name: CurrencyAPI
nav: Providers
network: true
overview: 'CurrencyAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Convert API, Currencies API, Historical API, and 3 more. Tagged areas include Foreign Exchange, Currency, Exchange Rates, Currency Conversion, and Financial Data.


  The CurrencyAPI catalog on APIs.io includes 1 Spectral governance ruleset.


  CurrencyAPI''s developer surface includes authentication, documentation, API reference, pricing, and 12 more developer resources.'
plans:
- name: CurrencyAPI Plans Pricing
  plan_count: 5
  slug: currencyapi-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 6
  name: CurrencyAPI Rate Limits
  slug: currencyapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: CurrencyAPI API Rules
  rule_count: 67
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 1
  slug: currencyapi-rules
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 34.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.05
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 55.3
    developer_ergonomics: 34.2
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 33.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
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
screenshot: https://apis.io/screenshots/currencyapi/currencyapi-2026-07-25T210945.png
security:
- kind: authentication
  name: CurrencyAPI Authentication
  slug: currencyapi-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: CurrencyAPI Domain Security
  slug: currencyapi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: currencyapi
tags:
- Foreign Exchange
- Currency
- Exchange Rates
- Currency Conversion
- Financial Data
website: https://currencyapi.com
---
