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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: PancakeSwap Agentic Access
  operation_count: 10
  slug: pancakeswap-agentic-access
  summary_line: 10 operations · 1 acting
api_count: 2
apis:
- description: GraphQL subgraph for querying PancakeSwap V2 exchange data on BNB Smart Chain, including swaps, liquidity pools, trading pairs, volume, and price history. Hosted on NodeReal MegaNode API Marketplace.
  name: PancakeSwap Exchange V2 Subgraph (BSC)
  slug: pancakeswap-exchange-v2-subgraph-bsc
- description: GraphQL subgraph for querying PancakeSwap V2 exchange data on Ethereum mainnet, including swaps, liquidity pools, pairs, and historical volume data hosted on The Graph decentralized network.
  name: PancakeSwap Exchange V2 Subgraph (Ethereum)
  slug: pancakeswap-exchange-v2-subgraph-ethereum
- description: GraphQL subgraph for querying PancakeSwap V3 concentrated liquidity exchange data on BNB Smart Chain, including positions, pools, ticks, swaps, and fee tiers. Hosted on The Graph and NodeReal.
  name: PancakeSwap Exchange V3 Subgraph (BSC)
  slug: pancakeswap-exchange-v3-subgraph-bsc
- description: GraphQL subgraph for querying PancakeSwap V3 concentrated liquidity exchange data on Ethereum mainnet, including positions, pools, swaps, and historical volume data hosted on The Graph decentralized n
  name: PancakeSwap Exchange V3 Subgraph (Ethereum)
  slug: pancakeswap-exchange-v3-subgraph-ethereum
- description: GraphQL subgraph for querying PancakeSwap StableSwap pools on BNB Smart Chain, providing stable coin pair liquidity, swap volumes, and pool statistics for low-slippage stablecoin trading pairs.
  name: PancakeSwap StableSwap Subgraph (BSC)
  slug: pancakeswap-stableswap-subgraph-bsc
- description: GraphQL subgraph for querying PancakeSwap NFT Market data on BNB Smart Chain, including NFT collections, listings, sales, bids, and trading history for the PancakeSwap NFT marketplace.
  name: PancakeSwap NFT Market Subgraph
  slug: pancakeswap-nft-market-subgraph
- description: GraphQL subgraph for querying PancakeSwap yield farming data via MasterChef V3 on BNB Smart Chain, including active farms, CAKE emission rates, staking positions, and farm APR data for V3 concentrated
  name: PancakeSwap MasterChef V3 Subgraph
  slug: pancakeswap-masterchef-v3-subgraph
- baseURL: https://api.pancakeswap.info
  baseurl_source: declared
  description: The Leaderboard API from PancakeSwap — 2 operation(s) for leaderboard.
  name: PancakeSwap Leaderboard API
  slug: pancakeswap-leaderboard-api
- baseURL: https://api.pancakeswap.info
  baseurl_source: declared
  description: The Miscellaneous API from PancakeSwap — 1 operation(s) for miscellaneous.
  name: PancakeSwap Miscellaneous API
  slug: pancakeswap-miscellaneous-api
- baseURL: https://api.pancakeswap.info
  baseurl_source: declared
  description: The Pairs API from PancakeSwap — 1 operation(s) for pairs.
  name: PancakeSwap Pairs API
  slug: pancakeswap-pairs-api
- baseURL: https://api.pancakeswap.info
  baseurl_source: declared
  description: The Summary API from PancakeSwap — 1 operation(s) for summary.
  name: PancakeSwap Summary API
  slug: pancakeswap-summary-api
- baseURL: https://api.pancakeswap.info
  baseurl_source: declared
  description: The Tokens API from PancakeSwap — 2 operation(s) for tokens.
  name: PancakeSwap Tokens API
  slug: pancakeswap-tokens-api
- baseURL: https://api.pancakeswap.info
  baseurl_source: declared
  description: The Users API from PancakeSwap — 3 operation(s) for users.
  name: PancakeSwap Users API
  slug: pancakeswap-users-api
artifact_total: 33
collections:
- collection_type: open
  name: PancakeSwap Info Leaderboard API
  slug: open-pancakeswap-leaderboard-api
- collection_type: open
  name: PancakeSwap Info Leaderboard Miscellaneous API
  slug: open-pancakeswap-miscellaneous-api
- collection_type: open
  name: PancakeSwap Info Leaderboard Pairs API
  slug: open-pancakeswap-pairs-api
- collection_type: open
  name: PancakeSwap Info Leaderboard Summary API
  slug: open-pancakeswap-summary-api
