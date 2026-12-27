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
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://market-data.grvt.io
  baseurl_source: declared
  description: Public market-data API for GRVT — instruments, currencies, supported assets, margin rules, mini/full tickers, orderbook levels, trades, trade history, candlesticks, and funding rates. No authenticatio
  name: GRVT Market Data API
  slug: grvt-market-data-api
- description: Authenticated trading API for GRVT — create/cancel orders (single, bulk, TP/SL, trigger), open orders and order history, fills, positions and position history, margin management, sub-account and fundi
  name: GRVT Trading API
  slug: grvt-trading-api
artifact_total: 10
asyncapis:
- description: ''
  name: Blue Square Group Limited Streams
  slug: blue-square-group-limited-streams
common:
- group: company
  title: ''
  type: Blog
  url: https://grvt.io/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://grvt.io/blog/rss/
- group: auth
  href: https://artifacts.apis.io/blue-square-group-limited/security/blue-square-group-limited-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blue-square-group-limited-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://grvt.io
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.grvt.io/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.grvt.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gravity-technologies
- group: agent
  href: https://artifacts.apis.io/blue-square-group-limited/llms/blue-square-group-limited-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blue-square-group-limited-llms.txt
- group: build
  href: https://artifacts.apis.io/blue-square-group-limited/packages/blue-square-group-limited-packages.yml
  title: ''
  type: Packages
  url: packages/blue-square-group-limited-packages.yml
- group: build
  href: https://artifacts.apis.io/blue-square-group-limited/packages/blue-square-group-limited-packages.yml
  title: ''
  type: SDKs
  url: packages/blue-square-group-limited-packages.yml
- group: agent
  href: https://artifacts.apis.io/blue-square-group-limited/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/blue-square-group-limited/authentication/blue-square-group-limited-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blue-square-group-limited-authentication.yml
- group: design
  href: https://artifacts.apis.io/blue-square-group-limited/errors/blue-square-group-limited-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blue-square-group-limited-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blue-square-group-limited/conventions/blue-square-group-limited-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blue-square-group-limited-conventions.yml
- group: design
  href: https://artifacts.apis.io/blue-square-group-limited/conventions/blue-square-group-limited-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/blue-square-group-limited-conventions.yml
- group: design
  href: https://artifacts.apis.io/blue-square-group-limited/data-model/blue-square-group-limited-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blue-square-group-limited-data-model.yml
- group: start
  href: https://artifacts.apis.io/blue-square-group-limited/sandbox/blue-square-group-limited-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/blue-square-group-limited-sandbox.yml
- group: design
  href: https://artifacts.apis.io/blue-square-group-limited/asyncapi/blue-square-group-limited-streams.yml
  title: ''
  type: Webhooks
  url: asyncapi/blue-square-group-limited-streams.yml
- group: design
  href: https://artifacts.apis.io/blue-square-group-limited/conformance/blue-square-group-limited-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blue-square-group-limited-conformance.yml
- group: agent
  href: https://artifacts.apis.io/blue-square-group-limited/mcp/blue-square-group-limited-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/blue-square-group-limited-mcp.yml
- group: design
  href: https://artifacts.apis.io/blue-square-group-limited/lifecycle/blue-square-group-limited-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/blue-square-group-limited-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/blue-square-group-limited/well-known/blue-square-group-limited-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blue-square-group-limited-well-known.yml
- group: auth
  href: https://artifacts.apis.io/blue-square-group-limited/well-known/blue-square-group-limited-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blue-square-group-limited-security.txt
- group: auth
  href: https://artifacts.apis.io/blue-square-group-limited/security/blue-square-group-limited-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blue-square-group-limited-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://grvt.io/.well-known/security.txt
created: '2026-07-17'
description: Blue Square Group Limited is the corporate entity behind GRVT (pronounced "gravity"), a licensed hybrid crypto derivatives exchange headquartered in Singapore and engineered by Gravity Technologies. GRVT pairs a high-performance central limit order book with self-custody settlement on a zkSync-based Layer 2, and exposes a public Market Data API and an authenticated Trading API over both REST and WebSocket. The APIs cover perpetual futures and spot trading, order management (including bulk orders, TP/SL and trigger orders), positions and margin, sub-account and funding-account summaries, transfers, deposits and withdrawals, and on-chain vault investment and redemption. Authentication combines an API-key login with Ethereum-style ECDSA (secp256k1 / EIP-712) request signing and scoped session keys. First-party Python and JavaScript/TypeScript SDKs plus published agent skills round out the developer surface. Surfaced as a portfolio company of 500 Global and enriched into the API
  Evangelist network.
image: https://avatars.githubusercontent.com/u/112316440?v=4
layout: provider
modified: '2026-10-06'
name: Blue Square Group Limited
nav: Providers
network: true
overview: 'Blue Square Group Limited is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including GRVT Market Data API, and 1 more. Tagged areas include Company, Cryptocurrency, Derivatives Exchange, Trading, and Perpetual Futures.


  The Blue Square Group Limited catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Blue Square Group Limited''s developer surface includes engineering blog, documentation, API reference, authentication, sandbox, and 20 more developer resources.'
random_paper: 37
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.25
      facet: regulatory
      mean: 20.6
      score: 22.3
      weight: 0.15
    base: 30.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.28
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 30.3
  provenance:
    conformance: derived
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 22.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blue-square-group-limited/blue-square-group-limited-2026-07-25T203437.png
security:
- kind: authentication
  name: Blue Square Group Limited Authentication
  slug: blue-square-group-limited-authentication
  summary_line: apiKey/signature · 2 schemes
- kind: domain-security
  name: Blue Square Group Limited Domain Security
  slug: blue-square-group-limited-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Blue Square Group Limited Vulnerability Disclosure
  slug: blue-square-group-limited-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
skill_count: 4
skills:
- name: account-management
  slug: blue-square-group-limited-account-management
  url: https://artifacts.apis.io/blue-square-group-limited/skills/blue-square-group-limited-account-management.md
- name: investment
  slug: blue-square-group-limited-investment
  url: https://artifacts.apis.io/blue-square-group-limited/skills/blue-square-group-limited-investment.md
- name: market-data
  slug: blue-square-group-limited-market-data
  url: https://artifacts.apis.io/blue-square-group-limited/skills/blue-square-group-limited-market-data.md
- name: perpetual-trading
  slug: blue-square-group-limited-perpetual-trading
  url: https://artifacts.apis.io/blue-square-group-limited/skills/blue-square-group-limited-perpetual-trading.md
slug: blue-square-group-limited
tags:
- Company
- Cryptocurrency
- Derivatives Exchange
- Trading
- Perpetual Futures
- Market Data
- Blockchain
- WebSocket
- Financial Services
website: https://grvt.io
---
