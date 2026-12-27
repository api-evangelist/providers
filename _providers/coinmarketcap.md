---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Single REST API spanning Cryptocurrency endpoints (listings, quotes, OHLCV, market pairs, historical), Exchange endpoints (listings, quotes, market pairs), DEX/on-chain data (networks, dexes, spot pai
  name: CoinMarketCap Pro API
  slug: pro-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://coinmarketcap.com/community/articles/
- group: company
  title: ''
  type: Website
  url: https://coinmarketcap.com
- group: auth
  href: https://artifacts.apis.io/coinmarketcap/security/coinmarketcap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coinmarketcap-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CoinMarketCap
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coinmarketcap
- group: start
  title: ''
  type: Portal
  url: https://coinmarketcap.com/api/
- group: docs
  title: ''
  type: Documentation
  url: https://coinmarketcap.com/api/documentation/v1/
- group: commercial
  title: ''
  type: Pricing
  url: https://coinmarketcap.com/api/pricing/
- group: start
  title: ''
  type: Sandbox
  url: https://sandbox-api.coinmarketcap.com
- group: commercial
  href: https://artifacts.apis.io/coinmarketcap/plans/coinmarketcap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coinmarketcap-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/coinmarketcap/rate-limits/coinmarketcap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coinmarketcap-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coinmarketcap/finops/coinmarketcap-finops.yml
  title: ''
  type: FinOps
  url: finops/coinmarketcap-finops.yml
created: '2026-05-08'
description: CoinMarketCap is the leading crypto market data and rankings platform. The CoinMarketCap Pro API exposes 40+ REST endpoints covering cryptocurrency listings, quotes, OHLCV, exchange data, DEX/on-chain data, derivatives, global metrics, Fear and Greed index, content, and tools. Most data refreshes every 1 minute. Authentication uses an X-CMC_PRO_API_KEY header.
finops:
- has_sources: true
  method: generated
  name: CoinMarketCap Finops
  primary_unit: ''
  service_category: Crypto Market Data
  slug: coinmarketcap-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coinmarketcap.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.coinmarketcap.com over HTTP.
  name: CoinMarketCap MCP Server
  slug: coinmarketcap
modified: '2026-10-06'
name: CoinMarketCap
nav: Providers
network: true
overview: 'CoinMarketCap is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Web3, Cryptocurrency, Market Data, Rankings, and Decentralized Exchange.


  CoinMarketCap''s developer surface includes engineering blog, developer portal, documentation, pricing, sandbox, and 7 more developer resources.'
plans:
- name: CoinMarketCap Plans Pricing
  plan_count: 6
  slug: coinmarketcap-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 8
  name: CoinMarketCap Rate Limits
  slug: coinmarketcap-rate-limits
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 20.6
      score: 7.4
      weight: 0.15
    base: 16.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.93
  coverage:
    artifact_dirs: 9
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 24.4
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 14.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coinmarketcap/coinmarketcap-2026-06-20T174738.png
security:
- kind: domain-security
  name: CoinMarketCap Domain Security
  slug: coinmarketcap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: coinmarketcap
tags:
- Web3
- Cryptocurrency
- Market Data
- Rankings
- Decentralized Exchange
website: https://coinmarketcap.com
---
