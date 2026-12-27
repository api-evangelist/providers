---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 15.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Pro GraphQL API for on-chain DeFi and NFT market data — DEX trades, candles, lending markets, liquidity pools and positions, NFT collections and trades, token holders, transfers, transactions, contrac
  name: Parsec Finance API
  slug: parsec-finance-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://parsec.fi
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.parsec.finance/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.parsec.finance/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.parsec.finance/
- group: commercial
  title: ''
  type: Pricing
  url: https://parsec.fi/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/parsec-finance
- group: build
  href: https://artifacts.apis.io/parsec-finance/packages/parsec-finance-packages.yml
  title: ''
  type: Packages
  url: packages/parsec-finance-packages.yml
- group: build
  href: https://artifacts.apis.io/parsec-finance/packages/parsec-finance-packages.yml
  title: ''
  type: SDKs
  url: packages/parsec-finance-packages.yml
- group: auth
  href: https://artifacts.apis.io/parsec-finance/authentication/parsec-finance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parsec-finance-authentication.yml
- group: design
  href: https://artifacts.apis.io/parsec-finance/conventions/parsec-finance-conventions.yml
  title: ''
  type: Conventions
  url: conventions/parsec-finance-conventions.yml
- group: design
  href: https://artifacts.apis.io/parsec-finance/data-model/parsec-finance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/parsec-finance-data-model.yml
- group: design
  href: https://artifacts.apis.io/parsec-finance/conformance/parsec-finance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parsec-finance-conformance.yml
- group: agent
  href: https://artifacts.apis.io/parsec-finance/well-known/parsec-finance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parsec-finance-well-known.yml
- group: agent
  href: https://artifacts.apis.io/parsec-finance/mcp/parsec-finance-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/parsec-finance-mcp.yml
- group: agent
  href: https://artifacts.apis.io/parsec-finance/llms/parsec-finance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parsec-finance-llms.txt
- group: agent
  href: https://artifacts.apis.io/parsec-finance/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/parsec-finance/security/parsec-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parsec-finance-domain-security.yml
created: '2026-07-17'
description: 'Parsec Finance is an institutional-grade on-chain analytics platform for DeFi and NFT markets. Its modular "Command Center" lets traders and analysts drag and drop dozens of real-time components — live trade firehoses, liquidity-depth charts, wallet trackers, lending dashboards and NFT floor monitors — across many EVM chains. Beyond the app, Parsec exposes a Pro GraphQL API at api.parsec.finance for programmatic access to on-chain market data: DEX trades, OHLCV candles, lending markets, liquidity pools (including concentrated-liquidity positions), NFT collections and trades, token holders and balance changes, transfers, transactions, contract logs, trending contracts, trade metrics and address label resolution. A first-party Python SDK (parsecfi) wraps the API. Parsec is used by firms such as Polychain and Galaxy Digital.'
image: https://parsec.fi/favicon.ico
layout: provider
modified: '2026-07-20'
name: Parsec Finance
nav: Providers
network: true
overview: 'Parsec Finance is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, DeFi, NFT, and Blockchain.


  Parsec Finance''s developer surface includes documentation, API reference, pricing, authentication, and 13 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 20.6
      score: 9.6
      weight: 0.15
    base: 21.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.42
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 34.1
    developer_ergonomics: 20.3
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 19.4
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/parsec-finance/parsec-finance-2026-10-11T191747.png
security:
- kind: authentication
  name: Parsec Finance Authentication
  slug: parsec-finance-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Parsec Finance Domain Security
  slug: parsec-finance-domain-security
  summary_line: TLSv1.3 · DNSSEC
skill_count: 3
skills:
- name: Analyze a token's holders and flows
  slug: parsec-finance-analyze-token
  url: https://artifacts.apis.io/parsec-finance/skills/parsec-finance-analyze-token.md
- name: Monitor DEX trades and trade metrics
  slug: parsec-finance-monitor-dex-trades
  url: https://artifacts.apis.io/parsec-finance/skills/parsec-finance-monitor-dex-trades.md
- name: Track a wallet's on-chain activity
  slug: parsec-finance-track-wallet-activity
  url: https://artifacts.apis.io/parsec-finance/skills/parsec-finance-track-wallet-activity.md
slug: parsec-finance
tags:
- Company
- Analytics
- DeFi
- NFT
- Blockchain
- Cryptocurrency
- On-Chain Data
- Web3
- GraphQL
- Trading
website: https://parsec.fi
---
