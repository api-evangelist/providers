---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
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
    error_semantics: documented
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
  score: 29.4
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: 'Crypto market data API from Altrady Data: tickers, order books, trades and candles from many exchanges normalized to one EXCHANGE_QUOTE_BASE symbol format, plus news, an economic calendar and market i'
  name: Altrady Data API
  slug: altrady-data-api
- description: 'Webhook signal API for Altrady signal bots on api.altrady.com: a JSON signal carrying the bot API key and secret opens, increases, reduces, closes or reverses positions, and a separate endpoint starts'
  name: Altrady Signal Bot Webhook API
  slug: altrady-signal-bot-webhook-api
- description: Remote streamable-HTTP MCP server listed in the official MCP registry as com.altrady/altrady. An AI assistant signs in with the user Altrady account over OAuth and can read positions, alerts, bots, wa
  name: Altrady MCP Server
  slug: altrady-mcp-server
- description: 'Embeddable trading chart library for web apps, built on klinecharts, distributed as @altrady/charts (Community), @altrady/charts-pro and @altrady/charts-enterprise packages downloaded from the Charts '
  name: Altrady Charts
  slug: altrady-charts
artifact_total: 24
common:
- group: operate
  href: https://artifacts.apis.io/altrady-com/rate-limits/altrady-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/altrady-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/altrady-com/plans/altrady-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/altrady-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/altrady-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/altrady-com/components/altrady-com-components.yml
  title: ''
  type: Components
  url: components/altrady-com-components.yml
- group: operate
  href: https://artifacts.apis.io/altrady-com/changelog/altrady-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/altrady-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/altrady-com/conventions/altrady-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/altrady-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/altrady-com/sandbox/altrady-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/altrady-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/altrady-com/authentication/altrady-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/altrady-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/altrady-com/scopes/altrady-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/altrady-com-scopes.yml
- group: operate
  href: https://artifacts.apis.io/altrady-com/lifecycle/altrady-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/altrady-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/altrady-com/lifecycle/altrady-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/altrady-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/altrady-com/errors/altrady-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/altrady-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/altrady-com/conformance/altrady-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/altrady-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/altrady-com/llms/altrady-com-market-data-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/altrady-com-market-data-docs-llms.txt
- group: agent
  href: https://artifacts.apis.io/altrady-com/llms/altrady-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/altrady-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/altrady-com/mcp/altrady-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/altrady-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/altrady-com/well-known/altrady-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/altrady-com-security.txt
- group: auth
  href: https://artifacts.apis.io/altrady-com/well-known/altrady-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/altrady-com-help-security.txt
- group: auth
  href: https://artifacts.apis.io/altrady-com/well-known/altrady-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/altrady-com-app-security.txt
- group: auth
  href: https://artifacts.apis.io/altrady-com/well-known/altrady-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/altrady-com-api-security.txt
- group: auth
  href: https://artifacts.apis.io/altrady-com/well-known/altrady-com-altrady-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/altrady-com-altrady-security.txt
- group: agent
  href: https://artifacts.apis.io/altrady-com/well-known/altrady-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/altrady-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/altrady-com/hosts/altrady-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/altrady-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/altrady-com/integrations/altrady-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/altrady-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/altrady-com/vendors/altrady-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/altrady-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/altrady-com/packages/altrady-com-packages.yml
  title: ''
  type: SDKs
  url: packages/altrady-com-packages.yml
- group: build
  href: https://artifacts.apis.io/altrady-com/packages/altrady-com-packages.yml
  title: ''
  type: Packages
  url: packages/altrady-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/altrady-com/security/altrady-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/altrady-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/altrady-com/security/altrady-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/altrady-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.altrady.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.altrady.com/market-data/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.altrady.com/market-data/docs/charts/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.altrady.com/market-data/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.altrady.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.altrady.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.altrady.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.altrady.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.altrady.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.altrady.com
- group: operate
  title: ''
  type: StatusPage
  url: https://help.altrady.com/status
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/altrady
- group: auth
  title: ''
  type: Security
  url: https://www.altrady.com/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.altrady.com/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.altrady.com/mcp
  - status: 401
    url: https://help.altrady.com/mcp
  - status: 200
    url: https://altrady.com/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Altrady (Altrady BV, Leidschendam, the Netherlands) is a crypto trading platform that connects to major exchanges such as Binance, Bybit, Coinbase, Kraken, KuCoin and OKX through exchange API keys and brings smart orders, grid, DCA, signal and webhook trading bots, alerts, watchlists, backtesting and portfolio management into one workspace. For developers it publishes the Altrady Data market data API (REST and WebSocket prices, order books, trades and candles normalized across exchanges, with the @altrady/data JavaScript SDK, formerly coinrayjs), the embeddable Altrady Charts library, a webhook signal API for driving signal bots from TradingView or your own code, and a remote OAuth-protected MCP server that lets Claude, ChatGPT, Cursor and other AI assistants read account data and prepare trades that the user confirms.
