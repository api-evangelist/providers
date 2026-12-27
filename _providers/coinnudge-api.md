---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST HTTP API returning JSON/CSV for crypto market datasets. Includes a free Research scope (no paid key required) and a paid Market Events v1 scope with versioned releases, schema, manifest, and chec
  name: CoinNudge Data API
  slug: coinnudge-data-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/coinnudge-api/rate-limits/coinnudge-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coinnudge-api-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://coinnudge.site/
- group: auth
  href: https://artifacts.apis.io/coinnudge-api/security/coinnudge-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coinnudge-api-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/coinnudge-api/plans/coinnudge-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coinnudge-api-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coinnudge-api/conformance/coinnudge-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coinnudge-api-conformance.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://coinnudge.site/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coinnudge.site/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coinnudge.site/privacy
- group: operate
  title: ''
  type: Support
  url: https://coinnudge.site/about
created: '2026-09-13'
description: CoinNudge Data provides a REST HTTP API returning JSON/CSV for cryptocurrency market data, including a free Research API with current derived datasets (market breadth, dominance, funding/OI, liquidations, volatility, listings) and a paid Market Events v1 product with versioned event/control study data for major Binance Spot pairs. Operated by LUMOS AI TECHNOLOGY CO LTD.
layout: provider
mcp_servers:
- description: No official hosted or local MCP server was found for CoinNudge (no /mcp endpoint, no npm/PyPI package, no mention in docs or llms.txt). This is a DERIVED candidate tool list mapped from the documented
  name: CoinNudge Data API MCP (candidate)
  slug: coinnudge-data-api-mcp-candidate
modified: '2026-09-13'
name: CoinNudge API
nav: Providers
network: true
overview: 'CoinNudge API is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Market Data, Trading, Quantitative Finance, and Research.


  CoinNudge API''s developer surface includes pricing, support, and 7 more developer resources.'
plans:
- name: CoinNudge API Plans Pricing
  plan_count: 5
  slug: coinnudge-api-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 3
  name: CoinNudge API Rate Limits
  slug: coinnudge-api-rate-limits
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 20.6
      score: 23.2
      weight: 0.15
    base: 26.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.95
  coverage:
    artifact_dirs: 14
    catalog_earned: 59.0
    catalog_earned_first_party: 24.0
    catalog_gap: 56.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 69.6
    operational_transparency: 28.6
  previous_composite: 26.9
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coinnudge-api/coinnudge-api-2026-10-11T103125.png
security:
- kind: authentication
  name: CoinNudge API Authentication
  slug: coinnudge-api-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CoinNudge API Domain Security
  slug: coinnudge-api-domain-security
  summary_line: no transport/DNS hardening detected
slug: coinnudge-api
tags:
- Cryptocurrency
- Market Data
- Trading
- Quantitative Finance
- Research
- Derivatives
- Financial Data
- Datasets
website: https://coinnudge.site/
---
