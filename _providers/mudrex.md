---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    idempotency: false
    markdown_negotiation: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Programmatic control over a Mudrex futures trading account. Transfer funds between the spot and futures wallets (USDT and INR), list tradeable instruments and contract specifications, get and set leve
  name: Mudrex Futures Trading API
  slug: mudrex-futures-trading-api
- description: 'Public, unauthenticated market-data surface for Mudrex linear perpetual futures. Over REST it returns bulk historical OHLCV price klines (GET /price/kline, up to 25 assets and 1440 candles per asset) '
  name: Mudrex Market Data API
  slug: mudrex-market-data-api
- description: Mudrex's official hosted Model Context Protocol server, which exposes the Mudrex Futures Trading API to MCP-capable AI assistants as 20 tools across orders, positions, risk management (stop-loss/take-
  name: Mudrex MCP Server
  slug: mudrex-mcp-server
artifact_total: 12
asyncapis:
- description: ''
  name: Mudrex Market Data Streams
  slug: mudrex-market-data-streams
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://mudrex.com/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://mudrex.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mudrex.com/pro-trading
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trade.mudrex.com/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.trade.mudrex.com/docs/quick-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.trade.mudrex.com/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://mudrex.com/support
- group: company
  title: ''
  type: Blog
  url: https://mudrex.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mudrex
- group: commercial
  title: ''
  type: Pricing
  url: https://mudrex.com/fee-and-compliance
- group: start
  title: ''
  type: SignUp
  url: https://mudrex.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mudrex.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mudrex.com/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://mudrex.com/security
- group: auth
  href: https://artifacts.apis.io/mudrex/security/mudrex-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mudrex-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mudrex/security/mudrex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mudrex-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mudrex/authentication/mudrex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mudrex-authentication.yml
- group: design
  href: https://artifacts.apis.io/mudrex/conventions/mudrex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mudrex-conventions.yml
- group: design
  href: https://artifacts.apis.io/mudrex/errors/mudrex-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/mudrex-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/mudrex/rate-limits/mudrex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mudrex-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/mudrex/lifecycle/mudrex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mudrex-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/mudrex/changelog/mudrex-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mudrex-changelog.yml
- group: design
  href: https://artifacts.apis.io/mudrex/conformance/mudrex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mudrex-conformance.yml
- group: design
  href: https://artifacts.apis.io/mudrex/data-model/mudrex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mudrex-data-model.yml
- group: build
  href: https://artifacts.apis.io/mudrex/packages/mudrex-packages.yml
  title: ''
  type: Packages
  url: packages/mudrex-packages.yml
- group: build
  href: https://artifacts.apis.io/mudrex/packages/mudrex-packages.yml
  title: ''
  type: SDKs
  url: packages/mudrex-packages.yml
- group: agent
  href: https://artifacts.apis.io/mudrex/mcp/mudrex-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mudrex-mcp.yml
- group: build
  href: https://artifacts.apis.io/mudrex/mcp/mudrex-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/mudrex-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mudrex/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/mudrex/llms/mudrex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mudrex-llms.txt
- group: commercial
  href: https://artifacts.apis.io/mudrex/terms/mudrex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mudrex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mudrex/privacy/mudrex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mudrex-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mudrex/compliance/mudrex-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mudrex-compliance.yml
- group: other
  href: https://artifacts.apis.io/mudrex/eligibility/mudrex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mudrex-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mudrex/ai-preferences/mudrex-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mudrex-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mudrex/data-license/mudrex-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mudrex-data-license.yml
created: '2026-08-04'
description: Mudrex is a US-headquartered, Bengaluru-based crypto investment and trading platform founded in 2018 and registered with India's Financial Intelligence Unit (FIU-IND). It serves retail and pro traders with spot trading, curated Coin Sets, and USDT- and INR-margined perpetual futures. Its developer surface is the Mudrex Futures API — a REST trading API under https://trade.mudrex.com/fapi/v1 covering wallet transfers, asset discovery, leverage and margin type, order create/amend/cancel, position management with stop-loss/take-profit, liquidation pricing and fee history — plus a public, unauthenticated market-data surface (historical price and mark-price klines over REST, live kline/mark-kline/ticker streams over WebSocket) and an officially hosted MCP server at https://mudrex.com/mcp that exposes 20 trading tools to AI agents. Authentication is a single X-Authentication API-key header issued after KYC and TOTP two-factor enrollment. An official Python SDK ships on PyPI as mudrex-sdk.
image: https://mudrex.com/favicon.ico
layout: provider
mcp_servers:
- description: Mudrex operates an official hosted MCP server at https://mudrex.com/mcp that converts the Mudrex Futures Trading API into MCP tools for AI assistants. Clients connect through mcp-remote and authentica
  name: Mudrex MCP Server
  slug: mudrex
modified: '2026-10-06'
name: Mudrex
nav: Providers
network: true
overview: 'Mudrex is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Trading, Futures, and Financial Services.


  The Mudrex catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Mudrex''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 29 more developer resources.'
random_paper: 21
rate_limits:
- limit_count: 13
  name: Mudrex Rate Limits
  slug: mudrex-rate-limits
score:
  band: developing
  composite: 46.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.43
      facet: regulatory
      mean: 20.6
      score: 23.5
      weight: 0.15
    base: 45.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.12
  coverage:
    artifact_dirs: 29
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 55.2
    discoverability: 80.0
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 46.1
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mudrex/mudrex-2026-08-07T184429.png
security:
- kind: authentication
  name: Mudrex Authentication
  slug: mudrex-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Mudrex Domain Security
  slug: mudrex-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Mudrex Trust Center
  slug: mudrex-trust-center
  summary_line: ISO 27001:2022, SOC 2 Type II
skill_count: 3
skills:
- name: Manage risk on an open Mudrex position
  slug: mudrex-manage-position-risk
  url: https://artifacts.apis.io/mudrex/skills/mudrex-manage-position-risk.md
- name: Place a Mudrex futures order
  slug: mudrex-place-futures-order
  url: https://artifacts.apis.io/mudrex/skills/mudrex-place-futures-order.md
- name: Read and stream Mudrex market data
  slug: mudrex-stream-market-data
  url: https://artifacts.apis.io/mudrex/skills/mudrex-stream-market-data.md
slug: mudrex
tags:
- Company
- Cryptocurrency
- Trading
- Futures
- Financial Services
- Fintech
- Market Data
- Exchange
- India
website: https://mudrex.com/
---
