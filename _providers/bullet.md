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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 28.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Bullet Agentic Access
  operation_count: 37
  slug: bullet-agentic-access
  summary_line: 37 operations · 3 acting
api_count: 1
apis:
- baseURL: https://tradingapi.bullet.xyz
  baseurl_source: declared
  conformant_ops: 1
  description: The Account API from Bullet — 8 operation(s) for account.
  name: Bullet Account API
  slug: bullet-account-api
- baseURL: https://tradingapi.bullet.xyz
  baseurl_source: declared
  description: The Address API from Bullet — 1 operation(s) for address.
  name: Bullet Address API
  slug: bullet-address-api
- baseURL: https://tradingapi.bullet.xyz
  baseurl_source: declared
  conformant_ops: 2
  description: The Health API from Bullet — 4 operation(s) for health.
  name: Bullet Health API
  slug: bullet-health-api
- baseURL: https://tradingapi.bullet.xyz
  baseurl_source: declared
  conformant_ops: 9
  description: The Market-Data API from Bullet — 11 operation(s) for market-data.
  name: Bullet Market-Data API
  slug: bullet-market-data-api
- baseURL: https://tradingapi.bullet.xyz
  baseurl_source: declared
  conformant_ops: 1
  description: The Rollup API from Bullet — 3 operation(s) for rollup.
  name: Bullet Rollup API
  slug: bullet-rollup-api
- baseURL: https://tradingapi.bullet.xyz
  baseurl_source: declared
  description: The SolanaOffchainTx API from Bullet — 1 operation(s) for solanaoffchaintx.
  name: Bullet SolanaOffchainTx API
  slug: bullet-solanaoffchaintx-api
- baseURL: https://tradingapi.bullet.xyz
  baseurl_source: declared
  description: The Trading API from Bullet — 2 operation(s) for trading.
  name: Bullet Trading API
  slug: bullet-trading-api
- baseURL: https://tradingapi.bullet.xyz
  baseurl_source: declared
  description: The Tx API from Bullet — 1 operation(s) for tx.
  name: Bullet Tx API
  slug: bullet-tx-api
- baseURL: https://tradingapi.bullet.xyz
  baseurl_source: declared
  description: The User Data (Beta) API from Bullet — 6 operation(s) for user data (beta).
  name: Bullet User Data (Beta) API
  slug: bullet-user-data-beta-api
arazzos:
- description: Discover markets then pull the order book, 24h ticker, and recent trades for a symbol.
  name: Bullet market-data snapshot
  slug: bullet-market-data-snapshot
artifact_total: 25
collections:
- collection_type: open
  name: Bullet Trading Account API
  slug: open-bullet-account-api
- collection_type: open
  name: Bullet Trading Account Address API
  slug: open-bullet-address-api
- collection_type: open
  name: Bullet Trading Account Health API
  slug: open-bullet-health-api
- collection_type: open
  name: Bullet Trading Account Market-Data API
  slug: open-bullet-market-data-api
- collection_type: open
  name: Bullet Trading Account Rollup API
  slug: open-bullet-rollup-api
- collection_type: open
  name: Bullet Trading Account SolanaOffchainTx API
  slug: open-bullet-solanaoffchaintx-api
- collection_type: open
  name: Bullet Account Trading API
  slug: open-bullet-trading-api
- collection_type: open
  name: Bullet Trading Account Tx API
  slug: open-bullet-tx-api
- collection_type: open
  name: Bullet Trading Account User Data (Beta) API
  slug: open-bullet-user-data-beta-api
common:
- group: other
  href: https://artifacts.apis.io/bullet/capabilities/bullet-capability-edges.yml
  title: Bullet Business Capability Map
  type: CapabilityMap
  url: capabilities/bullet-capability-edges.yml
- group: docs
  href: https://artifacts.apis.io/bullet/openapi/_original/bullet-trading-api-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/bullet-trading-api-openapi.json
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.bullet.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bullet.xyz/
- group: docs
  title: ''
  type: APIReference
  url: https://tradingapi.bullet.xyz/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://tradingapi.bullet.xyz/docs/getting-started.html
- group: auth
  href: https://artifacts.apis.io/bullet/authentication/bullet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bullet-authentication.yml
