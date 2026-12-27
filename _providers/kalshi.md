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
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 1
  name: Kalshi Agentic Access
  operation_count: 118
  slug: kalshi-agentic-access
  summary_line: 118 operations · 38 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Demo / sandbox environment for the Kalshi Trade API - mirrors production semantics with simulated balances and markets for safe development and automated testing.
  name: Kalshi Trade API (Demo)
  slug: trade-api-demo
- description: Real-time streaming feed for market data, order book updates, fills, and portfolio events on Kalshi. Documented as an AsyncAPI spec alongside the OpenAPI REST surface.
  name: Kalshi WebSocket Streaming API
  slug: websocket
- description: Machine-readable AsyncAPI description of the Kalshi WebSocket streaming API. Suitable for generating async clients and documenting message schemas.
  name: Kalshi AsyncAPI Specification
  slug: asyncapi
- description: Official Python starter / SDK published by Kalshi for connecting to the Trade REST API and WebSocket streams. Includes request signing, authentication helpers, and example trading flows.
  name: Kalshi Python Starter Kit
  slug: python-starter
- baseURL: https://api.elections.kalshi.com/trade-api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The account API from Kalshi — 2 operation(s) for account.
  name: Kalshi Account API
  slug: kalshi-account-api
- baseURL: https://api.elections.kalshi.com/trade-api/v2
  baseurl_source: declared
  description: API key management endpoints
  name: Kalshi API Keys API
  slug: kalshi-api-keys-api
- baseURL: https://api.elections.kalshi.com/trade-api/v2
  baseurl_source: declared
  description: Request-for-quote (RFQ) endpoints
  name: Kalshi Communications API
  slug: kalshi-communications-api
- baseURL: https://api.elections.kalshi.com/trade-api/v2
  baseurl_source: declared
  conformant_ops: 2
  description: Event endpoints
  name: Kalshi Events API
  slug: kalshi-events-api
- baseURL: https://api.elections.kalshi.com/trade-api/v2
  baseurl_source: declared
  conformant_ops: 3
  description: Exchange status and information endpoints
  name: Kalshi Exchange API
  slug: kalshi-exchange-api
- baseURL: https://api.elections.kalshi.com/trade-api/v2
  baseurl_source: declared
  description: FCM member specific endpoints
  name: Kalshi Fcm API
  slug: kalshi-fcm-api
- baseURL: https://api.elections.kalshi.com/trade-api/v2
  baseurl_source: declared
  conformant_ops: 3
  description: The historical API from Kalshi — 7 operation(s) for historical.
  name: Kalshi Historical API
  slug: kalshi-historical-api
- baseURL: https://api.elections.kalshi.com/trade-api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Incentive program endpoints
  name: Kalshi Incentive Programs API
  slug: kalshi-incentive-programs-api
- baseURL: https://api.elections.kalshi.com/trade-api/v2
  baseurl_source: declared
  description: Live data endpoints
  name: Kalshi Live Data API
  slug: kalshi-live-data-api
- baseURL: https://api.elections.kalshi.com/trade-api/v2
  baseurl_source: declared
  conformant_ops: 2
  description: The market API from Kalshi — 9 operation(s) for market.
  name: Kalshi Market API
  slug: kalshi-market-api
- baseURL: https://api.elections.kalshi.com/trade-api/v2
  baseurl_source: declared
  description: Milestone endpoints
  name: Kalshi Milestone API
  slug: kalshi-milestone-api
- baseURL: https://api.elections.kalshi.com/trade-api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Multivariate event collection endpoints
  name: Kalshi Multivariate API
  slug: kalshi-multivariate-api
- baseURL: https://api.elections.kalshi.com/trade-api/v2
  baseurl_source: declared
  description: Order group management endpoints
  name: Kalshi Order Groups API
  slug: kalshi-order-groups-api
- baseURL: https://api.elections.kalshi.com/trade-api/v2
  baseurl_source: declared
  description: Order management endpoints
  name: Kalshi Orders API
  slug: kalshi-orders-api
- baseURL: https://api.elections.kalshi.com/trade-api/v2
  baseurl_source: declared
  description: Portfolio and balance information endpoints
  name: Kalshi Portfolio API
  slug: kalshi-portfolio-api
- baseURL: https://api.elections.kalshi.com/trade-api/v2
  baseurl_source: declared
  description: Search and filtering endpoints
  name: Kalshi Search API
  slug: kalshi-search-api
- baseURL: https://api.elections.kalshi.com/trade-api/v2
  baseurl_source: declared
  description: Structured targets endpoints
  name: Kalshi Structured Targets API
  slug: kalshi-structured-targets-api
artifact_total: 47
asyncapis:
- description: Real-time WebSocket streaming feed for the Kalshi CFTC-regulated event contracts exchange. Publishes orderbook updates, public trades, market tickers, user orders, user fills, market positions, market
  name: Kalshi WebSocket Streaming API
  slug: kalshi-asyncapi