image: https://www.altrady.com/assets/charts/apple-touch-icon-c8c4d790.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.altrady.com requiring OAuth; 44 tools listed.
  name: Altrady MCP Server
  slug: altrady-mcp-server
modified: '2026-12-24'
name: Altrady
nav: Providers
network: true
overview: 'Altrady is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Trading, Trading Bots, and Market Data.


  Altrady''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 36 more developer resources.'
plans:
- name: Altrady Plans Pricing
  plan_count: 4
  slug: altrady-com-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 4
  name: Altrady Rate Limits
  slug: altrady-com-rate-limits
scopes:
- name: Altrady Scopes
  scope_count: 17
  slug: altrady-com-scopes
  summary_line: 17 scopes
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 20.6
      score: 46.8
      weight: 0.15
    base: 49.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.01
  coverage:
    artifact_dirs: 21
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 76.7
    discoverability: 90.0
    operational_transparency: 78.6
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 46.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Altrady Authentication
  slug: altrady-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Altrady Domain Security
  slug: altrady-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Altrady Vulnerability Disclosure
  slug: altrady-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 13
skills:
- name: altrady-alert-manager
  slug: altrady-com-altrady-alert-manager
  url: https://artifacts.apis.io/altrady-com/skills/altrady-com-altrady-alert-manager.md
- name: altrady-backtest-analyzer
  slug: altrady-com-altrady-backtest-analyzer
  url: https://artifacts.apis.io/altrady-com/skills/altrady-com-altrady-backtest-analyzer.md
- name: altrady-grid-bot-builder
  slug: altrady-com-altrady-grid-bot-builder
  url: https://artifacts.apis.io/altrady-com/skills/altrady-com-altrady-grid-bot-builder.md
- name: altrady-market-scanner
  slug: altrady-com-altrady-market-scanner
  url: https://artifacts.apis.io/altrady-com/skills/altrady-com-altrady-market-scanner.md
- name: altrady-morning-check
  slug: altrady-com-altrady-morning-check
  url: https://artifacts.apis.io/altrady-com/skills/altrady-com-altrady-morning-check.md
- name: altrady-position-manager
  slug: altrady-com-altrady-position-manager
  url: https://artifacts.apis.io/altrady-com/skills/altrady-com-altrady-position-manager.md
- name: altrady-report-archive
  slug: altrady-com-altrady-report-archive
  url: https://artifacts.apis.io/altrady-com/skills/altrady-com-altrady-report-archive.md
- name: altrady-risk-sizer
  slug: altrady-com-altrady-risk-sizer
  url: https://artifacts.apis.io/altrady-com/skills/altrady-com-altrady-risk-sizer.md
- name: altrady-signal-bot-builder
  slug: altrady-com-altrady-signal-bot-builder
  url: https://artifacts.apis.io/altrady-com/skills/altrady-com-altrady-signal-bot-builder.md
- name: altrady-smart-entry
  slug: altrady-com-altrady-smart-entry
  url: https://artifacts.apis.io/altrady-com/skills/altrady-com-altrady-smart-entry.md
- name: altrady-technical-analysis
  slug: altrady-com-altrady-technical-analysis
  url: https://artifacts.apis.io/altrady-com/skills/altrady-com-altrady-technical-analysis.md
- name: altrady-trade-review
  slug: altrady-com-altrady-trade-review
  url: https://artifacts.apis.io/altrady-com/skills/altrady-com-altrady-trade-review.md
- name: altrady-watchlist-curator
  slug: altrady-com-altrady-watchlist-curator
  url: https://artifacts.apis.io/altrady-com/skills/altrady-com-altrady-watchlist-curator.md
slug: altrady-com
tags:
- Company
- Cryptocurrency
- Trading
- Trading Bots
- Market Data
- WebSocket
- MCP
- Cryptocurrency Exchanges
- Webhook
- Fintech
website: https://www.altrady.com/
---
