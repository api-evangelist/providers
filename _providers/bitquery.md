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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.3
  scored_at: '2026-12-26'
api_count: 10
apis:
- description: Unified GraphQL endpoint for querying onchain data across 40+ supported blockchains - blocks, transactions, transfers, DEX trades, balances, holders, NFTs, prices, events, traces. Standard GraphQL POS
  name: Bitquery GraphQL API (V2)
  slug: graphql-v2
- description: Legacy GraphQL endpoint covering Bitquery's V1 schema - kept for backward compatibility while customers migrate to V2.
  name: Bitquery GraphQL API (V1)
  slug: graphql-v1
- description: GraphQL subscriptions over WebSocket for real-time blockchain data - live DEX trades, transfers, pending transactions, contract events. Same V2 schema as the HTTP endpoint, delivered as push events. S
  name: Bitquery Streaming Subscriptions
  slug: streaming-subscriptions
- description: Protobuf-encoded streams of decoded blockchain data delivered via managed Kafka topics. Designed for scale-out consumption by indexers, analytics pipelines, and warehouses that need to backfill or str
  name: Bitquery Kafka Streams
  slug: kafka-streams
- description: gRPC streaming API for Solana that delivers decoded block, transaction, and instruction data with sub-second latency. Targeted at Solana-native apps, MEV searchers, and high-throughput indexers.
  name: Bitquery Solana CoreCast (gRPC)
  slug: grpc-corecast
- description: Model Context Protocol server backed by ClickHouse that lets AI agents query Bitquery's onchain dataset using natural language and structured tool calls.
  name: Bitquery MCP Server
  slug: mcp-server
- description: Parquet-format cloud datasets containing Bitquery's decoded onchain data for direct load into data warehouses (Snowflake, BigQuery, Redshift, Databricks).
  name: Bitquery Cloud Datasets
  slug: cloud-datasets
- description: In-browser GraphQL IDE for authoring, testing, and saving Bitquery queries against the V1 and V2 schemas. Used by developers to prototype before wiring queries into apps.
  name: Bitquery IDE
  slug: ide
- description: Multi-chain block explorer surfacing transactions, addresses, tokens, and DEX activity searchable across all chains Bitquery indexes.
  name: Bitquery Explorer
  slug: explorer
- description: Real-time DEX analytics product built on Bitquery's data - tracks trades, liquidity, volumes, and trending tokens across DEXes on multiple chains.
  name: DEXrabbit
  slug: dexrabbit
artifact_total: 18
asyncapis:
- description: AsyncAPI description of Bitquery's real-time blockchain data streams, delivered as GraphQL subscriptions over WebSocket. The same V2 GraphQL schema served from the HTTP endpoint (`https://streaming.bi
  name: Bitquery Streaming GraphQL Subscriptions
  slug: bitquery-asyncapi
common:
- group: commercial
  href: https://artifacts.apis.io/bitquery/plans/bitquery-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bitquery-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bitquery/rate-limits/bitquery-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bitquery-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bitquery/finops/bitquery-finops.yml
  title: ''
  type: FinOps
  url: finops/bitquery-finops.yml
- group: auth
  href: https://artifacts.apis.io/bitquery/security/bitquery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitquery-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bitquery.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bitquery.io/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/bitquery
- group: other
  title: ''
  type: IDE
  url: https://ide.bitquery.io/
- group: other
  title: ''
  type: Explorer
  url: https://explorer.bitquery.io/
- group: other
  title: ''
  type: X
  url: https://x.com/Bitquery_io
- group: company
  title: ''
  type: Blog
  url: https://bitquery.io/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bitquery/openclaw-skills-master
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bitquery/hermes-plugin
created: '2026-05-23'
description: Bitquery is a blockchain data platform that exposes a single unified GraphQL schema across 40+ networks (Ethereum, Solana, BSC, Base, Polygon, Arbitrum, Optimism, Tron, and more) through multiple delivery modes - GraphQL over HTTP, GraphQL subscriptions over WebSocket, Kafka protobuf streams, gRPC (Solana CoreCast), an MCP server backed by ClickHouse, and parquet cloud datasets. Core data products cover token prices and OHLCV, DEX trades, transfers and wallet flows, contract calls and traces, events, NFTs and metadata, balances and holders, and mempool / pending transactions.
finops:
- has_sources: false
  method: generated
  name: Bitquery Finops
  primary_unit: ''
  service_category: API
  slug: bitquery-finops
  template: true
graphqls:
- description: Unified GraphQL endpoint for querying onchain data across 40+ supported blockchains - blocks, transactions, transfers, DEX trades, balances, holders, NFTs, prices, events, traces. Standard GraphQL POS
  name: Bitquery GraphQL API
  slug: bitquery-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bitquery.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.bitquery.io over HTTP.
  name: Bitquery MCP Server
  slug: bitquery
modified: '2026-05-29'
name: Bitquery
nav: Providers
network: true
overview: 'Bitquery is listed with 10 APIs on the [APIs.io](https://apis.io/) network, including Streaming Subscriptions, and 9 more. Tagged areas include Blockchain Data, GraphQL, Streaming, Indexer, and Decentralized Exchange.


  The Bitquery catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Bitquery''s developer surface includes documentation, GitHub presence, engineering blog, and 10 more developer resources.'
plans:
- name: Bitquery Plans Pricing
  plan_count: 1
  slug: bitquery-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 2
  name: Bitquery Rate Limits
  slug: bitquery-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Bitquery — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: bitquery-asyncapi-spectral-rules
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 20.6
      score: 12.6
      weight: 0.15
    base: 28.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.11
  coverage:
    artifact_dirs: 14
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 11.4
    contract_quality: 43.8
    developer_ergonomics: 29.5
    discoverability: 80.0
    operational_transparency: 9.5
  previous_composite: 27.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bitquery/bitquery-2026-06-20T173319.png
security:
- kind: domain-security
  name: Bitquery Domain Security
  slug: bitquery-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bitquery
tags:
- Blockchain Data
- GraphQL
- Streaming
- Indexer
- Decentralized Exchange
- NFT
- Cryptocurrency
- Web3
- Real-Time
- Ethereum
website: https://bitquery.io/
---
