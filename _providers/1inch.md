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
    agent_card: conformant
    agent_skills: verified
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
  score: 22.1
  scored_at: '2026-12-26'
api_count: 15
apis:
- description: Returns optimal swap routes and ready-to-sign transaction calldata across aggregated DEX liquidity. Supports Classic Swap, intent-based Fusion, and cross-chain Fusion+ flows.
  name: 1inch Swap API
  slug: swap-api
- description: Limit Order Protocol orderbook — create, query, fill, and cancel signed limit orders across supported EVM chains.
  name: 1inch Orderbook API
  slug: orderbook-api
- description: Real-time USD and reference spot prices for tokens across supported networks, sourced from on-chain liquidity.
  name: 1inch Spot Price API
  slug: price-api
- description: Token metadata, lists, search, and verification across all 1inch-supported networks.
  name: 1inch Token API
  slug: token-api
- description: Enriched token details including market metrics, price history, and trading stats for individual tokens.
  name: 1inch Token Details API
  slug: token-details-api
- description: Historical OHLCV chart data for tokens and trading pairs across supported networks.
  name: 1inch Charts API
  slug: charts-api
- description: Token balance lookups and allowance checks for any wallet across supported chains, returning balances in a unified JSON schema.
  name: 1inch Balance API
  slug: balance-api
- description: Cross-chain portfolio aggregation — wallet positions, protocol exposures, profit and loss, fees, and value over time.
  name: 1inch Portfolio API
  slug: portfolio-api
- description: Submission gateway that broadcasts signed transactions and tracks status across supported EVM chains.
  name: 1inch Transaction Gateway API
  slug: transaction-gateway-api
- description: Unified wallet transaction history across all supported chains, decoded into protocol-aware events (swaps, transfers, approvals, liquidity actions).
  name: 1inch History API
  slug: history-api
- description: Detailed transaction trace data for debugging and analytics across supported EVM chains.
  name: 1inch Traces API
  slug: traces-api
- description: Current gas-price recommendations (low / medium / high / instant) for supported EVM chains, accounting for EIP-1559 base and priority fees.
  name: 1inch Gas Price API
  slug: gas-price-api
- description: Hosted JSON-RPC endpoints for 14+ EVM and non-EVM networks, exposed through the 1inch API key for unified rate limiting and access control.
  name: 1inch Web3 RPC API
  slug: web3-rpc-api
- description: Wallet NFT holdings, collection metadata, and floor prices across supported chains.
  name: 1inch NFT API
  slug: nft-api
- description: Reverse and forward resolution for Web3 naming systems (ENS, Unstoppable Domains, and other supported registries).
  name: 1inch Domains API
  slug: domains-api
artifact_total: 21
common:
- group: commercial
  href: https://artifacts.apis.io/1inch/plans/1inch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/1inch-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/1inch/rate-limits/1inch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/1inch-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/1inch/finops/1inch-finops.yml
  title: ''
  type: FinOps
  url: finops/1inch-finops.yml
- group: other
  href: https://artifacts.apis.io/1inch/a2a/1inch-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/1inch-a2a.yml
- group: auth
  href: https://artifacts.apis.io/1inch/security/1inch-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/1inch-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/1inch/security/1inch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/1inch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://1inch.io
- group: start
  title: ''
  type: Portal
  url: https://portal.1inch.dev
- group: docs
  title: ''
  type: Documentation
  url: https://business.1inch.com/portal/documentation
- group: build
  title: ''
  type: GitHub
  url: https://github.com/1inch
- group: company
  title: ''
  type: Twitter
  url: https://x.com/1inch
- group: company
  title: ''
  type: Blog
  url: https://blog.1inch.io
- group: agent
  title: ''
  type: LlmsText
  url: https://1inch.com/llms.txt
- group: operate
  title: ''
  type: Support
  url: https://business.1inch.com/contact
- group: other
  href: https://artifacts.apis.io/1inch/compliance/1inch-compliance.yml
  title: ''
  type: Attestations
  url: compliance/1inch-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/1inch/1inch-ai
created: '2026-05-23'
description: 1inch is a leading DeFi aggregator providing best-execution swaps across decentralized exchanges, an intent-based Fusion order flow, cross-chain Fusion+ swaps, limit orders, and rich market data. The 1inch Developer Portal (business.1inch.com/portal) exposes 13+ REST APIs covering Swap, Orderbook, Spot Price, Token, Token Details, Charts, Balance, Portfolio, Transaction Gateway, History, Traces, Gas Price, Web3 RPC, NFT, and Domains across 14+ EVM and non-EVM chains, distributed under a single API key.
finops:
- has_sources: false
  method: generated
  name: 1inch Finops
  primary_unit: ''
  service_category: API
  slug: 1inch-finops
  template: true
graphqls:
- description: 1inch exposes on-chain DeFi data through multiple subgraphs deployed on The Graph protocol. These GraphQL APIs index Ethereum mainnet events from 1inch's Mooniswap AMM, Limit Order Protocol, and Candl
  name: 1inch GraphQL (The Graph Subgraphs)
  slug: 1inch-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-05-23'
name: 1inch
nav: Providers
network: true
overview: '1inch is listed with 15 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include DeFi, DEX Aggregator, Swap, Limit Orders, and Fusion.


  1inch''s developer surface includes developer portal, documentation, GitHub presence, engineering blog, support, and 11 more developer resources.'
plans:
- name: 1inch Plans Pricing
  plan_count: 1
  slug: 1inch-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: 1inch Rate Limits
  slug: 1inch-rate-limits
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 20.6
      score: 12.8
      weight: 0.15
    base: 24.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.01
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 34.1
    developer_ergonomics: 17.9
    discoverability: 78.6
    operational_transparency: 9.5
  previous_composite: 23.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/1inch/1inch-2026-06-20T162457.png
security:
- kind: domain-security
  name: 1inch Domain Security
  slug: 1inch-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: 1inch Trust Center
  slug: 1inch-trust-center
  summary_line: SOC 2, ISO 27001
slug: 1inch
tags:
- DeFi
- DEX Aggregator
- Swap
- Limit Orders
- Fusion
- Web3
- RPC
- Market Data
- A2A
website: https://1inch.io
---
