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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://okamistocks.io/api/v1
  baseurl_source: declared
  description: 'REST API for US equity, ETF, option and crypto market data: real-time quotes and last trades, minute and daily bars, batch snapshots, historical bars, technical indicators, market movers and most acti'
  name: OkamiStocks API
  slug: okamistocks-io-api
- description: Hosted remote MCP server (streamable HTTP) that gives AI assistants such as Claude, Cursor, VS Code and Codex CLI the same stock, option and crypto market data as the REST API, one tool per kind of re
  name: OkamiStocks MCP Server
  slug: okamistocks-io-mcp
artifact_total: 19
common:
- group: build
  href: https://artifacts.apis.io/okamistocks-io/integrations/okamistocks-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/okamistocks-io-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/okamistocks-io/rate-limits/okamistocks-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/okamistocks-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/okamistocks-io/plans/okamistocks-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/okamistocks-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/okamistocks-io/rules/okamistocks-io-rules.yml
  title: ''
  type: Spectral
  url: rules/okamistocks-io-rules.yml
- group: design
  href: https://artifacts.apis.io/okamistocks-io/json-ld/okamistocks-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/okamistocks-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/okamistocks-io/vocabulary/okamistocks-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/okamistocks-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/okamistocks-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/okamistocks-io/data-model/okamistocks-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/okamistocks-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/okamistocks-io/conventions/okamistocks-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/okamistocks-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/okamistocks-io/security/okamistocks-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/okamistocks-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/okamistocks-io/authentication/okamistocks-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/okamistocks-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/okamistocks-io/lifecycle/okamistocks-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/okamistocks-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/okamistocks-io/errors/okamistocks-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/okamistocks-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/okamistocks-io/conformance/okamistocks-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/okamistocks-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/okamistocks-io/llms/okamistocks-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/okamistocks-io-llms.txt
- group: build
  href: https://artifacts.apis.io/okamistocks-io/mcp/okamistocks-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/okamistocks-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/okamistocks-io/mcp/okamistocks-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/okamistocks-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/okamistocks-io/well-known/okamistocks-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/okamistocks-io-security.txt
- group: agent
  href: https://artifacts.apis.io/okamistocks-io/well-known/okamistocks-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/okamistocks-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/okamistocks-io/hosts/okamistocks-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/okamistocks-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/okamistocks-io/vendors/okamistocks-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/okamistocks-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://okamistocks.io/status
- group: start
  title: ''
  type: GettingStarted
  url: https://okamistocks.io/documentation#quickstart
- group: auth
  href: https://artifacts.apis.io/okamistocks-io/security/okamistocks-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/okamistocks-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/okamistocks-io/security/okamistocks-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/okamistocks-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://okamistocks.io/
- group: docs
  title: ''
  type: Documentation
  url: https://okamistocks.io/documentation
- group: company
  title: ''
  type: Blog
  url: https://okamistocks.io/blog
- group: start
  title: ''
  type: SignUp
  url: https://okamistocks.io/register
- group: start
  title: ''
  type: Login
  url: https://okamistocks.io/login
- group: operate
  title: ''
  type: Support
  url: https://okamistocks.io/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://okamistocks.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://okamistocks.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://okamistocks.io/#pricing
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://okamistocks.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://okamistocks.io/mcp
  - status: 200
    url: https://okamistocks.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: OkamiStocks is a low-cost stock market data API for developers building personal trading bots, dashboards and backtests. Over JSON/HTTPS it serves US stock and ETF quotes and last trades, minute and daily bars, historical bars, technical indicators (SMA, EMA, RSI, MACD), 52-week range and average volume, market movers and most active, NYSE market status and trading calendar, option contracts and expirations, corporate actions, news, and crypto quotes and bars. Every REST request is a POST with the API key in the request body; a hosted remote MCP server exposes the same data to AI assistants. Free, Standard and Supreme monthly plans are licensed for non-professional, personal use.
image: https://okamistocks.io/images/logo64.svg
json_schemas:
- name: CryptoIndicatorsRequest
  property_count: 10
  slug: okamistocks-io-crypto-indicators-request
- name: CryptoRealTimeData
  property_count: 14
  slug: okamistocks-io-crypto-real-time-data
- name: OptionsContractsData
  property_count: 14
  slug: okamistocks-io-options-contracts-data
- name: QuoteIndicatorsRequest
  property_count: 11
  slug: okamistocks-io-quote-indicators-request
- name: QuoteRangeStatsData
  property_count: 15
  slug: okamistocks-io-quote-range-stats-data
- name: QuoteRealTimeData
  property_count: 14
  slug: okamistocks-io-quote-real-time-data
jsonld:
- class_count: 59
  name: Okamistocks Io Context
  property_count: 115
  slug: okamistocks-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at okamistocks.io over streamable HTTP requiring an API key; 21 tools listed.
  name: OkamiStocks MCP Server
  slug: io-okamistocks-market-data
modified: '2026-12-25'
name: OkamiStocks
nav: Providers
network: true
overview: 'OkamiStocks is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Stock Market Data, Financial Data, Market Data, and Cryptocurrency.


  The OkamiStocks catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OkamiStocks'' developer surface includes authentication, getting-started guide, documentation, engineering blog, signup flow, support, pricing, and 28 more developer resources.'
plans:
- name: OkamiStocks Plans Pricing
  plan_count: 3
  slug: okamistocks-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 5
  name: OkamiStocks Rate Limits
  slug: okamistocks-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: OkamiStocks API Rules
  rule_count: 58
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 3
  slug: okamistocks-io-rules
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 20.6
      score: 37.0
      weight: 0.15
    base: 47.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.06
  coverage:
    artifact_dirs: 23
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 30.6
    developer_ergonomics: 48.3
    discoverability: 85.0
    operational_transparency: 52.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 37.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OkamiStocks Authentication
  slug: okamistocks-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: OkamiStocks Domain Security
  slug: okamistocks-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: OkamiStocks Vulnerability Disclosure
  slug: okamistocks-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: get-stock-quote
  slug: okamistocks-io-get-stock-quote
  url: https://artifacts.apis.io/okamistocks-io/skills/okamistocks-io-get-stock-quote.md
- name: pull-backtest-history
  slug: okamistocks-io-pull-backtest-history
  url: https://artifacts.apis.io/okamistocks-io/skills/okamistocks-io-pull-backtest-history.md
- name: scan-market-movers
  slug: okamistocks-io-scan-market-movers
  url: https://artifacts.apis.io/okamistocks-io/skills/okamistocks-io-scan-market-movers.md
slug: okamistocks-io
tags:
- Company
- Stock Market Data
- Financial Data
- Market Data
- Cryptocurrency
- Options
- Technical Indicators
- MCP
website: https://okamistocks.io/
---
