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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.overlay.market
  baseurl_source: declared
  description: CoinGecko/CMC-style aggregator market-data feed.
  name: Overlay Aggregator API
  slug: overlay-aggregator-api
- baseURL: https://api.overlay.market
  baseurl_source: declared
  conformant_ops: 1
  description: Price overview and OHLC chart data.
  name: Overlay Charts API
  slug: overlay-charts-api
- baseURL: https://api.overlay.market
  baseurl_source: declared
  conformant_ops: 0
  description: Market catalog and metadata.
  name: Overlay Markets API
  slug: overlay-markets-api
artifact_total: 10
collections:
- collection_type: open
  name: Overlay Market Data Aggregator API
  slug: open-overlay-aggregator-api
- collection_type: open
  name: Overlay Market Data Aggregator Charts API
  slug: open-overlay-charts-api
- collection_type: open
  name: Overlay Market Data Aggregator Markets API
  slug: open-overlay-markets-api
common:
- group: company
  title: ''
  type: Website
  url: https://overlay.market
- group: docs
  title: ''
  type: Documentation
  url: https://docs.overlay.market/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.overlay.market/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.overlay.market/api/aggregator-market-data
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/overlay-market
- group: operate
  title: ''
  type: Support
  url: https://redrct.overlay.market/discord
- group: other
  title: ''
  type: Whitepaper
  url: https://redrct.overlay.market/whitepaper
- group: docs
  href: https://artifacts.apis.io/overlay/openapi/_original/overlay-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/overlay-openapi.yml
- group: auth
  href: https://artifacts.apis.io/overlay/authentication/overlay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/overlay-authentication.yml
- group: design
  href: https://artifacts.apis.io/overlay/conventions/overlay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/overlay-conventions.yml
- group: design
  href: https://artifacts.apis.io/overlay/errors/overlay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/overlay-problem-types.yml
- group: design
  href: https://artifacts.apis.io/overlay/lifecycle/overlay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/overlay-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/overlay/conformance/overlay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/overlay-conformance.yml
- group: design
  href: https://artifacts.apis.io/overlay/data-model/overlay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/overlay-data-model.yml
- group: other
  href: https://artifacts.apis.io/overlay/overlays/overlay-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/overlay-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/overlay/llms/overlay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/overlay-llms.txt
- group: agent
  href: https://artifacts.apis.io/overlay/mcp/overlay-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/overlay-mcp.yml
- group: build
  href: https://artifacts.apis.io/overlay/packages/overlay-packages.yml
  title: ''
  type: Packages
  url: packages/overlay-packages.yml
- group: build
  href: https://artifacts.apis.io/overlay/packages/overlay-packages.yml
  title: ''
  type: SDKs
  url: packages/overlay-packages.yml
- group: agent
  href: https://artifacts.apis.io/overlay/skills/overlay-market.md
  title: ''
  type: AgentSkill
  url: skills/overlay-market.md
- group: auth
  href: https://artifacts.apis.io/overlay/security/overlay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/overlay-domain-security.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/overlay-market/agent-skill
created: '2026-07-17'
description: Overlay is a decentralized perpetual-futures protocol on BNB Smart Chain (chain id 56) that lets anyone trade and permissionlessly create markets for emerging, pre-CEX, and narrative-driven assets against any verifiable data feed. Positions are synthetic — traders trade against a protocol-managed price feed with USDT/stablecoin collateral rather than an order book — with a dynamic risk engine managing thin markets and zero liquidity requirements. Overlay exposes a public, unauthenticated market-data API (aggregator contracts, contract specs, market catalog, charts price overview), a TypeScript SDK, a GraphQL subgraph, and a provider-published Agent Skill for automated trading. Backed by Polychain.
image: https://avatars.githubusercontent.com/u/70023182?v=4
layout: provider
modified: '2026-07-20'
name: Overlay
nav: Providers
network: true
overview: 'Overlay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Aggregator API, Charts API, and Markets API. Tagged areas include Company, DeFi, Perpetual Futures, Derivatives, and Trading.


  The Overlay catalog on APIs.io includes 1 Spectral governance ruleset.


  Overlay''s developer surface includes documentation, API reference, support, authentication, and 18 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Overlay API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: overlay-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 20.6
      score: 11.8
      weight: 0.15
    base: 35.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.29
  coverage:
    artifact_dirs: 22
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 57.3
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 34.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 11.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/overlay/overlay-2026-08-07T191129.png
security:
- kind: authentication
  name: Overlay Authentication
  slug: overlay-authentication
  summary_line: none · 1 scheme
- kind: domain-security
  name: Overlay Domain Security
  slug: overlay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: overlay-market
  slug: overlay-market
  url: https://artifacts.apis.io/overlay/skills/overlay-market.md
slug: overlay
tags:
- Company
- DeFi
- Perpetual Futures
- Derivatives
- Trading
- Market Data
- BNB Smart Chain
- Blockchain
- Web3
website: https://overlay.market
---
