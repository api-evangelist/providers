---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote Model Context Protocol server (Streamable HTTP and SSE) that lets AI agents read BitCLI documentation, fetch token-optimized BCT-30 candle matrices and cross-exchange screeners, run risk calcul
  name: BitCLI MCP Server
  slug: bitcli-mcp-server
- description: Inbound webhook gateway at wh.bitcli.io that accepts TradingView Pine Script alert JSON on a per-user secret URL and routes it as formatted cards to Telegram chats, channels and groups, Discord embeds
  name: BitCLI TradingView Webhook Gateway
  slug: bitcli-tradingview-webhook-gateway
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/bitcli-io/rate-limits/bitcli-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bitcli-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bitcli-io/plans/bitcli-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bitcli-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/bitcli-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bitcli-io/conventions/bitcli-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bitcli-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/bitcli-io/authentication/bitcli-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitcli-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bitcli-io/scopes/bitcli-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bitcli-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/bitcli-io/conformance/bitcli-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bitcli-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bitcli-io/llms/bitcli-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitcli-io-llms.txt
- group: other
  href: https://artifacts.apis.io/bitcli-io/a2a/bitcli-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/bitcli-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/bitcli-io/mcp/bitcli-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bitcli-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bitcli-io/well-known/bitcli-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bitcli-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/bitcli-io/hosts/bitcli-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bitcli-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/bitcli-io/integrations/bitcli-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/bitcli-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bitcli-io/vendors/bitcli-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bitcli-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/bitcli-io/packages/bitcli-io-packages.yml
  title: ''
  type: SDKs
  url: packages/bitcli-io-packages.yml
- group: build
  href: https://artifacts.apis.io/bitcli-io/packages/bitcli-io-packages.yml
  title: ''
  type: Packages
  url: packages/bitcli-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/bitcli-io/security/bitcli-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitcli-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bitcli.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bitcli.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BitCLI-io
- group: start
  title: ''
  type: Login
  url: https://my.bitcli.io/login
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.bitcli.io/tariffs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bitcli.io/doc/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bitcli.io/doc/terms
- group: start
  title: ''
  type: Portal
  url: https://my.bitcli.io/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://bitcli.io/doc/privacy
created: '2026-12-24'
description: BitCLI is a crypto and TradFi perpetual-futures market-intelligence and alerting platform built on a C++ engine connected to Binance Futures, Bybit and Hyperliquid WebSockets. It evaluates order flow, CVD, open interest, funding and liquidation triggers and delivers alerts to Telegram, Discord and a web hub, relays TradingView webhooks, and exposes a remote Model Context Protocol server so AI agents can pull market data, run risk calculators and arm alerts.
image: https://bitcli.io/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.bitcli.io requiring an API key; 6 tools listed.
  name: BitCLI-MCP
  slug: bitcli-mcp
modified: '2026-12-24'
name: BitCLI
nav: Providers
network: true
overview: 'BitCLI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Trading, Market Data, and Alerts.


  BitCLI''s developer surface includes authentication, documentation, pricing, developer portal, and 22 more developer resources.'
plans:
- name: BitCLI Plans Pricing
  plan_count: 7
  slug: bitcli-io-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 12
  name: BitCLI Rate Limits
  slug: bitcli-io-rate-limits
scopes:
- name: BitCLI Scopes
  scope_count: 2
  slug: bitcli-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.2
      facet: regulatory
      mean: 20.6
      score: 35.3
      weight: 0.15
    base: 35.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.4
  coverage:
    artifact_dirs: 17
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 35.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BitCLI Authentication
  slug: bitcli-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: BitCLI Domain Security
  slug: bitcli-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: bitcli
  slug: bitcli-io-bitcli
  url: https://artifacts.apis.io/bitcli-io/skills/bitcli-io-bitcli.md
slug: bitcli-io
tags:
- Company
- Cryptocurrency
- Trading
- Market Data
- Alerts
- Webhook
- MCP
- AI Agents
website: https://bitcli.io/
---
