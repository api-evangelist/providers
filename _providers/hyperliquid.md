---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Hyperliquid Agentic Access
  operation_count: 1
  slug: hyperliquid-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Public REST API for the Hyperliquid exchange. Read endpoints expose market metadata, order books, candles, trades, funding rates, user state, open orders, fills, and historical data. Write endpoints (
  name: Hyperliquid REST API
  slug: rest-api
- description: Real-time WebSocket feed delivering order-book deltas, trades, candles, BBO, user fills, user funding, user-events, and active asset context. Also supports WebSocket-based POST actions for low-latency
  name: Hyperliquid WebSocket API
  slug: websocket-api
- description: Official Python SDK for the Hyperliquid REST and WebSocket APIs. Handles EIP-712 signing, action serialization, websocket subscription management, and typed wrappers for market and trading endpoints.
  name: Hyperliquid Python SDK
  slug: python-sdk
- description: Official Rust SDK for the Hyperliquid REST and WebSocket APIs, suited for high-performance market-making and trading clients.
  name: Hyperliquid Rust SDK
  slug: rust-sdk
- description: Open-source Hyperliquid validator / non-validating node distribution used to participate in the HyperBFT consensus network and serve HyperCore + HyperEVM state.
  name: Hyperliquid Node
  slug: node
- description: EVM-compatible JSON-RPC endpoint exposed by Hyperliquid for deploying and interacting with smart contracts on HyperEVM (chain ID 999), executed alongside HyperCore.
  name: HyperEVM JSON-RPC
  slug: hyperevm-rpc
- baseURL: https://api.hyperliquid.xyz
  baseurl_source: declared
  description: The Info API from Hyperliquid — 1 operation(s) for info.
  name: Hyperliquid Info API
  phrasing_intents:
  - id: postInfo
    intent: Query exchange and user info
    question: What are my open orders on Hyperliquid?
  phrasing_ops: 1
  slug: hyperliquid-info-api
artifact_total: 24
asyncapis:
- description: AsyncAPI 2.6 specification for the Hyperliquid public WebSocket API. Clients connect to wss://api.hyperliquid.xyz/ws (mainnet) or wss://api.hyperliquid-testnet.xyz/ws (testnet) and send subscribe / un
  name: Hyperliquid WebSocket API
  slug: hyperliquid-asyncapi
collections:
- collection_type: open
  name: Hyperliquid Info API
  slug: open-hyperliquid-info-api
- collection_type: open
  name: Hyperliquid Info API
  slug: open-hyperliquid
common:
- group: design
  href: https://artifacts.apis.io/hyperliquid/rules/hyperliquid-rules.yml
  title: ''
  type: Spectral
  url: rules/hyperliquid-rules.yml
- group: design
  href: https://artifacts.apis.io/hyperliquid/rules/hyperliquid-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/hyperliquid-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/hyperliquid/json-ld/hyperliquid-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hyperliquid-context.jsonld
- group: design
  href: https://artifacts.apis.io/hyperliquid/vocabulary/hyperliquid-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hyperliquid-vocabulary.yml
- group: docs
  href: https://artifacts.apis.io/hyperliquid/asyncapi/hyperliquid-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/hyperliquid-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/hyperliquid/data-model/hyperliquid-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hyperliquid-data-model.yml
- group: design
  href: https://artifacts.apis.io/hyperliquid/errors/hyperliquid-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hyperliquid-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hyperliquid/conformance/hyperliquid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hyperliquid-conformance.yml
- group: other
  href: https://artifacts.apis.io/hyperliquid/overlays/hyperliquid-info-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hyperliquid-info-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/hyperliquid/hosts/hyperliquid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hyperliquid-hosts.yml
- group: build
  href: https://artifacts.apis.io/hyperliquid/integrations/hyperliquid-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hyperliquid-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hyperliquid/vendors/hyperliquid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hyperliquid-vendors.yml
- group: build
  href: https://artifacts.apis.io/hyperliquid/packages/hyperliquid-packages.yml
  title: ''
  type: SDKs
  url: packages/hyperliquid-packages.yml
- group: build
  href: https://artifacts.apis.io/hyperliquid/packages/hyperliquid-packages.yml
  title: ''
  type: Packages
  url: packages/hyperliquid-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://hyperliquid.xyz/news
- group: other
  href: https://artifacts.apis.io/hyperliquid/capabilities/hyperliquid-capability-edges.yml
  title: Hyperliquid Business Capability Map
  type: CapabilityMap
  url: capabilities/hyperliquid-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/hyperliquid/plans/hyperliquid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hyperliquid-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hyperliquid/rate-limits/hyperliquid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hyperliquid-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hyperliquid/finops/hyperliquid-finops.yml
  title: ''
  type: FinOps
  url: finops/hyperliquid-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/hyperliquid-dex/hyperliquid-python-sdk/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/hyperliquid-dex/hyperliquid-python-sdk/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/hyperliquid-dex/hyperliquid-python-sdk/blob/master/SECURITY.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/hyperliquid-dex/hyperliquid-python-sdk/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/hyperliquid/agentic-access/hyperliquid-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hyperliquid-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hyperliquid/security/hyperliquid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyperliquid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hyperliquid.xyz
- group: other
  title: ''
  type: Foundation
  url: https://hyperfoundation.org
- group: docs
  title: ''
  type: Documentation
  url: https://hyperliquid.gitbook.io/hyperliquid-docs
- group: build
  title: ''
  type: GitHub
  url: https://github.com/hyperliquid-dex
- group: other
  title: ''
  type: App
  url: https://app.hyperliquid.xyz
- group: other
  title: ''
  type: Stats
  url: https://stats.hyperliquid.xyz
- group: company
  title: ''
  type: Twitter
  url: https://x.com/HyperliquidX
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/hyperliquid
coverage:
  checked: '2026-12-09'
  detail: No OpenAPI or other machine‑readable contract was found at the API host (all standard paths returned 404).
  evidence:
  - status: 404
    url: https://api.hyperliquid.xyz/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-23'
description: Hyperliquid is a high-performance Layer 1 blockchain (HyperBFT consensus, HyperCore + HyperEVM execution) best known for its native perpetual futures and spot DEX with capacity for hundreds of thousands of orders per second. Developers and traders interact with Hyperliquid through a public REST and WebSocket API at api.hyperliquid.xyz for trading, order management, market data, and account state. Official Python and Rust SDKs wrap the API, and the node, order-book server, and HyperEVM tooling are open-sourced under the hyperliquid-dex GitHub organization.
finops:
- has_sources: false
  method: generated
  name: Hyperliquid Finops
  primary_unit: ''
  service_category: API
  slug: hyperliquid-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hyperliquid.png
json_schemas:
- name: CandleSnapshotRequest
  property_count: 2
  slug: hyperliquid-candle-snapshot-request
- name: L2BookRequest
  property_count: 4
  slug: hyperliquid-l2-book-request
- name: OpenOrdersRequest
  property_count: 2
  slug: hyperliquid-open-orders-request
- name: OrderStatusRequest
  property_count: 3
  slug: hyperliquid-order-status-request
- name: UserFillsByTimeRequest
  property_count: 5
  slug: hyperliquid-user-fills-by-time-request
- name: UserFillsRequest
  property_count: 3
  slug: hyperliquid-user-fills-request
jsonld:
- class_count: 15
  name: Hyperliquid Context
  property_count: 11
  slug: hyperliquid-context
layout: provider
modified: '2026-05-29'
name: Hyperliquid
nav: Providers
network: true
overview: 'Hyperliquid publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including WebSocket API, Info API, and 5 more. Tagged areas include DeFi, Perpetuals, Decentralized Exchange, Layer 1, and Trading.


  The Hyperliquid catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Hyperliquid''s developer surface includes documentation, GitHub presence, and 31 more developer resources.'
plans:
- name: Hyperliquid Plans Pricing
  plan_count: 1
  slug: hyperliquid-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 2
  name: Hyperliquid Rate Limits
  slug: hyperliquid-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Hyperliquid — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: hyperliquid-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Hyperliquid API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: hyperliquid-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 20.6
      score: 16.0
      weight: 0.15
    - against: base
      contribution: 2.4
      facet: open_source
      score: 60.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.03
  coverage:
    artifact_dirs: 30
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 22.0
    contract_quality: 68.9
    developer_ergonomics: 20.9
    discoverability: 67.9
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 60.0
  previous_composite: 37.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hyperliquid/hyperliquid-2026-06-20T183045.png
security:
- kind: domain-security
  name: Hyperliquid Domain Security
  slug: hyperliquid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hyperliquid
tags:
- DeFi
- Perpetuals
- Decentralized Exchange
- Layer 1
- Trading
- Order Book
- HyperEVM
- Real-Time
website: https://hyperliquid.xyz
---
