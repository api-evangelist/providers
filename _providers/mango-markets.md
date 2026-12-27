---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: wss://fills.mngo.cloud
  baseurl_source: declared
  description: Low-latency WebSocket feed (service-mango-fills) that parses Mango V4 Perp and Openbook event queues and emits individual fill events as they are processed by the validator. Supports getMarkets discov
  name: Mango v4 Fills Feed
  slug: fills-feed
- baseURL: wss://orderbook.mngo.cloud
  baseurl_source: declared
  description: Low-latency WebSocket feed (service-mango-orderbook) that parses Mango V4 Perp and Openbook spot bookside accounts and emits L2 (price / quantity) and L3 (per-order) checkpoints and per-side delta upd
  name: Mango v4 Orderbook Feed
  slug: orderbook-feed
artifact_total: 5
asyncapis:
- description: 'AsyncAPI definition for the two public Mango Markets v4 WebSocket feed services operated by Blockworks Foundation: the Fills Feed (service-mango-fills) and the Orderbook Feed (service-mango-orderbook)'
  name: Mango Markets v4 Feeds API
  slug: mango-markets-feeds-asyncapi
common:
- group: auth
  href: https://artifacts.apis.io/mango-markets/security/mango-markets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mango-markets-domain-security.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/blockworks-foundation/mango-feeds/issues
- group: commercial
  title: AGPL-3.0
  type: License
  url: https://github.com/blockworks-foundation/mango-feeds/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://mango.markets
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mango.markets
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blockworks-foundation
- group: build
  title: mango-feeds
  type: SourceCode
  url: https://github.com/blockworks-foundation/mango-feeds
created: '2026-05-30'
description: Mango Markets is a decentralized derivatives exchange and money market built on Solana, operated by the Blockworks Foundation. Mango v4 introduces unified margin accounts that combine spot trading, perpetual futures, and borrow/lend in a single risk engine, settled by the on-chain Mango v4 program. Beyond the on-chain program and the TypeScript client, the project exposes low-latency public market-data feeds through the mango-feeds geyser services - the Fills Feed (service-mango-fills, fills.mngo.cloud) and the Orderbook Feed (service-mango-orderbook, orderbook.mngo.cloud) - which stream fill events and L2/L3 orderbook state for Mango V4 Perp markets and Openbook spot markets over WebSocket.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mango-markets.png
layout: provider
modified: '2026-05-30'
name: Mango Markets
nav: Providers
network: true
overview: 'Mango Markets is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Mango v4 Fills Feed and Mango v4 Orderbook Feed. Tagged areas include Cryptocurrency, DeFi, Decentralized Exchange, Perpetual Futures, and Spot.


  The Mango Markets catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Mango Markets'' developer surface includes documentation and 6 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Mango Markets — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 4
  slug: mango-markets-asyncapi-spectral-rules
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -3.09
      facet: regulatory
      mean: 20.6
      score: 0.0
      weight: 0.15
    - against: base
      contribution: -2.1
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 20.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.79
  coverage:
    artifact_dirs: 6
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 35.4
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 4.8
  open_source:
    applies: true
    score: 0.0
  previous_composite: 15.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mango Markets Domain Security
  slug: mango-markets-domain-security
  summary_line: TLSv1.3
slug: mango-markets
tags:
- Cryptocurrency
- DeFi
- Decentralized Exchange
- Perpetual Futures
- Spot
- Margin
- Order Book
- Fills
- Market Data
- WebSocket
- Solana
website: https://mango.markets
---
