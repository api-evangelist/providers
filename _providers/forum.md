---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Forum Agentic Access
  operation_count: 24
  slug: forum-agentic-access
  summary_line: 24 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.forum.market/v1
  baseurl_source: declared
  description: Account summary and balance
  name: Forum Account API
  slug: forum-account-api
- baseURL: https://api.forum.market/v1
  baseurl_source: declared
  conformant_ops: 2
  description: Exchange status and server time
  name: Forum Exchange API
  slug: forum-exchange-api
- baseURL: https://api.forum.market/v1
  baseurl_source: declared
  description: Trade execution history
  name: Forum Fills API
  slug: forum-fills-api
- baseURL: https://api.forum.market/v1
  baseurl_source: declared
  description: Funding rates and history
  name: Forum Funding API
  slug: forum-funding-api
- baseURL: https://api.forum.market/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Attention index values and history
  name: Forum Indices API
  slug: forum-indices-api
- baseURL: https://api.forum.market/v1
  baseurl_source: declared
  description: Order books, tickers, trades, and candles
  name: Forum Market Data API
  slug: forum-market-data-api
- baseURL: https://api.forum.market/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Market listings and details
  name: Forum Markets API
  slug: forum-markets-api
- baseURL: https://api.forum.market/v1
  baseurl_source: declared
  description: Order placement, cancellation, and queries
  name: Forum Orders API
  slug: forum-orders-api
- baseURL: https://api.forum.market/v1
  baseurl_source: declared
  description: Open position data
  name: Forum Positions API
  slug: forum-positions-api
arazzos:
- description: 'Check exchange status, list available attention-index markets, inspect one market, place a limit order (idempotent via clientOrderId), confirm the order, then read the resulting account and position. '
  name: Forum — discover a market and place an order
  slug: forum-place-order
artifact_total: 27
asyncapis:
- description: 'Real-time market data and private account updates via WebSocket. ## Connection Connect to `wss://api.forum.market/ws/v1` to establish a WebSocket connection. You must send a `subscribe` command within'
  name: Forum WebSocket Feed
  slug: forum-websocket-asyncapi
collections:
- collection_type: open
  name: Forum Account API
  slug: open-forum-account-api
- collection_type: open
  name: Forum Account Exchange API
  slug: open-forum-exchange-api
- collection_type: open
  name: Forum Account Fills API
  slug: open-forum-fills-api
- collection_type: open
  name: Forum Account Funding API
  slug: open-forum-funding-api
- collection_type: open
  name: Forum Account Indices API
  slug: open-forum-indices-api
- collection_type: open
  name: Forum Account Market Data API
  slug: open-forum-market-data-api
- collection_type: open
  name: Forum Account Markets API
  slug: open-forum-markets-api
- collection_type: open
  name: Forum Account Orders API
  slug: open-forum-orders-api
- collection_type: open
  name: Forum Account Positions API
  slug: open-forum-positions-api
common:
- group: other
  href: https://artifacts.apis.io/forum/capabilities/forum-capability-edges.yml
  title: Forum Business Capability Map
  type: CapabilityMap
  url: capabilities/forum-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://www.forum.market/blog/
- group: company
  title: ''
  type: Website
  url: https://www.forum.market/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.forum.market/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.forum.market/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.forum.market/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.forum.market/api-reference/quick-start
- group: start
  title: ''
  type: Quickstart
  url: https://docs.forum.market/api-reference/quick-start
- group: start
  title: ''
  type: SignUp
  url: https://app.forum.market/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://forum-legal.s3.us-east-2.amazonaws.com/terms-of-service.pdf
- group: operate
  title: ''
  type: Support
  url: https://docs.forum.market/guide/feedback
- group: operate
  href: https://artifacts.apis.io/forum/changelog/forum-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/forum-changelog.yml
- group: docs
  href: https://artifacts.apis.io/forum/openapi/_original/forum-openapi-original.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/forum-openapi-original.yml
- group: docs
  href: https://artifacts.apis.io/forum/asyncapi/forum-websocket-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/forum-websocket-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/forum/asyncapi/forum-websocket-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/forum-websocket-asyncapi.yml
