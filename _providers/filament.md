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
  - sandbox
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
    event_surface_described: verified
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
  score: 16.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://orderbook.filament.finance/sei
  baseurl_source: declared
  description: Signature-authenticated REST + WebSocket order-book API for the Filament perpetual DEX on Sei. Place limit/market orders, cancel orders, manage isolated collateral, set TP/SL, read tradable assets wit
  name: Filament API
  slug: filament-api
artifact_total: 5
asyncapis:
- description: 'Real-time WebSocket streams for the Filament perpetual DEX on Sei: order-book state, live asset price feed, and per-account order updates.'
  name: Filament Orderbook Streaming API
  slug: filament-orderbook-asyncapi
common:
- group: company
  title: ''
  type: Website
  url: https://filament.finance/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.filament.finance/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.filament.finance/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.filament.finance/market-makers/filament-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.filament.finance/guides/trading
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@filament.finance
- group: other
  title: ''
  type: X
  url: https://twitter.com/FilamentFinance
- group: start
  href: https://artifacts.apis.io/filament/sandbox/filament-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/filament-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/filament/authentication/filament-authentication.yml
  title: ''
  type: Authentication
  url: authentication/filament-authentication.yml
- group: design
  href: https://artifacts.apis.io/filament/conventions/filament-conventions.yml
  title: ''
  type: Conventions
  url: conventions/filament-conventions.yml
- group: agent
  href: https://artifacts.apis.io/filament/mcp/filament-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/filament-mcp.yml
- group: docs
  href: https://artifacts.apis.io/filament/asyncapi/filament-orderbook-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/filament-orderbook-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/filament/lifecycle/filament-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/filament-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/filament/data-model/filament-data-model.yml
  title: ''
  type: DataModel
  url: data-model/filament-data-model.yml
- group: agent
  href: https://artifacts.apis.io/filament/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/filament/llms/filament-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/filament-llms.txt
- group: auth
  href: https://artifacts.apis.io/filament/security/filament-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filament-domain-security.yml
- group: auth
  title: ''
  type: SecurityAudit
  url: https://docs.filament.finance/resources/security-audits
- group: other
  title: ''
  type: BrandKit
  url: https://docs.filament.finance/resources/brand-kit
created: '2026-07-17'
description: Filament (Filament Finance) is a hybrid on-chain perpetual / derivatives DEX built on the Sei Network. It pairs an off-chain orderbook with a Compartment-Based (COMB) liquidity pool to deliver deep liquidity even in thin markets, offering up to 30x leverage on crypto perpetuals using USDC collateral and oracle-based mark prices. Filament Pro is the flagship trading platform, and the project exposes a signature-authenticated REST + WebSocket order-book API at orderbook.filament.finance for market makers and programmatic traders. The team draws on experience from Goldman Sachs, BlackRock, Persistence, and Nethermind; the protocol's smart contracts were audited by PeckShield. Added to the API Evangelist network as a portfolio-lead stub and enriched from the provider's public documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/filament.png
layout: provider
modified: '2026-07-19'
name: Filament
nav: Providers
network: true
overview: 'Filament is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, DeFi, Derivatives, and Perpetuals.


  The Filament catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Filament''s developer surface includes documentation, API reference, getting-started guide, engineering blog, sandbox, authentication, and 13 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 20.6
      score: 6.6
      weight: 0.15
    base: 25.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.38
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 39.6
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 23.4
  provenance:
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/filament/filament-2026-07-25T214446.png
security:
- kind: authentication
  name: Filament Authentication
  slug: filament-authentication
  summary_line: signature · 1 scheme
- kind: domain-security
  name: Filament Domain Security
  slug: filament-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: Place and manage a perpetual order on Filament
  slug: filament-place-perpetual-order
  url: https://artifacts.apis.io/filament/skills/filament-place-perpetual-order.md
slug: filament
tags:
- Company
- Cryptocurrency
- DeFi
- Derivatives
- Perpetuals
- Decentralized Exchange
- Trading
- Blockchain
- SEI
- Web3
website: https://filament.finance/
---
