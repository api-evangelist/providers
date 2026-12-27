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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 27.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Sei Agentic Access
  operation_count: 177
  slug: sei-agentic-access
  summary_line: 177 operations · 2 acting
api_count: 2
apis:
- description: Ethereum-compatible JSON-RPC API for interacting with Sei's EVM layer. Supports standard Ethereum methods for sending transactions, querying account balances and code, retrieving block and transaction
  name: Sei EVM JSON-RPC API
  slug: sei-evm-json-rpc-api
- baseURL: https://evm-rpc.sei-apis.com
  baseurl_source: declared
  description: ABCI APIs
  name: Sei ABCI API
  slug: sei-abci-api
- baseURL: https://evm-rpc.sei-apis.com
  baseurl_source: declared
  description: Event subscription APIs
  name: Sei Events API
  slug: sei-events-api
- baseURL: https://evm-rpc.sei-apis.com
  baseurl_source: declared
  description: Evidence APIs
  name: Sei Evidence API
  slug: sei-evidence-api
- baseURL: https://evm-rpc.sei-apis.com
  baseurl_source: declared
  description: Informations about the node APIs
  name: Sei Info API
  slug: sei-info-api
- baseURL: https://evm-rpc.sei-apis.com
  baseurl_source: declared
  description: The Query API from Sei — 129 operation(s) for query.
  name: Sei Query API
  slug: sei-query-api
- baseURL: https://evm-rpc.sei-apis.com
  baseurl_source: declared
  description: The Service API from Sei — 10 operation(s) for service.
  name: Sei Service API
  slug: sei-service-api
- baseURL: https://evm-rpc.sei-apis.com
  baseurl_source: declared
  description: Transactions broadcast APIs
  name: Sei Tx API
  slug: sei-tx-api
- baseURL: https://evm-rpc.sei-apis.com
  baseurl_source: declared
  description: Unsafe APIs
  name: Sei Unsafe API
  slug: sei-unsafe-api
- baseURL: https://evm-rpc.sei-apis.com
  baseurl_source: declared
  description: Subscribe/unsubscribe are reserved for websocket events.
  name: Sei Websocket API
  slug: sei-websocket-api
artifact_total: 25
collections:
- collection_type: open
  name: HTTP API Console ABCI API
  slug: open-sei-abci-api
- collection_type: open
  name: HTTP API Console ABCI Events API
  slug: open-sei-events-api
- collection_type: open
  name: HTTP API Console ABCI Evidence API
  slug: open-sei-evidence-api
- collection_type: open
  name: HTTP API Console ABCI Info API
  slug: open-sei-info-api
- collection_type: open
  name: HTTP API Console ABCI Query API
  slug: open-sei-query-api
- collection_type: open
  name: HTTP API Console ABCI Service API
  slug: open-sei-service-api
- collection_type: open
  name: HTTP API Console ABCI Tx API
  slug: open-sei-tx-api
- collection_type: open
  name: HTTP API Console ABCI Unsafe API
  slug: open-sei-unsafe-api
- collection_type: open
  name: HTTP API Console ABCI Websocket API
  slug: open-sei-websocket-api
common:
- group: operate
  href: https://artifacts.apis.io/sei/rate-limits/sei-cosmos-rest-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sei-cosmos-rest-api-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/sei/agentic-access/sei-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sei-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sei/security/sei-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sei-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sei.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sei.io
- group: build
  title: ''
  type: GitHub
  url: https://github.com/sei-protocol
- group: build
  title: ''
  type: GitHub
  url: https://github.com/sei-protocol/sei-chain
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/sei
- group: company
  title: ''
  type: Blog
  url: https://blog.sei.io
- group: other
  title: ''
  type: X
  url: https://x.com/SeiNetwork
- group: other
  title: ''
  type: BlockExplorer
  url: https://www.seiscan.app
- group: other
  title: ''
  type: Faucet
  url: https://docs.sei.io/getting-started/faucet
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sei.io
- group: commercial
  href: https://artifacts.apis.io/sei/finops/sei-finops.md
  title: ''
  type: FinOps
  url: finops/sei-finops.md
created: '2026-06-13'
description: Sei is a high-performance Layer 1 blockchain optimized for trading and decentralized exchange (DEX) applications. It is the first parallelized EVM blockchain, delivering sub-second block times (~400ms), 100 MGas/s throughput, and full Ethereum compatibility without code changes. Sei combines Twin Turbo Consensus, a parallelization engine, and SeiDB to eliminate traditional performance bottlenecks. Developers can interact with Sei through EVM JSON-RPC endpoints (Ethereum-compatible) and Cosmos REST/LCD endpoints for querying markets, orders, accounts, staking, governance, and DEX state on the pacific-1 mainnet and atlantic-2 testnet networks.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sei.png
jsonld:
- class_count: 0
  name: Sei Context
  property_count: 0
  slug: sei
layout: provider
modified: '2026-06-13'
name: Sei
nav: Providers
network: true
overview: 'Sei publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including ABCI API, Events API, Evidence API, and 7 more. Tagged areas include Blockchain, Layer 1, EVM, DeFi, and Decentralized Exchange.


  The Sei catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sei''s developer surface includes documentation, GitHub presence, engineering blog, and 11 more developer resources.'
random_paper: 1
rate_limits:
- limit_count: 5
  name: Sei Cosmos Rest Api Rate Limits
  slug: sei-cosmos-rest-api-rate-limits
- limit_count: 4
  name: Sei Evm Json Rpc Api Rate Limits
  slug: sei-evm-json-rpc-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Sei API Rules
  rule_count: 48
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 7
  slug: sei-rules
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.12
      facet: regulatory
      mean: 20.6
      score: 6.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.05
  coverage:
    artifact_dirs: 16
    catalog_earned: 54.0
    catalog_earned_first_party: 0.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 27.3
    contract_quality: 48.9
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 28.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 77.8
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sei/sei-2026-06-20T193635.png
security:
- kind: domain-security
  name: Sei Domain Security
  slug: sei-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sei
tags:
- Blockchain
- Layer 1
- EVM
- DeFi
- Decentralized Exchange
- Trading
- Cosmos
- Web3
website: https://sei.io
---
