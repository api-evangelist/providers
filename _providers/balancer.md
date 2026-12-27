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
  band: human-only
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Public GraphQL API used by the Balancer UI and integrators. Provides pools, tokens, swaps, gauges, voting, and analytics across all supported chains.
  name: Balancer GraphQL API
  slug: graphql-api
- description: Per-chain GraphQL subgraphs published on The Graph for raw indexed Balancer events.
  name: Balancer Subgraph
  slug: subgraph
- description: Client-side TypeScript / Solidity SDK for the Balancer Smart Order Router; constructs swap routes against current pool state.
  name: Balancer SOR SDK
  slug: sor-sdk
- description: Vault and Router smart contracts where swaps and liquidity actions are executed on-chain. v2 and v3 versions deployed across Ethereum, Arbitrum, Optimism, Polygon, Avalanche, Gnosis, etc.
  name: Balancer Smart Contracts
  slug: smart-contracts
artifact_total: 9
common:
- group: company
  title: ''
  type: Website
  url: https://balancer.fi
- group: auth
  href: https://artifacts.apis.io/balancer/security/balancer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/balancer-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/balancer-labs
- group: start
  title: ''
  type: Portal
  url: https://balancer.fi/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.balancer.fi/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/balancer
- group: operate
  title: ''
  type: Forums
  url: https://forum.balancer.fi/
- group: commercial
  href: https://artifacts.apis.io/balancer/plans/balancer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/balancer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/balancer/rate-limits/balancer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/balancer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/balancer/finops/balancer-finops.yml
  title: ''
  type: FinOps
  url: finops/balancer-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.balancer.fi/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://medium.com/feed/balancer-protocol
created: '2026-05-08'
description: Balancer is a DeFi AMM and programmable liquidity platform supporting weighted, stable, and custom pools (v2 and v3). Balancer publishes a public GraphQL API at api-v3.balancer.fi for pool, swap, and analytics data, plus per-chain subgraph endpoints. Smart-contract entry points (Vault and Router) are the primary write surface; SDKs wrap the SOR (Smart Order Router) for client-side route construction.
finops:
- has_sources: true
  method: generated
  name: Balancer Finops
  primary_unit: ''
  service_category: DeFi Protocol
  slug: balancer-finops
  template: false
graphqls:
- description: Public GraphQL API used by the Balancer UI and integrators. Provides pools, tokens, swaps, gauges, voting, and analytics across all supported chains.
  name: Balancer GraphQL API
  slug: balancer-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/balancer.png
layout: provider
modified: '2026-09-16'
name: Balancer
nav: Providers
network: true
overview: 'Balancer is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Web3, DeFi, Decentralized Exchange, AMM, and Liquidity.


  Balancer''s developer surface includes developer portal, documentation, GitHub presence, engineering blog, and 8 more developer resources.'
plans:
- name: Balancer Plans Pricing
  plan_count: 2
  slug: balancer-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 2
  name: Balancer Rate Limits
  slug: balancer-rate-limits
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 20.6
      score: 7.4
      weight: 0.15
    base: 15.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.1
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 78.6
    operational_transparency: 9.5
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/balancer/balancer-2026-06-20T172932.png
security:
- kind: domain-security
  name: Balancer Domain Security
  slug: balancer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: balancer
tags:
- Web3
- DeFi
- Decentralized Exchange
- AMM
- Liquidity
- Multi-Chain
- GraphQL
- Smart Order Router
- Open Source
website: https://balancer.fi
---
