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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: true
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
  score: 31.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://ws.kuru.io
  baseurl_source: declared
  description: The Generate Token API from Kuru — 1 operation(s) for generate token.
  name: Kuru Generate Token API
  slug: kuru-generate-token-api
- baseURL: https://ws.kuru.io
  baseurl_source: declared
  description: The Quote API from Kuru — 1 operation(s) for quote.
  name: Kuru Quote API
  slug: kuru-quote-api
artifact_total: 9
collections:
- collection_type: open
  name: Kuru WebSocket Generate Token API
  slug: open-kuru-generate-token-api
- collection_type: open
  name: Kuru WebSocket Generate Token Quote API
  slug: open-kuru-quote-api
common:
- group: other
  href: https://artifacts.apis.io/kuru/overlays/kuru-flow-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kuru-flow-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.kuru.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.kuru.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kuru.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kuru.io/api-reference/generate-jwt-token
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kuru.io/sdk/quickstart-sdk
- group: company
  title: ''
  type: Blog
  url: https://blog.kuru.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kuru-Labs
- group: operate
  href: https://artifacts.apis.io/kuru/lifecycle/kuru-lifecycle.yml
  title: ''
  type: StatusPage
  url: lifecycle/kuru-lifecycle.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.kuru.io/liquidity/how-fees-work
- group: start
  title: ''
  type: SignUp
  url: https://www.kuru.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.kuru.io/legal/tradingview
- group: build
  href: https://artifacts.apis.io/kuru/packages/kuru-packages.yml
  title: ''
  type: Packages
  url: packages/kuru-packages.yml
- group: build
  href: https://artifacts.apis.io/kuru/packages/kuru-packages.yml
  title: ''
  type: SDKs
  url: packages/kuru-packages.yml
- group: build
  href: https://artifacts.apis.io/kuru/cli/kuru-cli.yml
  title: ''
  type: CLI
  url: cli/kuru-cli.yml
- group: start
  href: https://artifacts.apis.io/kuru/sandbox/kuru-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/kuru-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/kuru/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/kuru/mcp/kuru-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/kuru-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kuru/llms/kuru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kuru-llms.txt
- group: agent
  href: https://artifacts.apis.io/kuru/well-known/kuru-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kuru-well-known.yml
- group: design
  href: https://artifacts.apis.io/kuru/conformance/kuru-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kuru-conformance.yml
- group: design
  href: https://artifacts.apis.io/kuru/lifecycle/kuru-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kuru-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kuru/conventions/kuru-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kuru-conventions.yml
- group: design
  href: https://artifacts.apis.io/kuru/data-model/kuru-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kuru-data-model.yml
- group: auth
  href: https://artifacts.apis.io/kuru/authentication/kuru-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kuru-authentication.yml
- group: design
  href: https://artifacts.apis.io/kuru/errors/kuru-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kuru-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/kuru/rate-limits/kuru-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kuru-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/kuru/security/kuru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kuru-domain-security.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kuru-labs/kuru-trading-skills
created: '2026-07-17'
description: Kuru is a fully on-chain central limit order book (CLOB) decentralized exchange and smart routing aggregator built on Monad, operated by Kuru Labs. It combines an on-chain order book with AMM vault liquidity to deliver low-slippage, self-custody trading, and exposes the Kuru Flow API — a liquidity-aggregating routing engine that lets wallets, dApps and aggregators quote and build any-token-to-any-token swaps across every market on Monad, optionally appending their own referrer fee. Developers integrate through a TypeScript SDK, a Python CLOB SDK for market making, published and audited Solidity contracts, and a first-party agent skill for automated trading.
image: https://www.kuru.io/favicon-96x96.png
layout: provider
modified: '2026-07-19'
name: Kuru
nav: Providers
network: true
overview: 'Kuru publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Generate Token API and Quote API. Tagged areas include Company, DeFi, Decentralized Exchange, Order Book, and Trading.


  The Kuru catalog on APIs.io includes 1 Spectral governance ruleset.


  Kuru''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, CLI, and 22 more developer resources.'
random_paper: 15
rate_limits:
- limit_count: 1
  name: Kuru Rate Limits
  slug: kuru-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Kuru API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: kuru-rules
score:
  band: developing
  composite: 41.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 20.6
      score: 12.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.93
  coverage:
    artifact_dirs: 30
    catalog_earned: 43.5
    catalog_earned_first_party: 0.0
    catalog_gap: 71.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 31.8
    contract_quality: 59.6
    developer_ergonomics: 62.8
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 41.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: first-party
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kuru/kuru-2026-07-25T224337.png
security:
- kind: authentication
  name: Kuru Authentication
  slug: kuru-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Kuru Domain Security
  slug: kuru-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: kuru-trading-skills
  slug: kuru-trading-skills
  url: https://artifacts.apis.io/kuru/skills/kuru-trading-skills.md
slug: kuru
tags:
- Company
- DeFi
- Decentralized Exchange
- Order Book
- Trading
- Blockchain
- Monad
- Liquidity
- Swap
- Web3
website: https://www.kuru.io/
---
