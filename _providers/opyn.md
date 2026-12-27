---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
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
    openapi_examples: documented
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
  score: 14.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: GraphQL API powered by The Graph that indexes all on-chain Squeeth events on Ethereum mainnet. Enables developers to query oSQTH positions, short vaults, vault collateral and debt, funding (mark/index
  name: Opyn Squeeth Subgraph API
  slug: squeeth-subgraph-api
- description: GraphQL API via The Graph that indexes the Gamma Protocol (Opyn v2) on Ethereum mainnet. Covers oToken creation, option series, vault collateral, minting and burning events, settlement, and operator a
  name: Opyn Gamma Subgraph API
  slug: gamma-subgraph-api
- description: Web interface and data feed for the Crab Strategy weekly auction mechanism. The Squeeth Portal at squeethportal.xyz provides auction status, hedging queue, and rebalancing parameters used by Crab v2 a
  name: Squeeth Portal Auction API
  slug: squeeth-portal-api
artifact_total: 8
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/opynfinance/squeeth-monorepo/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/opynfinance/squeeth-monorepo/releases
- group: auth
  href: https://artifacts.apis.io/opyn/security/opyn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opyn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.opyn.co
- group: company
  title: Squeeth App
  type: Website
  url: https://squeeth.opyn.co
- group: docs
  title: ''
  type: Documentation
  url: https://opyn.gitbook.io/squeeth
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opynfinance
- group: company
  title: ''
  type: Twitter
  url: https://x.com/opyn_
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/2NFdXaE
- group: other
  title: ''
  type: Medium
  url: https://medium.com/opyn
- group: auth
  title: ''
  type: BugBounty
  url: https://immunefi.com/bounty/opyn/
- group: other
  title: ''
  type: Audits
  url: https://opyn.gitbook.io/squeeth/resources/audits-and-insurance
- group: other
  title: Controller (Mainnet)
  type: SmartContracts
  url: https://etherscan.io/address/0x64187ae08781B09368e6253F9E94951243A493D5
- group: other
  title: WPowerPerp / oSQTH (Mainnet)
  type: SmartContracts
  url: https://etherscan.io/address/0xf1B99e3E573A1a9C5E6B2Ce818b617F0E664E86B
- group: other
  title: CrabStrategyV2 (Mainnet)
  type: SmartContracts
  url: https://etherscan.io/address/0x3B960E47784150F5a63777201ee2B15253D713e8
- group: other
  title: Opyn Squeeth Subgraph (The Graph)
  type: GraphExplorer
  url: https://thegraph.com/explorer/subgraphs/Ao1QSKEQzsnNyyGKR1Faurjmkr6oNVTbgdxy6diAw9r
- group: commercial
  href: https://artifacts.apis.io/opyn/plans/opyn-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opyn-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/opyn/rate-limits/opyn-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opyn-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opyn/finops/opyn-finops.yml
  title: ''
  type: FinOps
  url: finops/opyn-finops.yml
created: '2026-06-14'
description: Opyn is a DeFi options protocol on Ethereum mainnet best known for Squeeth (squared ETH), a Power Perpetual that gives traders continuous exposure to ETH² without liquidation risk on long positions. The protocol encompasses the Gamma Protocol (v2 options with cash-settled European options), the Crab Strategy (automated ETH²/ETH delta-neutral vault), Bull Strategy, and Opyn Markets (concentrated-liquidity perps). Developers integrate via The Graph GraphQL subgraph for querying squeeth positions, vault data, funding rates, and on-chain event history, combined with direct Ethereum smart-contract interaction through the Controller, Oracle, WPowerPerp, and Strategy contracts. No centralised REST API key is required; data access is permissionless through the subgraph and blockchain.
finops:
- has_sources: false
  method: generated
  name: Opyn Finops
  primary_unit: ''
  service_category: API
  slug: opyn-finops
  template: true
graphqls:
- description: The Opyn Gamma Protocol GraphQL API is powered by The Graph and indexes all on-chain activity for the Opyn v2 (Gamma Protocol) options system on Ethereum mainnet. It exposes oToken creation and lifecy
  name: Opyn GraphQL API
  slug: opyn-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/opyn.png
layout: provider
modified: '2026-06-14'
name: Opyn
nav: Providers
network: true
overview: 'Opyn is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include DeFi, Options, Ethereum, Squeeth, and Power Perpetual.


  Opyn''s developer surface includes documentation and 18 more developer resources.'
plans:
- name: Opyn Plans Pricing
  plan_count: 2
  slug: opyn-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 4
  name: Opyn Rate Limits
  slug: opyn-rate-limits
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 20.6
      score: 8.4
      weight: 0.15
    base: 25.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.93
  coverage:
    artifact_dirs: 10
    catalog_earned: 45.0
    catalog_earned_first_party: 0.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 46.2
    developer_ergonomics: 14.0
    discoverability: 71.4
    operational_transparency: 26.2
  previous_composite: 23.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 8.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/opyn/opyn-2026-06-20T191115.png
security:
- kind: domain-security
  name: Opyn Domain Security
  slug: opyn-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: opyn
tags:
- DeFi
- Options
- Ethereum
- Squeeth
- Power Perpetual
- Derivatives
- Cryptocurrency
- Web3
- Smart Contracts
- Subgraph
- Crab Strategy
- Vault
website: https://www.opyn.co
---
