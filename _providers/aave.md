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
    agent_card: false
    agent_skills: partial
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
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 8.5
  scored_at: '2026-12-26'
api_count: 8
apis:
- description: Core Aave V3 protocol contracts — Pool, L2 Pool, Wrapped Token Gateway, PoolAddressesProvider, Pool Configurator, Interest Rate Strategy, Access Control Manager, Oracles, aTokens, variable / stable de
  name: Aave V3 Pool (Smart Contracts)
  slug: v3-pool
- description: Next-generation Aave V4 protocol implementation with unified liquidity layer, hub-and-spoke architecture, and improved risk management. Source available in the aave-v4 repository.
  name: Aave V4 Protocol (Smart Contracts)
  slug: v4-protocol
- description: Official TypeScript SDK for Aave V3 that wraps protocol interactions — supply, borrow, repay, withdraw, swap collateral, repay-with-collateral, and read operations — across supported networks.
  name: Aave V3 SDK
  slug: sdk-v3
- description: Official TypeScript SDK for the Aave V4 protocol, exposing typed operations for supplying, borrowing, and reading V4 hub state.
  name: Aave V4 SDK
  slug: sdk-v4
- description: Higher-level toolkit (React + TypeScript + GraphQL) for embedding Aave market data and protocol actions into apps. Built on top of the Aave SDK and protocol subgraphs.
  name: Aave Kit
  slug: kit
- description: The Graph subgraphs that index Aave V2 and V3 reserves, users, liquidations, flash loans, rewards, and historical balances. Queried via GraphQL across each deployed network.
  name: Aave Protocol Subgraphs
  slug: protocol-subgraphs
- description: TypeScript helper library exposing math, formatting, and contract-call helpers for building UIs and analytics on top of Aave V2 and V3 markets.
  name: aave-utilities
  slug: utilities
- description: Open-source web interface (app.aave.com) for interacting with the Aave protocol — a reference implementation that integrates the SDK, Kit, and subgraphs.
  name: Aave Interface
  slug: interface
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/aave/plans/aave-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aave-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aave/rate-limits/aave-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aave-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aave/finops/aave-finops.yml
  title: ''
  type: FinOps
  url: finops/aave-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/aave-dao/aave-v3-origin/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/aave-dao/aave-v3-origin/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/aave-dao/aave-v3-origin/blob/main/.github/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/aave/security/aave-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aave-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/aave/security/aave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aave-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aave.com
- group: docs
  title: ''
  type: Documentation
  url: https://aave.com/docs
- group: other
  title: ''
  type: Build
  url: https://aave.com/build
- group: other
  title: ''
  type: App
  url: https://app.aave.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/aave
- group: other
  title: ''
  type: Governance
  url: https://governance.aave.com
- group: company
  title: ''
  type: Twitter
  url: https://x.com/aave
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/aave
- group: company
  title: ''
  type: Blog
  url: https://aave.com/blog
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://mcp.aave.com
- group: docs
  title: MCP Documentation
  type: MCPDocumentation
  url: https://aave.com/docs/mcp
- group: other
  href: https://artifacts.apis.io/aave/compliance/aave-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aave-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/aave/skills
created: '2026-05-23'
description: 'Aave is a decentralized, non-custodial liquidity protocol where users supply assets to earn yield and borrow against collateral. The protocol runs on Ethereum and many L2s (Arbitrum, Optimism, Base, Polygon, Avalanche, zkSync, Scroll, Metis) and exposes developer surfaces beyond on-chain contracts: official Aave V3 / V4 TypeScript SDKs, Aave Kit (React + TypeScript + GraphQL), and protocol subgraphs hosted on The Graph for indexed market, reserve, user, and historical data.'
finops:
- has_sources: false
  method: generated
  name: Aave Finops
  primary_unit: ''
  service_category: API
  slug: aave-finops
  template: true
graphqls:
- description: Higher-level toolkit (React + TypeScript + GraphQL) for embedding Aave market data and protocol actions into apps. Built on top of the Aave SDK and protocol subgraphs.
  name: Aave GraphQL API
  slug: aave-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aave.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-09-13'
name: Aave
nav: Providers
network: true
overview: 'Aave is listed with 8 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include DeFi, Lending, Borrowing, Liquidity, and Protocol.


  Aave''s developer surface includes documentation, GitHub presence, engineering blog, and 18 more developer resources.'
plans:
- name: Aave Plans Pricing
  plan_count: 1
  slug: aave-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 2
  name: Aave Rate Limits
  slug: aave-rate-limits
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 18.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.2
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 76.7
    operational_transparency: 23.8
  previous_composite: 17.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aave/aave-2026-06-20T163031.png
security:
- kind: domain-security
  name: Aave Domain Security
  slug: aave-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Aave Trust Center
  slug: aave-trust-center
  summary_line: SOC 2
slug: aave
tags:
- DeFi
- Lending
- Borrowing
- Liquidity
- Protocol
- Subgraph
- GraphQL
website: https://aave.com
---