collections:
- collection_type: open
  name: Kalshi Trade API Manual Endpoints account API
  slug: open-kalshi-account-api
- collection_type: open
  name: Kalshi Trade API Manual Endpoints account api-keys API
  slug: open-kalshi-api-keys-api
- collection_type: open
  name: Kalshi Trade API Manual Endpoints account communications API
  slug: open-kalshi-communications-api
- collection_type: open
  name: Kalshi Trade API Manual Endpoints account events API
  slug: open-kalshi-events-api
- collection_type: open
  name: Kalshi Trade API Manual Endpoints account exchange API
  slug: open-kalshi-exchange-api
- collection_type: open
  name: Kalshi Trade API Manual Endpoints account fcm API
  slug: open-kalshi-fcm-api
- collection_type: open
  name: Kalshi Trade API Manual Endpoints account historical API
  slug: open-kalshi-historical-api
- collection_type: open
  name: Kalshi Trade API Manual Endpoints account incentive-programs API
  slug: open-kalshi-incentive-programs-api
- collection_type: open
  name: Kalshi Trade API Manual Endpoints account live-data API
  slug: open-kalshi-live-data-api
- collection_type: open
  name: Kalshi Trade API Manual Endpoints account market API
  slug: open-kalshi-market-api
- collection_type: open
  name: Kalshi Trade API Manual Endpoints account milestone API
  slug: open-kalshi-milestone-api
- collection_type: open
  name: Kalshi Trade API Manual Endpoints account multivariate API
  slug: open-kalshi-multivariate-api
- collection_type: open
  name: Kalshi Trade API Manual Endpoints account order-groups API
  slug: open-kalshi-order-groups-api
- collection_type: open
  name: Kalshi Trade API Manual Endpoints account orders API
  slug: open-kalshi-orders-api
- collection_type: open
  name: Kalshi Trade API Manual Endpoints account portfolio API
  slug: open-kalshi-portfolio-api
- collection_type: open
  name: Kalshi Trade API Manual Endpoints account search API
  slug: open-kalshi-search-api
- collection_type: open
  name: Kalshi Trade API Manual Endpoints account structured-targets API
  slug: open-kalshi-structured-targets-api
- collection_type: open
  name: Kalshi Trade API Manual Endpoints
  slug: open-kalshi
common:
- group: commercial
  href: https://artifacts.apis.io/kalshi/plans/kalshi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kalshi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kalshi/rate-limits/kalshi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kalshi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kalshi/finops/kalshi-finops.yml
  title: ''
  type: FinOps
  url: finops/kalshi-finops.yml
- group: other
  href: https://artifacts.apis.io/kalshi/capabilities/kalshi-capability-edges.yml
  title: Kalshi Business Capability Map
  type: CapabilityMap
  url: capabilities/kalshi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kalshi/agentic-access/kalshi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kalshi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kalshi/security/kalshi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kalshi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kalshi/authentication/kalshi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kalshi-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://kalshi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kalshi.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kalshi.com/api-reference
- group: operate
  title: ''
  type: Help
  url: https://help.kalshi.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Kalshi
- group: commercial
  title: ''
  type: Developer Agreement
  url: https://kalshi.com/developer-agreement
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kalshi/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.kalshi.com/llms.txt
created: '2026-05-23'
description: Kalshi is a CFTC-regulated US exchange for binary event contracts on real-world outcomes - elections, economics, weather, sports, and more. The platform exposes a public REST trading API and WebSocket streams for market data, orders, positions, and portfolio actions, with a published OpenAPI 3 specification and AsyncAPI definition for the streaming surface. A demo environment mirrors production for safe development. Official Python and community SDKs are provided.
finops:
- has_sources: false
  method: generated
  name: Kalshi Finops
  primary_unit: ''
  service_category: API
  slug: kalshi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kalshi.png
layout: provider
modified: '2026-05-29'
name: Kalshi
nav: Providers
network: true
overview: 'Kalshi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including WebSocket Streaming API, AsyncAPI Specification, Account API, and 18 more. Tagged areas include Prediction Markets, Event Contracts, Exchange, CFTC, and Trading.


  The Kalshi catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Kalshi''s developer surface includes authentication, documentation, API reference, GitHub presence, and 11 more developer resources.'
plans:
- name: Kalshi Plans Pricing
  plan_count: 1
  slug: kalshi-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: Kalshi Rate Limits
  slug: kalshi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Kalshi — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: kalshi-asyncapi-spectral-rules
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 20.6
      score: 13.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.2
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.8
    catalog_earned_first_party: 0.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 11.4
    contract_quality: 62.3
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 30.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kalshi/kalshi-2026-06-20T183909.png
security:
- kind: authentication
  name: Kalshi Authentication
  slug: kalshi-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Kalshi Domain Security
  slug: kalshi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kalshi
tags:
- Prediction Markets
- Event Contracts
- Exchange
- CFTC
- Trading
- Markets
- Real-Time
website: https://kalshi.com/
---
