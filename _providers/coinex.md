---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    error_semantics: false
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The primary HTTP REST API for CoinEx, providing access to spot trading, futures, perpetual contracts, account management, asset operations, market data, and referral endpoints. Authentication uses HMA
  name: CoinEx REST API v2
  slug: coinex-rest-api-v2
- description: Real-time WebSocket API for CoinEx spot markets. Supports streaming subscriptions for market depth, trade feeds, K-line data, and account/order updates. Responses use zip compression.
  name: CoinEx WebSocket API v2 - Spot
  slug: coinex-websocket-api-v2-spot
- description: Real-time WebSocket API for CoinEx futures and perpetual contract markets. Supports streaming subscriptions for market depth, funding rates, position updates, and order events. Responses use zip compr
  name: CoinEx WebSocket API v2 - Futures
  slug: coinex-websocket-api-v2-futures
artifact_total: 8
common:
- group: company
  title: ''
  type: Blog
  url: https://www.coinex.com/blog/
- group: company
  title: ''
  type: Website
  url: https://www.coinex.com/
- group: auth
  href: https://artifacts.apis.io/coinex/security/coinex-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coinex-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coinex/security/coinex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coinex-domain-security.yml
- group: start
  title: ''
  type: Console
  url: https://www.coinex.com/en/apikey
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coinex.com/api/v2/
- group: auth
  title: ''
  type: Authentication
  url: https://docs.coinex.com/api/v2/authorization
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.coinex.com/api/v2/rate-limit
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.coinex.com/api/v2/changelog
- group: other
  title: ''
  type: Fees
  url: https://www.coinex.com/en/fees
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coinex.com/en/service
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.coinex.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/coinexcom
- group: start
  title: ''
  type: GitHubDemoRepo
  url: https://github.com/coinexcom/coinex_api_demo
- group: agent
  title: ''
  type: GitHubMCPServer
  url: https://github.com/coinexcom/coinex_mcp_server
- group: build
  title: ''
  type: PythonSDK
  url: https://github.com/ccxt/coinex-python
- group: build
  title: ''
  type: DotNetSDK
  url: https://www.nuget.org/packages/CoinEx.Net
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/coinex/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/coinex/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/coinex/refs/heads/main/finops/finops.yml
- group: commercial
  href: https://artifacts.apis.io/coinex/terms/coinex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coinex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coinex/eligibility/coinex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coinex-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coinex/ai-preferences/coinex-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coinex-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coinex/data-license/coinex-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coinex-data-license.yml
created: '2026-06-13'
description: CoinEx is a global cryptocurrency exchange offering REST and WebSocket APIs for spot trading, futures, perpetual contracts, market data, order management, asset operations, and sub-account administration. API v2 launched January 2024 with unified authentication, restructured endpoints, and per-second rate limiting.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coinex.png
layout: provider
modified: '2026-10-06'
name: CoinEx
nav: Providers
network: true
overview: 'CoinEx is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Exchange, Spot Trading, Futures, and Perpetual Contracts.


  CoinEx''s developer surface includes engineering blog, developer console, documentation, authentication, changelog, GitHub presence, and 18 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 6
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.06
      facet: regulatory
      mean: 20.6
      score: 27.7
      weight: 0.15
    base: 23.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.3
  coverage:
    artifact_dirs: 13
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 78.6
    operational_transparency: 28.6
  previous_composite: 24.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 27.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coinex/coinex-2026-06-20T174731.png
security:
- kind: domain-security
  name: CoinEx Domain Security
  slug: coinex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CoinEx Vulnerability Disclosure
  slug: coinex-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: coinex
tags:
- Cryptocurrency
- Exchange
- Spot Trading
- Futures
- Perpetual Contracts
- Market Data
- WebSocket
- Finance
website: https://www.coinex.com/
---
