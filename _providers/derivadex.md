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
    pagination_ratio: na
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
  score: 23.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://exchange.derivadex.com
  baseurl_source: declared
  conformant_ops: 3
  description: Order book, tickers, mark prices, and order updates
  name: DerivaDEX Market API
  slug: derivadex-market-api
- baseURL: https://exchange.derivadex.com
  baseurl_source: declared
  conformant_ops: 5
  description: Protocol aggregations, supply, positions, strategies, fees, and trader data
  name: DerivaDEX Stats API
  slug: derivadex-stats-api
- baseURL: https://exchange.derivadex.com
  baseurl_source: declared
  conformant_ops: 4
  description: Health, server time, and exchange configuration
  name: DerivaDEX System API
  slug: derivadex-system-api
artifact_total: 10
collections:
- collection_type: open
  name: DerivaDEX Exchange & Stats Market API
  slug: open-derivadex-market-api
- collection_type: open
  name: DerivaDEX Exchange & Market Stats API
  slug: open-derivadex-stats-api
- collection_type: open
  name: DerivaDEX Exchange & Stats Market System API
  slug: open-derivadex-system-api
common:
- group: auth
  href: https://artifacts.apis.io/derivadex/security/derivadex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/derivadex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://derivadex.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.derivadex.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.derivadex.io/
- group: docs
  title: ''
  type: APIReference
  url: https://exchange.derivadex.com/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.derivadex.io/introduction/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/derivadex
- group: operate
  title: ''
  type: StatusPage
  url: https://7w33wrnn4p7q.statuspage.io/
- group: start
  title: ''
  type: SignUp
  url: https://exchange.derivadex.com/
- group: docs
  href: https://artifacts.apis.io/derivadex/openapi/_original/derivadex-exchange-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/derivadex-exchange-openapi.yml
- group: other
  href: https://artifacts.apis.io/derivadex/overlays/derivadex-exchange-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/derivadex-exchange-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/derivadex/authentication/derivadex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/derivadex-authentication.yml
- group: design
  href: https://artifacts.apis.io/derivadex/conventions/derivadex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/derivadex-conventions.yml
- group: design
  href: https://artifacts.apis.io/derivadex/errors/derivadex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/derivadex-problem-types.yml
- group: design
  href: https://artifacts.apis.io/derivadex/data-model/derivadex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/derivadex-data-model.yml
- group: agent
  href: https://artifacts.apis.io/derivadex/mcp/derivadex-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/derivadex-mcp.yml
- group: design
  href: https://artifacts.apis.io/derivadex/conformance/derivadex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/derivadex-conformance.yml
- group: design
  href: https://artifacts.apis.io/derivadex/lifecycle/derivadex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/derivadex-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/derivadex/sandbox/derivadex-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/derivadex-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/derivadex/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/derivadex/llms/derivadex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/derivadex-llms.txt
created: '2026-07-17'
description: DerivaDEX is a decentralized cryptocurrency derivatives exchange for perpetual swaps, governed from day one by the DerivaDAO and its DDX token. It aims to pair the performance and usability of a centralized exchange with the custody and transparency of DeFi, using on-chain settlement, an insurance fund, trade mining, and a checkpointed price feed. DerivaDEX publishes a public REST API (exchange system and market-data endpoints plus protocol/stats aggregations) documented at docs.derivadex.io and exchange.derivadex.com/api-docs, an Authenticated REST API and a Realtime API, an on-chain explorer, and a governance app. Mainnet runs as a limited-access pilot on Ethereum with a public Sepolia testnet, and the exchange is licensed by the Bermuda Monetary Authority. Backed by Polychain Capital.
image: https://exchange.derivadex.com/icons/512.png
layout: provider
modified: '2026-07-18'
name: DerivaDEX
nav: Providers
network: true
overview: 'DerivaDEX publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Market API, Stats API, and System API. Tagged areas include Company, Defi Derivatives, Cryptocurrency, Derivatives, and Perpetual Swaps.


  The DerivaDEX catalog on APIs.io includes 1 Spectral governance ruleset.


  DerivaDEX''s developer surface includes documentation, API reference, getting-started guide, signup flow, authentication, sandbox, and 15 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: DerivaDEX API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: derivadex-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 20.6
      score: 12.8
      weight: 0.15
    base: 37.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.45
  coverage:
    artifact_dirs: 20
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 56.5
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 36.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/derivadex/derivadex-2026-07-25T211741.png
security:
- kind: authentication
  name: DerivaDEX Authentication
  slug: derivadex-authentication
  summary_line: none/wallet-signature · 2 schemes
- kind: domain-security
  name: DerivaDEX Domain Security
  slug: derivadex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Read DerivaDEX market data
  slug: derivadex-market-data
  url: https://artifacts.apis.io/derivadex/skills/derivadex-market-data.md
slug: derivadex
tags:
- Company
- Defi Derivatives
- Cryptocurrency
- Derivatives
- Perpetual Swaps
- Decentralized Exchange
- Trading
- Blockchain
- Market Data
- DeFi
website: https://derivadex.com
---
