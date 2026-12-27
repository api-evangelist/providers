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
api_count: 3
apis:
- description: On-chain smart contract interface for the Sudoswap AMM protocol. Developers interact with LSSVMPairFactory to create pools, with LSSVMPair contracts to deposit/withdraw assets, and with VeryFastRouter
  name: Sudoswap Smart Contract API
  slug: sudoswap-smart-contract-api
- description: 'GraphQL subgraph deployed on The Graph that indexes sudoswap.xyz smart contract events and statistics. Enables querying of pool creation events, swap history, NFT collection liquidity, pair metadata, '
  name: Sudoswap Subgraph API
  slug: sudoswap-subgraph-api
- description: TypeScript/JavaScript SDK published on npm as sudo-defined-quoter that wraps the Defined (formerly Codex) API to retrieve bid and ask quotes for any NFT collection across multiple EVM chains. Provides
  name: Sudoswap SDK (sudo-defined-quoter)
  slug: sudoswap-sdk-sudo-defined-quoter
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/sudoswap/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/sudoswap/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sudoswap/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/sudoswap/lssvm2/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/sudoswap/lssvm2/releases
- group: commercial
  title: AGPL-3.0
  type: License
  url: https://github.com/sudoswap/lssvm2/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/sudoswap/security/sudoswap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sudoswap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sudoswap.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sudoswap.xyz/
- group: company
  title: ''
  type: Blog
  url: https://blog.sudoswap.xyz/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/sudoswap
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/sudoswap
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/sudoswap
- group: operate
  title: ''
  type: FAQ
  url: https://docs.sudoswap.xyz/managing-collections/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sudoswap.xyz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sudoswap.xyz/privacy
- group: operate
  title: ''
  type: Status
  url: https://github.com/sudoswap/upptime
description: Sudoswap is a minimal, gas-efficient automated market maker (AMM) protocol for NFTs that facilitates NFT-to-token swaps using customizable bonding curves. It supports ERC-721 and ERC-1155 NFTs alongside ETH and ERC-20 tokens. Liquidity providers can create single-sided buy/sell pools or dual-sided trade pools to earn fees. Developers interact with the protocol through smart contracts (LSSVMPair, VeryFastRouter, bonding curve contracts) and off-chain indexing services such as The Graph subgraph and the Defined/Codex data API. Sudoswap v2 is deployed on Ethereum mainnet, Arbitrum, Base, Berachain, Sanko, and other EVM-compatible networks.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://sudoswap.xyz/favicon.ico
jsonld:
- class_count: 0
  name: Apis Context
  property_count: 0
  slug: apis
layout: provider
modified: '2026-06-14'
name: Sudoswap
nav: Providers
network: true
overview: 'Sudoswap is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include NFT, AMM, DeFi, Liquidity, and Bonding Curves.


  The Sudoswap catalog on APIs.io includes 1 JSON-LD context.


  Sudoswap''s developer surface includes documentation, engineering blog, GitHub presence, FAQ, status page, and 12 more developer resources.'
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 6
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: base
      contribution: 0.83
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 16.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.16
  coverage:
    artifact_dirs: 10
    catalog_earned: 48.0
    catalog_earned_first_party: 0.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 7.9
    developer_ergonomics: 16.3
    discoverability: 71.4
    operational_transparency: 23.8
  open_source:
    applies: true
    score: 25.0
  previous_composite: 16.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sudoswap/sudoswap-2026-06-20T194636.png
security:
- kind: domain-security
  name: Sudoswap Domain Security
  slug: sudoswap-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sudoswap
tags:
- NFT
- AMM
- DeFi
- Liquidity
- Bonding Curves
- ERC-721
- ERC-1155
- Ethereum
website: https://sudoswap.xyz/
---
