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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: Public and authenticated REST endpoints for spot and margin trading, including order placement, cancellation, order-book queries, trade history, and account balance management.
  name: Gate API v4 — Spot & Margin
  slug: gate-api-v4-spot-margin
- description: REST and WebSocket interfaces for linear and inverse perpetual futures contracts, including order management, position tracking, funding rates, and settlement data.
  name: Gate API v4 — Futures & Perpetuals
  slug: gate-api-v4-futures-perpetuals
- description: REST endpoints for options trading, including querying available contracts, placing and managing options orders, and retrieving settlement and Greeks data.
  name: Gate API v4 — Options
  slug: gate-api-v4-options
- description: Endpoints for deposit and withdrawal management, transfer between sub-accounts and trading accounts, currency information, and fee schedules.
  name: Gate API v4 — Wallet & Account
  slug: gate-api-v4-wallet-account
- description: 'Real-time WebSocket streams for market data (order books, trades, tickers, candlesticks) and private channels for order updates, balance changes, and position events across spot, futures, and options '
  name: Gate WebSocket API v4
  slug: gate-websocket-api-v4
- description: API provides spot, margin and futures trading operations
  name: Gateio
  slug: gateio
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/gate-io/json-ld/gate-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gate-io-context.jsonld
- group: other
  href: https://artifacts.apis.io/gate-io/hosts/gate-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gate-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/gate-io/integrations/gate-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/gate-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gate-io/vendors/gate-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gate-io-vendors.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/gateio/gatews/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/gateio/gatews/releases
- group: auth
  href: https://artifacts.apis.io/gate-io/security/gate-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gate-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gate.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.gate.com/docs/developers/apiv4/en/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/gateio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gateio
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gate.com/fee
- group: operate
  title: ''
  type: StatusPage
  url: https://www.saashub.com/gate-io-status
- group: other
  title: ''
  type: X
  url: https://x.com/Gate_io
- group: commercial
  href: https://artifacts.apis.io/gate-io/plans/gate-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gate-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gate-io/rate-limits/gate-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gate-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gate-io/finops/gate-io-finops.yml
  title: ''
  type: FinOps
  url: finops/gate-io-finops.yml
created: '2026-06-13'
description: Gate.io is a pioneering cryptocurrency exchange serving over 23 million users globally since 2013. Its Gate API v4 provides REST and WebSocket interfaces for spot, margin, futures, options, and perpetual contract trading, as well as wallet management, earn products, sub-account operations, and comprehensive market data. SDKs are available in Python, Node.js, Java, Go, PHP, C#, and JavaScript, all generated from an OpenAPI specification.
finops:
- has_sources: false
  method: generated
  name: Gate.io Finops
  primary_unit: ''
  service_category: ''
  slug: gate-io-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gate-io.png
jsonld:
- class_count: 0
  name: Gate Io Context
  property_count: 14
  slug: gate-io-context
layout: provider
modified: '2026-06-13'
name: Gate.io
nav: Providers
network: true
overview: 'Gate.io is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Gate API v4 — Spot & Margin, and 5 more. Tagged areas include Cryptocurrency, Exchange, Trading, Spot Trading, and Margin Trading.


  The Gate.io catalog on APIs.io includes 1 JSON-LD context.


  Gate.io''s developer surface includes documentation, pricing, and 15 more developer resources.'
plans:
- name: Gate.io Plans Pricing
  plan_count: 5
  slug: gate-io-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 6
  name: Gate.io Rate Limits
  slug: gate-io-rate-limits
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 20.6
      score: 11.8
      weight: 0.15
    base: 28.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.97
  coverage:
    artifact_dirs: 14
    catalog_earned: 54.0
    catalog_earned_first_party: 0.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 41.3
    developer_ergonomics: 9.3
    discoverability: 78.6
    operational_transparency: 40.5
  previous_composite: 27.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 11.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gate-io/gate-io-2026-06-20T181655.png
security:
- kind: domain-security
  name: Gate.io Domain Security
  slug: gate-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: gate-io
tags:
- Cryptocurrency
- Exchange
- Trading
- Spot Trading
- Margin Trading
- Futures
- Options
- WebSocket
- Market Data
- Wallets
website: https://www.gate.io/
---
