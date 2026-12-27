---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
  score: 19.6
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Finds and returns the optimal swap route across 420+ liquidity sources on 17+ EVM chains. Returns the best route and encodes calldata for submission to the KyberSwap Aggregator smart contract.
  name: KyberSwap Aggregator API
  slug: kyberswap-aggregator-api
- description: Enables creation, management, and fulfillment of gasless limit orders. Exposes General, Maker, and Taker endpoint sets for reading order pairs, signing and submitting orders, and encoding fill calldat
  name: KyberSwap Limit Order API
  slug: kyberswap-limit-order-api
- description: Streamlines adding and removing concentrated liquidity positions using any single token. Provides Zap-In, Zap-Out, and Zap-Migrate endpoints via HTTP REST and gRPC. Powers KyberSwap Earn and the Liqui
  name: KyberSwap Zap as a Service (ZaaS) API
  slug: kyberswap-zap-as-a-service-zaas-api
- description: Delivers accurate, reliable, and tradable on-chain token price data for each supported network, reflecting real liquidity rather than averaged aggregations. Available on all chains supported by KyberS
  name: KyberSwap OnChain Price Service API
  slug: kyberswap-onchain-price-service-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/kyberswap/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/kyberswap/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kyberswap/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.kyberswap.com/feed/
- group: company
  title: ''
  type: Website
  url: https://kyberswap.com
- group: auth
  href: https://artifacts.apis.io/kyberswap/security/kyberswap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kyberswap-domain-security.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://kyberswap.com/.well-known/agent-skills/index.json
created: '2026-06-14'
description: KyberSwap is a multi-chain DEX aggregator and liquidity protocol offering REST APIs for swap routing, limit orders, liquidity provision via Zap-as-a-Service, and on-chain token pricing. It aggregates liquidity across 420+ sources on 17+ EVM chains, enabling developers to access best-rate swaps, manage limit orders gaslessly, and enter or exit concentrated liquidity positions with any single token.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
graphqls:
- description: KyberSwap Elastic exposes on-chain liquidity data through The Graph Protocol subgraph. The subgraph indexes all events from the KyberSwap Elastic (concentrated liquidity) smart contracts on Ethereum m
  name: KyberSwap GraphQL API
  slug: kyberswap-graphql
image: https://kyberswap.com/favicon.ico
jsonld:
- class_count: 0
  name: Kyberswap Context
  property_count: 39
  slug: kyberswap-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.kyberswap.com over HTTP; 4 tools listed.
  name: KyberSwap MCP Server
  slug: kyberswap
modified: '2026-10-06'
name: KyberSwap
nav: Providers
network: true
overview: 'KyberSwap is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Aggregator API, Limit Order API, and 2 more. Tagged areas include DeFi, Decentralized Exchange, Aggregator, Swap, and Liquidity.


  The KyberSwap catalog on APIs.io includes 1 JSON-LD context.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 24
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 20.6
      score: 11.8
      weight: 0.15
    base: 22.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.3
  coverage:
    artifact_dirs: 12
    catalog_earned: 50.0
    catalog_earned_first_party: 0.0
    catalog_gap: 65.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 50.0
    developer_ergonomics: 6.3
    discoverability: 80.0
    operational_transparency: 0.0
  previous_composite: 21.3
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/kyberswap/kyberswap-2026-06-20T184226.png
security:
- kind: domain-security
  name: KyberSwap Domain Security
  slug: kyberswap-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: kyberswap
tags:
- DeFi
- Decentralized Exchange
- Aggregator
- Swap
- Liquidity
- Blockchain
- Web3
- Multi-Chain
- EVM
website: https://kyberswap.com
---
