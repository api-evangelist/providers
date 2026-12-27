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
  band_gated_from: agent-native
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: FastForex Agentic Access
  operation_count: 20
  slug: fastforex-agentic-access
  summary_line: 20 operations
api_count: 1
apis:
- baseURL: https://api.fastforex.io
  baseurl_source: declared
  description: Account admin
  name: FastForex Admin API
  slug: fastforex-admin-api
- baseURL: https://api.fastforex.io
  baseurl_source: declared
  description: Digital currencies, pairs & prices
  name: FastForex Crypto API
  slug: fastforex-crypto-api
- baseURL: https://api.fastforex.io
  baseurl_source: declared
  description: Physical currencies, rates and conversions
  name: FastForex Currency API
  slug: fastforex-currency-api
- baseURL: https://api.fastforex.io
  baseurl_source: declared
  description: Realtime FX trading pairs - instruments, prices and history
  name: FastForex Fx API
  slug: fastforex-fx-api
artifact_total: 32
collections:
- collection_type: open
  name: fastFOREX.io admin API
  slug: open-fastforex-admin-api
- collection_type: open
  name: fastFOREX.io admin crypto API
  slug: open-fastforex-crypto-api
- collection_type: open
  name: fastFOREX.io admin currency API
  slug: open-fastforex-currency-api
- collection_type: open
  name: fastFOREX.io admin fx API
  slug: open-fastforex-fx-api
- collection_type: open
  name: fastFOREX.io admin plan-extra API
  slug: open-fastforex-plan-extra-api
- collection_type: open
  name: fastFOREX.io admin plan-one API
  slug: open-fastforex-plan-one-api
- collection_type: open
  name: fastFOREX.io admin plan-premium API
  slug: open-fastforex-plan-premium-api
common:
- group: other
  href: https://artifacts.apis.io/fastforex/capabilities/fastforex-capability-edges.yml
  title: FastForex Business Capability Map
  type: CapabilityMap
  url: capabilities/fastforex-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fastforex/agentic-access/fastforex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fastforex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fastforex/security/fastforex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fastforex-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fastforex/authentication/fastforex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fastforex-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.fastforex.io
- group: docs
  title: ''
  type: Documentation
  url: https://www.fastforex.io/docs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/fastforex
- group: company
  title: ''
  type: Blog
  url: https://www.fastforex.io/hub
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fastforex.io/hub/2026-new-plans-new-features-new-data
- group: other
  title: ''
  type: X
  url: https://x.com/fastforex_io
- group: commercial
  href: https://artifacts.apis.io/fastforex/plans/fastforex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fastforex-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fastforex/rate-limits/fastforex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fastforex-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fastforex/finops/fastforex-finops.yml
  title: ''
  type: FinOps
  url: finops/fastforex-finops.yml
created: '2026-06-13'
description: FastForex is a fast, reliable REST API providing real-time and historical currency exchange rates for 160+ world currencies, 500+ cryptocurrencies, and 2,300+ FX trading pairs. Features include currency conversion, many-to-one and multi-rate lookups, OHLC candlestick data, bid/ask pricing, WebSocket streaming, and up to 55 years of historical data. Average response time of 21ms with 100% uptime SLA.
examples:
- key_count: 3
  name: Convert
  slug: convert
- key_count: 3
  name: Fetch Multi
  slug: fetch-multi
- key_count: 3
  name: Fetch One
  slug: fetch-one
- key_count: 3
  name: Fx Quote
  slug: fx-quote
- key_count: 3
  name: Historical
  slug: historical
- key_count: 3
  name: Ohlc Time Series
  slug: ohlc-time-series
finops:
- has_sources: false
  method: generated
  name: FastForex Finops
  primary_unit: ''
  service_category: ''
  slug: fastforex-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fastforex.png
json_schemas:
- name: ConvertResponse
  property_count: 4
  slug: convert-response
- name: Currency
  property_count: 0
  slug: currency
- name: FetchMultiResponse
  property_count: 4
  slug: fetch-multi-response
- name: FetchOneResponse
  property_count: 4
  slug: fetch-one-response
- name: FxQuoteResponse
  property_count: 2
  slug: fx-quote-response
- name: OhlcTimeSeriesResponse
  property_count: 10
  slug: ohlc-time-series-response
jsonld:
- class_count: 0
  name: Fastforex Context
  property_count: 36
  slug: fastforex-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.fastforex.io over HTTP.
  name: FastForex MCP Server
  slug: fastforex
modified: '2026-06-13'
name: FastForex
nav: Providers
network: true
overview: 'FastForex publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Admin API, Crypto API, Currency API, and 1 more. Tagged areas include Foreign Exchange, Financial Data, Exchange Rates, Cryptocurrency, and FX Trading.


  The FastForex catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FastForex''s developer surface includes authentication, documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: FastForex Plans Pricing
  plan_count: 4
  slug: fastforex-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 9
  name: FastForex Rate Limits
  slug: fastforex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: FastForex — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: fastforex-jsonschema-spectral-rules
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 20.6
      score: 16.0
      weight: 0.15
    base: 32.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.07
  coverage:
    artifact_dirs: 21
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 59.6
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 32.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/fastforex/fastforex-2026-06-20T181050.png
security:
- kind: authentication
  name: FastForex Authentication
  slug: fastforex-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: FastForex Domain Security
  slug: fastforex-domain-security
  summary_line: TLSv1.3 · HSTS
slug: fastforex
tags:
- Foreign Exchange
- Financial Data
- Exchange Rates
- Cryptocurrency
- FX Trading
- Historical Data
- Real-Time Data
website: https://www.fastforex.io
---
