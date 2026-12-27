---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Bithumb Agentic Access
  operation_count: 19
  slug: bithumb-agentic-access
  summary_line: 19 operations · 7 acting
api_count: 1
apis:
- description: Real-time WebSocket API for streaming market data including tickers, order books, and trade executions, as well as authenticated streams for personal order updates and account changes.
  name: Bithumb WebSocket API
  slug: bithumb-websocket-api
- baseURL: https://api.bithumb.com
  baseurl_source: declared
  description: Asset account management
  name: Bithumb Account API
  slug: bithumb-account-api
- baseURL: https://api.bithumb.com
  baseurl_source: declared
  description: Server time and configuration
  name: Bithumb General API
  slug: bithumb-general-api
- baseURL: https://api.bithumb.com
  baseurl_source: declared
  description: Public spot market data endpoints
  name: Bithumb Market Data API
  slug: bithumb-market-data-api
- baseURL: https://api.bithumb.com
  baseurl_source: declared
  description: Authenticated spot order management
  name: Bithumb Spot Trading API
  slug: bithumb-spot-trading-api
- baseURL: https://api.bithumb.com
  baseurl_source: declared
  description: Deposit and withdrawal history
  name: Bithumb Wallet API
  slug: bithumb-wallet-api
artifact_total: 23
collections:
- collection_type: open
  name: Bithumb Global REST Account API
  slug: open-bithumb-account-api
- collection_type: open
  name: Bithumb Global REST Account General API
  slug: open-bithumb-general-api
- collection_type: open
  name: Bithumb Global REST Account Market Data API
  slug: open-bithumb-market-data-api
- collection_type: open
  name: Bithumb Global REST Account Spot Trading API
  slug: open-bithumb-spot-trading-api
- collection_type: open
  name: Bithumb Global REST Account Wallet API
  slug: open-bithumb-wallet-api
common:
- group: other
  href: https://artifacts.apis.io/bithumb/capabilities/bithumb-capability-edges.yml
  title: Bithumb Business Capability Map
  type: CapabilityMap
  url: capabilities/bithumb-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/bithumb/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/bithumb/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bithumb/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/bithumb-pro/bithumb.pro-official-api-docs/issues
- group: agent
  href: https://artifacts.apis.io/bithumb/agentic-access/bithumb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bithumb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bithumb/security/bithumb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bithumb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bithumb/authentication/bithumb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bithumb-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.bithumb.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.bithumb.com
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.bithumb.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://apidocs.bithumb.com/changelog
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/bithumb-pro/bithumb.pro-official-api-docs
- group: auth
  title: ''
  type: Authentication
  url: https://apidocs.bithumb.com/docs/authentication
- group: operate
  title: ''
  type: Support
  url: https://www.bithumb.com/u1/US139
- group: company
  title: ''
  type: Blog
  url: https://rss.blog.naver.com/bithumb_official.xml
created: '2026-06-13'
description: Bithumb is South Korea's leading cryptocurrency exchange platform offering REST and WebSocket APIs for spot trading across KRW, BTC, and USDT markets. The APIs cover market data, order management, account management, deposit and withdrawal operations, and real-time streaming for 396+ cryptocurrencies.
examples:
- key_count: 4
  name: Get Orderbook
  slug: get-orderbook
- key_count: 4
  name: Get Ticker
  slug: get-ticker
- key_count: 4
  name: Place Order
  slug: place-order
finops:
- has_sources: true
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bithumb.png
json_schemas:
- name: Bithumb Spot Order
  property_count: 11
  slug: order
- name: Bithumb Spot Ticker
  property_count: 6
  slug: ticker
layout: provider
modified: '2026-06-13'
name: Bithumb
nav: Providers
network: true
overview: 'Bithumb publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, General API, Market Data API, and 3 more. Tagged areas include Cryptocurrency, Exchange, Trading, South Korea, and KRW.


  The Bithumb catalog on APIs.io includes 1 Spectral governance ruleset.


  Bithumb''s developer surface includes authentication, documentation, changelog, support, engineering blog, and 11 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 27
rate_limits:
- limit_count: 1
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Bithumb — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: bithumb-jsonschema-spectral-rules
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 20.6
      score: 14.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.13
  coverage:
    artifact_dirs: 18
    catalog_earned: 44.3
    catalog_earned_first_party: 0.0
    catalog_gap: 70.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 9.8
    contract_quality: 48.9
    developer_ergonomics: 19.8
    discoverability: 66.1
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 27.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bithumb/bithumb-2026-06-20T173314.png
security:
- kind: authentication
  name: Bithumb Authentication
  slug: bithumb-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Bithumb Domain Security
  slug: bithumb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bithumb
tags:
- Cryptocurrency
- Exchange
- Trading
- South Korea
- KRW
- Bitcoin
- Market Data
- WebSocket
website: https://www.bithumb.com
---
