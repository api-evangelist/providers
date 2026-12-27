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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: The primary developer interface for Alchemix is its on-chain smart contracts deployed on Ethereum Mainnet, Optimism, and Arbitrum. Core contracts include the Alchemist (vault deposits, borrowing, repa
  name: Alchemix Smart Contract API
  slug: alchemix-smart-contract-api
- description: 'Alchemix uses The Graph protocol to index on-chain events and expose yield data, harvest history, transmuter APR, and vault position data via GraphQL. The subgraph is queried by the official Alchemix '
  name: Alchemix Subgraph API
  slug: alchemix-subgraph-api
- description: DeFiLlama provides a free, public REST API for Alchemix protocol analytics including TVL history, fee revenue, chain breakdowns, and token data. The protocol slug for Alchemix is "alchemix". The API r
  name: Alchemix Protocol Analytics API (DeFiLlama)
  slug: alchemix-protocol-analytics-api-defillama
- description: CoinGecko provides real-time and historical price data for all Alchemix protocol tokens including ALCX (governance token), alUSD (synthetic USD stablecoin), and alETH (synthetic ETH). Prices are aggre
  name: Alchemix Token Price API (CoinGecko)
  slug: alchemix-token-price-api-coingecko
- description: Alchemix stores yield historic snapshots and transmuter APR data on IPFS via Pinata. The Alchemix frontend retrieves this data using the VITE_PINATA_KEY environment variable to access pinned JSON file
  name: Alchemix Yield Snapshot Storage API (Pinata/IPFS)
  slug: alchemix-yield-snapshot-storage-api-pinataipfs
artifact_total: 7
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/alchemix-finance/v2-foundry/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/alchemix-finance/v2-foundry/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/alchemix/security/alchemix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alchemix-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/alchemix/terms/alchemix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alchemix-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/alchemix/data-license/alchemix-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alchemix-data-license.yml
description: Alchemix is a self-repaying DeFi protocol that allows users to take out interest-free, non-liquidating loans against yield-bearing collateral. Users deposit assets such as ETH, DAI, USDC, or USDT into yield-bearing vaults, and the generated yield automatically repays the loan over time. The protocol issues synthetic alAssets (alUSD, alETH) representing future yield, and provides a Transmuter mechanism to stabilize alAsset prices by gradually exchanging alAssets for underlying collateral. Alchemix operates on Ethereum Mainnet, Optimism, and Arbitrum, with V3 in active development targeting 90% LTV and Meta-Yield Tokens.
graphqls:
- description: Alchemix uses The Graph protocol to index on-chain events from its smart contracts and expose protocol data via GraphQL. The subgraph tracks Alchemist vault positions (deposits, withdrawals, harvests,
  name: Alchemix GraphQL API
  slug: alchemix-graphql
image: https://alchemix.fi/favicon.ico
layout: provider
modified: '2026-06-14'
name: Alchemix
nav: Providers
network: true
overview: Alchemix is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include DeFi, Self-Repaying Loans, Synthetic Assets, Yield, and Ethereum.
random_paper: 3
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    - against: base
      contribution: -2.1
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 20.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.09
  coverage:
    artifact_dirs: 12
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 40.2
    developer_ergonomics: 9.3
    discoverability: 71.4
    operational_transparency: 4.8
  open_source:
    applies: true
    score: 0.0
  previous_composite: 17.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alchemix/alchemix-2026-06-20T171509.png
security:
- kind: domain-security
  name: Alchemix Domain Security
  slug: alchemix-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: alchemix
tags:
- DeFi
- Self-Repaying Loans
- Synthetic Assets
- Yield
- Ethereum
- Blockchain
- Lending
- alUSD
- alETH
- ALCX
website: https://alchemix.fi/
---