- group: auth
  href: https://artifacts.apis.io/forum/authentication/forum-authentication.yml
  title: ''
  type: Authentication
  url: authentication/forum-authentication.yml
- group: design
  href: https://artifacts.apis.io/forum/conventions/forum-conventions.yml
  title: ''
  type: Conventions
  url: conventions/forum-conventions.yml
- group: design
  href: https://artifacts.apis.io/forum/conventions/forum-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/forum-conventions.yml
- group: operate
  href: https://artifacts.apis.io/forum/rate-limits/forum-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/forum-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/forum/errors/forum-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/forum-error-codes.yml
- group: design
  href: https://artifacts.apis.io/forum/lifecycle/forum-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/forum-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/forum/data-model/forum-data-model.yml
  title: ''
  type: DataModel
  url: data-model/forum-data-model.yml
- group: design
  href: https://artifacts.apis.io/forum/conformance/forum-conformance.yml
  title: ''
  type: Conformance
  url: conformance/forum-conformance.yml
- group: agent
  href: https://artifacts.apis.io/forum/agentic-access/forum-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/forum-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/forum/security/forum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forum-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/forum/well-known/forum-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/forum-well-known.yml
- group: agent
  href: https://artifacts.apis.io/forum/mcp/forum-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/forum-mcp.yml
- group: agent
  href: https://artifacts.apis.io/forum/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/forum/llms/forum-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/forum-llms.txt
- group: other
  href: https://artifacts.apis.io/forum/overlays/forum-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/forum-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/forum/arazzo/forum-place-order.yml
  title: Discover a market and place an order
  type: Arazzo
  url: arazzo/forum-place-order.yml
- group: commercial
  href: https://artifacts.apis.io/forum/terms/forum-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/forum-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/forum/eligibility/forum-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/forum-eligibility.yml
created: '2026-07-17'
description: 'Forum is a centralized exchange offering exposure to engagement-backed assets — "the first exchange to trade on attention." It turns online attention across social, search, and streaming data into measurable, tradable attention indices, then lists continuous perpetual-style futures contracts on top of them so participants can go long or short on cultural relevance as a new asset class. Forum (Y Combinator W26, based in New York City) exposes a full public developer surface: an OpenAPI 3.1 REST API at api.forum.market/v1 for market data, order management, positions, and account queries, and an AsyncAPI 3.0 WebSocket feed at wss://api.forum.market/ws/v1 for real-time order book, ticker, trade, index, and funding updates. Authentication is HMAC-SHA256 request signing with read/trade API-key permissions, and the docs ship an agent-native discovery surface (llms.txt, agent-card, agent-skills, and a documentation MCP server).'
image: https://mintcdn.com/forum-f20ab882/NO88uiJ9um9e-WSg/images/dark.png
layout: provider
mcp_servers:
- description: Search and retrieve Forum documentation (docs knowledge base + OpenAPI specs).
  name: Forum Docs Docs MCP
  slug: forum-docs-docs-mcp
modified: '2026-10-06'
name: Forum
nav: Providers
network: true
overview: 'Forum publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Exchange API, Fills API, and 6 more. Tagged areas include Company, Trading, Exchange, Perpetual Futures, and Market Data.


  The Forum catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Forum''s developer surface includes engineering blog, documentation, API reference, getting-started guide, quickstart, signup flow, support, and 26 more developer resources.'
random_paper: 33
rate_limits:
- limit_count: 5
  name: Forum Rate Limits
  slug: forum-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Forum API Rules
  rule_count: 69
  severity_counts:
    error: 62
    hint: 0
    info: 2
    warn: 5
  slug: forum-rules
score:
  band: developing
  composite: 43.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 20.6
      score: 15.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.58
  coverage:
    artifact_dirs: 32
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 63.6
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 43.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/forum/forum-2026-07-25T215019.png
security:
- kind: authentication
  name: Forum Authentication
  slug: forum-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Forum Domain Security
  slug: forum-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Forum
  slug: forum
  url: https://artifacts.apis.io/forum/skills/forum.md
slug: forum
tags:
- Company
- Trading
- Exchange
- Perpetual Futures
- Market Data
- Attention Economy
- Fintech
- WebSocket
- Real-Time
website: https://www.forum.market/
---