- collection_type: open
  name: PancakeSwap Info Leaderboard Tokens API
  slug: open-pancakeswap-tokens-api
- collection_type: open
  name: PancakeSwap Info Leaderboard Users API
  slug: open-pancakeswap-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/pancakeswap/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: agent
  href: https://artifacts.apis.io/pancakeswap/agentic-access/pancakeswap-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pancakeswap-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pancakeswap/security/pancakeswap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pancakeswap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pancakeswap.finance
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pancakeswap.finance
- group: docs
  title: ''
  type: Documentation
  url: https://developer.pancakeswap.finance
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pancakeswap
- group: company
  title: ''
  type: Blog
  url: https://blog.pancakeswap.finance
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/PancakeSwap
- group: other
  title: ''
  type: Telegram
  url: https://t.me/PancakeSwap
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/pancakeswap
- group: other
  title: ''
  type: Reddit
  url: https://reddit.com/r/pancakeswap
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pancakeswap.finance/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pancakeswap.finance/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pancakeswap.finance
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/pancakeswap/pancake-frontend
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/pancakeswap/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/pancakeswap/refs/heads/main/rate-limits/rate-limits.yml
- group: other
  title: ''
  type: FinancialOperations
  url: https://raw.githubusercontent.com/api-evangelist/pancakeswap/refs/heads/main/finops/finops.yml
- group: commercial
  href: https://artifacts.apis.io/pancakeswap/terms/pancakeswap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pancakeswap-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pancakeswap/privacy/pancakeswap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pancakeswap-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pancakeswap/eligibility/pancakeswap-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pancakeswap-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pancakeswap/ai-preferences/pancakeswap-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pancakeswap-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pancakeswap/data-license/pancakeswap-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pancakeswap-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pancakeswap/MKT-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pancakeswap/pancakeswap-ai
created: '2026-06-13'
description: PancakeSwap is the largest decentralized exchange (DEX) on BNB Chain, operating across ten blockchains including Ethereum, Arbitrum, Base, Solana, zkSync, Linea, Polygon zkEVM, opBNB, and Aptos. It provides REST and GraphQL APIs for accessing token prices, liquidity pool data, swap routing, farm yields, trading pair statistics, NFT market data, and prediction markets. Developers can query on-chain data via hosted subgraphs on The Graph Protocol and NodeReal.
examples:
- key_count: 2
  name: Get Pairs Response
  slug: get-pairs-response
- key_count: 2
  name: Get Tokens Response
  slug: get-tokens-response
- key_count: 5
  name: Get User Profile Response
  slug: get-user-profile-response
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
graphqls:
- description: 'PancakeSwap exposes on-chain DeFi data through GraphQL subgraphs hosted on The Graph Protocol and NodeReal. The primary subgraph is the Exchange V3 subgraph, which indexes concentrated liquidity pool '
  name: PancakeSwap GraphQL API
  slug: pancakeswap-graphql
image: https://pancakeswap.finance/logo.png
json_schemas:
- name: PancakeSwap Trading Pair
  property_count: 12
  slug: pair
- name: PancakeSwap Token
  property_count: 4
  slug: token
- name: PancakeSwap User Profile
  property_count: 5
  slug: user-profile
jsonld:
- class_count: 6
  name: Pancakeswap Context
  property_count: 6
  slug: pancakeswap
layout: provider
modified: '2026-06-13'
name: PancakeSwap
nav: Providers
network: true
overview: 'PancakeSwap publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Leaderboard API, Miscellaneous API, Pairs API, and 10 more. Tagged areas include DeFi, Decentralized Exchange, BNB Chain, Blockchain, and Swap.


  The PancakeSwap catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PancakeSwap''s developer surface includes documentation, engineering blog, and 24 more developer resources.'
plans:
- name: Plans
  plan_count: 4
  slug: plans
random_paper: 6
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: PancakeSwap — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: pancakeswap-jsonschema-spectral-rules
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 20.6
      score: 18.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.59
  coverage:
    artifact_dirs: 23
    catalog_earned: 51.3
    catalog_earned_first_party: 0.0
    catalog_gap: 63.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 9.8
    contract_quality: 60.2
    developer_ergonomics: 22.6
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 35.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pancakeswap/pancakeswap-2026-06-20T191335.png
security:
- kind: domain-security
  name: PancakeSwap Domain Security
  slug: pancakeswap-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pancakeswap
tags:
- DeFi
- Decentralized Exchange
- BNB Chain
- Blockchain
- Swap
- Liquidity
- Yield Farming
- NFT
- Web3
website: https://pancakeswap.finance
---