- group: build
  href: https://artifacts.apis.io/bullet/packages/bullet-packages.yml
  title: ''
  type: Packages
  url: packages/bullet-packages.yml
- group: build
  href: https://artifacts.apis.io/bullet/packages/bullet-packages.yml
  title: ''
  type: SDKs
  url: packages/bullet-packages.yml
- group: start
  href: https://artifacts.apis.io/bullet/sandbox/bullet-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bullet-sandbox.yml
- group: design
  href: https://artifacts.apis.io/bullet/conventions/bullet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bullet-conventions.yml
- group: design
  href: https://artifacts.apis.io/bullet/errors/bullet-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bullet-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bullet/lifecycle/bullet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bullet-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bullet.xyz/
- group: design
  href: https://artifacts.apis.io/bullet/conformance/bullet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bullet-conformance.yml
- group: design
  href: https://artifacts.apis.io/bullet/data-model/bullet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bullet-data-model.yml
- group: agent
  href: https://artifacts.apis.io/bullet/mcp/bullet-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bullet-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bullet/llms/bullet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bullet-llms.txt
- group: other
  href: https://artifacts.apis.io/bullet/overlays/bullet-trading-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bullet-trading-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bullet/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bullet/arazzo/bullet-market-data-snapshot.yml
  title: Bullet market-data snapshot
  type: Arazzo
  url: arazzo/bullet-market-data-snapshot.yml
- group: agent
  href: https://artifacts.apis.io/bullet/well-known/bullet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bullet-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bullet/security/bullet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bullet-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bullet/agentic-access/bullet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bullet-agentic-access.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bulletxyz
- group: operate
  title: ''
  type: Support
  url: https://docs.bullet.xyz/exchange/help-center/contact-support.md
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.bullet.xyz/exchange/trading/fees.md
- group: start
  title: ''
  type: SignUp
  url: https://app.bullet.xyz/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.bullet.xyz/legals/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.bullet.xyz/legals/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://www.bullet.xyz/
- group: other
  title: ''
  type: X
  url: https://x.com/bulletxyz
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/QuP3YsRAtx
- group: other
  title: ''
  type: Telegram
  url: https://t.me/bullet_xyz
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bulletxyz/bullet-agent-starter
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bulletxyz/bullet-bot-starter
created: '2026-07-17'
description: Bullet is Solana's high-performance trading layer — a decentralized exchange offering perpetual futures (derivatives), spot, and lending under one unified margin engine. The Bullet Trading API is a Binance USD-M Futures (FAPI) compatible REST and WebSocket interface for market data, account and position management, and order placement via ed25519-signed transactions, with official Rust and WASM/TypeScript SDKs. Bullet runs as a sovereign rollup settling to Solana mainnet-beta, with a testnet environment for building and testing against mock assets.
image: https://tradingapi.bullet.xyz/docs/favicon-de23e50b.svg
layout: provider
modified: '2026-07-18'
name: Bullet
nav: Providers
network: true
overview: 'Bullet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Address API, Health API, and 6 more. Tagged areas include Company, DeFi, Solana, Cryptocurrency, and Derivatives.


  The Bullet catalog on APIs.io includes 1 Spectral governance ruleset.


  Bullet''s developer surface includes documentation, API reference, getting-started guide, authentication, sandbox, support, pricing, and 29 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Bullet API Rules
  rule_count: 53
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 8
  slug: bullet-rules
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 20.6
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.08
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 52.6
    developer_ergonomics: 69.2
    discoverability: 73.2
    operational_transparency: 16.7
  previous_composite: 45.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bullet/bullet-2026-07-25T204059.png
security:
- kind: authentication
  name: Bullet Authentication
  slug: bullet-authentication
  summary_line: signature · 1 scheme
- kind: domain-security
  name: Bullet Domain Security
  slug: bullet-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Monitor a Bullet account
  slug: bullet-account-monitoring
  url: https://artifacts.apis.io/bullet/skills/bullet-account-monitoring.md
- name: Pull Bullet market data
  slug: bullet-market-data
  url: https://artifacts.apis.io/bullet/skills/bullet-market-data.md
slug: bullet
tags:
- Company
- DeFi
- Solana
- Cryptocurrency
- Derivatives
- Exchange
- Trading
- Perpetuals
- Lending
- Blockchain
website: https://www.bullet.xyz/
---
