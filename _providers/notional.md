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
api_count: 4
apis:
- description: GraphQL subgraph API for querying Notional V2 on-chain data on Ethereum Mainnet via The Graph protocol. Provides access to accounts, trades, markets, nTokens, cash groups, currencies, TVL history, exc
  name: Notional V2 Subgraph API (Mainnet)
  slug: notional-v2-subgraph-api-mainnet
- description: GraphQL subgraph API for querying Notional V3 on-chain data on Ethereum Mainnet via The Graph Studio. Supports queries for accounts, leveraged vault positions, fCash markets, interest rates, and yield
  name: Notional V3 Subgraph API (Mainnet)
  slug: notional-v3-subgraph-api-mainnet
- description: GraphQL subgraph API for querying Notional V3 on-chain data on Arbitrum One via The Graph Studio. Notional V3 launched primarily on Arbitrum and this endpoint provides the most comprehensive V3 datase
  name: Notional V3 Subgraph API (Arbitrum)
  slug: notional-v3-subgraph-api-arbitrum
- description: Client-side Typescript SDK for interacting with Notional Finance smart contracts. Provides helper methods for computing fixed-rate trade values including getCashAmountGivenfCashAmount, getfCashAmountG
  name: Notional Typescript SDK
  slug: notional-typescript-sdk
artifact_total: 6
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/notional-finance/sdk-v2/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/notional-finance/sdk-v2/releases
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/notional-finance/sdk-v2/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/notional/security/notional-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notional-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://notional.finance/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.notional.finance/developer-documentation/
- group: docs
  title: ''
  type: V3Documentation
  url: https://docs.notional.finance/v3-technical-docs
- group: build
  title: ''
  type: GitHub
  url: https://github.com/notional-finance
- group: company
  title: ''
  type: Blog
  url: https://blog.notional.finance/
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/notional
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/NotionalFinance
- group: other
  title: ''
  type: SmartContracts
  url: https://docs.notional.finance/developer-documentation/on-chain/notional-proxy
- group: docs
  title: ''
  type: ABIReference
  url: https://docs.notional.finance/developer-documentation/on-chain/notional-abi-reference.md
- group: docs
  title: ''
  type: SubgraphReference
  url: https://docs.notional.finance/developer-documentation/off-chain/subgraph-reference
created: '2026-06-14'
description: Notional Finance is a fixed-rate, fixed-term DeFi lending and borrowing protocol built on Ethereum and Arbitrum. The protocol enables users to lend and borrow crypto assets at predetermined interest rates using fCash, a zero-coupon bond instrument that represents a fixed cash flow at maturity. Notional V3 introduced leveraged vaults and expanded yield strategies, making it DeFi's leading fixed-rate lending platform with tenors ranging from three months to twenty years.
graphqls:
- description: Notional Finance exposes protocol data via GraphQL subgraphs hosted on The Graph protocol. The V2 subgraph covers Ethereum Mainnet fixed-rate lending/borrowing markets, accounts, fCash assets, cash ma
  name: Notional Finance GraphQL API
  slug: notional-graphql
image: https://notional.finance/favicon.ico
layout: provider
modified: '2026-06-14'
name: Notional Finance
nav: Providers
network: true
overview: 'Notional Finance is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include DeFi, Fixed-Rate Lending, Blockchain, Ethereum, and Arbitrum.


  Notional Finance''s developer surface includes documentation, GitHub presence, engineering blog, and 11 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    - against: base
      contribution: 0.21
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 22.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.03
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 40.2
    developer_ergonomics: 16.3
    discoverability: 71.4
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 25.0
  previous_composite: 21.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/notional/notional-2026-06-20T190428.png
security:
- kind: domain-security
  name: Notional Finance Domain Security
  slug: notional-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: notional
tags:
- DeFi
- Fixed-Rate Lending
- Blockchain
- Ethereum
- Arbitrum
- F Cash
- Liquidity Pools
- Leveraged Vaults
- Yield
- Web3
website: https://notional.finance/
---
