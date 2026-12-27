---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Hegic Agentic Access
  operation_count: 17
  slug: hegic-agentic-access
  summary_line: 17 operations
api_count: 2
apis:
- description: Block explorer API for querying Hegic (HEGIC) token data on Arbitrum One, including token supply, holder information, transfer events, and contract interactions. The HEGIC token contract address on Ar
  name: Arbiscan Token API
  slug: arbiscan-token-api
- description: GraphQL API powered by The Graph Protocol for querying Hegic options positions, historical trades, liquidity pool states, and protocol events on Ethereum. Enables developers to query open and closed o
  name: Hegic Options Subgraph API
  slug: hegic-options-subgraph-api
- description: Hegic's core options protocol is implemented as smart contracts on Arbitrum One. Developers can interact directly with the contracts using standard JSON-RPC calls, including querying option positions,
  name: Hegic Smart Contracts (Arbitrum)
  slug: hegic-smart-contracts-arbitrum
- baseURL: https://api.arbiscan.io/api
  baseurl_source: contract
  description: Account and holder information
  name: Hegic Accounts API
  slug: hegic-accounts-api
- baseURL: https://api.arbiscan.io/api
  baseurl_source: contract
  description: Smart contract interactions and ABI
  name: Hegic Contracts API
  slug: hegic-contracts-api
- baseURL: https://api.llama.fi
  baseurl_source: declared
  description: Protocol fees and revenue
  name: Hegic Fees API
  slug: hegic-fees-api
- baseURL: https://api.llama.fi
  baseurl_source: declared
  conformant_ops: 0
  description: Options DEX volume and analytics
  name: Hegic Options API
  slug: hegic-options-api
- baseURL: https://api.llama.fi
  baseurl_source: declared
  description: Token price data
  name: Hegic Prices API
  slug: hegic-prices-api
- baseURL: https://api.arbiscan.io/api
  baseurl_source: contract
  conformant_ops: 1
  description: ERC-20 token data for HEGIC token on Arbitrum
  name: Hegic Tokens API
  slug: hegic-tokens-api
- baseURL: https://api.llama.fi
  baseurl_source: declared
  conformant_ops: 1
  description: Total Value Locked data for Hegic and other protocols
  name: Hegic TVL API
  slug: hegic-tvl-api
artifact_total: 25
collections:
- collection_type: open
  name: Arbiscan Token API - HEGIC Token Accounts API
  slug: open-hegic-accounts-api
- collection_type: open
  name: Arbiscan Token API - HEGIC Token Accounts Contracts API
  slug: open-hegic-contracts-api
- collection_type: open
  name: Arbiscan Token API - HEGIC Token Accounts Fees API
  slug: open-hegic-fees-api
- collection_type: open
  name: Arbiscan Token API - HEGIC Token Accounts Options API
  slug: open-hegic-options-api
- collection_type: open
  name: Arbiscan Token API - HEGIC Token Accounts Prices API
  slug: open-hegic-prices-api
- collection_type: open
  name: Arbiscan Token API - HEGIC Token Accounts Tokens API
  slug: open-hegic-tokens-api
- collection_type: open
  name: Arbiscan Token API - HEGIC Token Accounts TVL API
  slug: open-hegic-tvl-api
common:
- group: commercial
  href: https://artifacts.apis.io/hegic/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/hegic/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hegic/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: agent
  href: https://artifacts.apis.io/hegic/agentic-access/hegic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hegic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hegic/security/hegic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hegic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hegic/authentication/hegic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hegic-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.hegic.co/
- group: other
  title: ''
  type: Application
  url: https://www.hegic.co/app
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hegic
- group: other
  title: ''
  type: Analytics
  url: https://dune.com/Juan_X/hegic-herge
- group: operate
  title: ''
  type: Forums
  url: https://gov.hegic.co/
- group: company
  title: ''
  type: Blog
  url: https://medium.com/hegic
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/HegicOptions
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hegic.co/
- group: operate
  title: ''
  type: Status
  url: https://arbiscan.io/token/0x431402e8b9de9aa016c743880e04e517074d8cec
created: '2026-06-14'
description: Hegic is an on-chain peer-to-pool options trading protocol deployed on Arbitrum, enabling users to trade ETH and WBTC call and put options with AMM mechanics. Liquidity providers fund shared pools and earn premiums, while traders access non-custodial options with on-chain settlement in USDC. Protocol data including option positions, liquidity pool TVL, strike prices, premiums, open interest, and hedge contract analytics are queryable via DefiLlama's public REST API, the Arbiscan token API, and community-maintained Graph Protocol subgraphs.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
graphqls:
- description: Hegic is a decentralized peer-to-pool options trading protocol deployed on Ethereum and Arbitrum. The GraphQL API is served via The Graph Protocol subgraph maintained by cvauclair, indexing Hegic smar
  name: Hegic GraphQL API
  slug: hegic-graphql
image: https://hegic.co/favicon.ico
layout: provider
modified: '2026-06-14'
name: Hegic
nav: Providers
network: true
overview: 'Hegic publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Accounts API, Contracts API, Fees API, and 7 more. Tagged areas include DeFi, Options Trading, Onchain, Arbitrum, and Ethereum.


  The Hegic catalog on APIs.io includes 1 Spectral governance ruleset.


  Hegic''s developer surface includes authentication, engineering blog, status page, and 12 more developer resources.'
plans:
- name: Plans
  plan_count: 4
  slug: plans
random_paper: 32
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Hegic API Rules
  rule_count: 66
  severity_counts:
    error: 60
    hint: 0
    info: 3
    warn: 3
  slug: hegic-rules
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 20.6
      score: 16.1
      weight: 0.15
    base: 32.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.87
  coverage:
    artifact_dirs: 18
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 51.2
    developer_ergonomics: 39.5
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/hegic/hegic-2026-06-20T182611.png
security:
- kind: authentication
  name: Hegic Authentication
  slug: hegic-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Hegic Domain Security
  slug: hegic-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: hegic
tags:
- DeFi
- Options Trading
- Onchain
- Arbitrum
- Ethereum
- Liquidity Pools
- AMM
- Derivatives
- Web3
website: https://www.hegic.co/
---
