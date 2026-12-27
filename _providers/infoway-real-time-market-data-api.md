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
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: wss://data.infoway.io/ws
  baseurl_source: declared
  description: Persistent WebSocket connection for real-time trades, order-book depth, candlesticks and multilingual news. Integer protocol-code framing (10000 subscribe trade, 10002 trade push, 10003/10005 depth, 1
  name: Infoway WebSocket Streaming API
  slug: infoway-websocket-streaming-api
- description: 'Official Model Context Protocol server (PyPI infoway-mcp-server) exposing 17 tools over stdio for real-time quotes, depth, K-line, market temperature and breadth, global indexes, industry and concept '
  name: Infoway Financial Data MCP Server
  slug: infoway-financial-data-mcp-server
- baseURL: https://data.infoway.io
  baseurl_source: declared
  description: The Common API from Infoway Real-time Market Data API — 7 operation(s) for common.
  name: Infoway Real-time Market Data API Common API
  phrasing_intents:
  - id: get_commonbatch_kline{klineType}{klineNum}{codes}
    intent: Get k-line bars for several symbols
    question: Can I get 5-minute bars for a list of stocks in one request?
  - id: get_commonbatch_depth{codes}
    intent: Get depth for several symbols
    question: Can I get order book depth for a list of stocks in one call?
  - id: get_commonbatch_trade{codes}
    intent: Get trades for several symbols
    question: Can I get recent trades for a list of symbols at once?
  - id: get_commonbasicmarketstrading_days
    intent: Get trading days for a market
    question: Which days were trading days for a given market?
  - id: get_symbolsinfo
    intent: Get basic info for symbols
    question: Can I get the basic info for a list of stocks in one request?
  - id: get_commonbasicsymbols
    intent: List symbols of a type
    question: Which stocks or futures are available on a market?
  - id: get_commonbaiscmarkets
    intent: List supported markets
    question: Which markets does the data feed support?
  phrasing_ops: 7
  slug: infoway-real-time-market-data-api-common-api
- baseURL: https://data.infoway.io
  baseurl_source: declared
  description: The Crypto API from Infoway Real-time Market Data API — 3 operation(s) for crypto.
  name: Infoway Real-time Market Data API Crypto API
  phrasing_intents:
  - id: get_cryptobatch_kline{klineType}{klineNum}{codes}
    intent: Get klines for several crypto pairs
    question: Can I get 1-minute candles for BTC and ETH?
  - id: get_cryptobatch_depth{codes}
    intent: Get order book depths for several crypto pairs
    question: Can I get the best bid and ask for several crypto pairs at once?
  - id: get_cryptobatch_trade{codes}
    intent: Get recent trades for several crypto pairs
    question: Can I get the latest trades for several crypto pairs in one request?
  phrasing_ops: 3
  slug: infoway-real-time-market-data-api-crypto-api
- baseURL: https://data.infoway.io
  baseurl_source: declared
  description: The Stock API from Infoway Real-time Market Data API — 3 operation(s) for stock.
  name: Infoway Real-time Market Data API Stock API
  phrasing_intents:
  - id: get_stockbatch_kline{klineType}{klineNum}{codes}
    intent: Get k-line bars for several stocks
    question: Can I get 1-minute bars for a batch of stocks?
  - id: get_stockbatch_depth{codes}
    intent: Get order book depth for several stocks
    question: Can I see the buy and sell depth for a list of stocks at once?
  - id: get_stockbatch_trade{codes}
    intent: Get trade ticks for several stocks
    question: Can I get the latest trade ticks for a batch of stocks?
  phrasing_ops: 3
  slug: infoway-real-time-market-data-api-stock-api
artifact_total: 19
asyncapis:
- description: 'Real-time push of trades, order-book depth, candlesticks (K-line) and news over a single WebSocket connection. PROVENANCE: Infoway publishes NO AsyncAPI document. This document was DERIVED by API Evan'
  name: Infoway WebSocket Streaming API
  slug: infoway-real-time-market-data-api-streaming-asyncapi
collections:
- collection_type: open
  name: REST Common API
  slug: open-infoway-real-time-market-data-api-common-api
- collection_type: open
  name: REST Crypto API
  slug: open-infoway-real-time-market-data-api-crypto-api
- collection_type: open
  name: REST Stock API
  slug: open-infoway-real-time-market-data-api-stock-api
common:
- group: commercial
  href: https://artifacts.apis.io/infoway-real-time-market-data-api/plans/infoway-real-time-market-data-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/infoway-real-time-market-data-api-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.infoway.io/feed/
- group: company
  title: ''
  type: Website
  url: https://www.infoway.io/
- group: other
  href: https://artifacts.apis.io/infoway-real-time-market-data-api/overlays/infoway-real-time-market-data-api-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infoway-real-time-market-data-api-openapi-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/infoway-api/infoway-mcp-server/issues
- group: auth
  href: https://artifacts.apis.io/infoway-real-time-market-data-api/security/infoway-real-time-market-data-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infoway-real-time-market-data-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/infoway-real-time-market-data-api/authentication/infoway-real-time-market-data-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/infoway-real-time-market-data-api-authentication.yml
- group: build
  href: https://artifacts.apis.io/infoway-real-time-market-data-api/packages/infoway-real-time-market-data-api-packages.yml
  title: ''
  type: Packages
  url: packages/infoway-real-time-market-data-api-packages.yml
- group: build
  href: https://artifacts.apis.io/infoway-real-time-market-data-api/packages/infoway-real-time-market-data-api-packages.yml
  title: ''
  type: SDKs
  url: packages/infoway-real-time-market-data-api-packages.yml
- group: design
  href: https://artifacts.apis.io/infoway-real-time-market-data-api/conventions/infoway-real-time-market-data-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/infoway-real-time-market-data-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/infoway-real-time-market-data-api/errors/infoway-real-time-market-data-api-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/infoway-real-time-market-data-api-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/infoway-real-time-market-data-api/rate-limits/infoway-real-time-market-data-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/infoway-real-time-market-data-api-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/infoway-real-time-market-data-api/lifecycle/infoway-real-time-market-data-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/infoway-real-time-market-data-api-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.infoway.io
- group: design
  href: https://artifacts.apis.io/infoway-real-time-market-data-api/conformance/infoway-real-time-market-data-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infoway-real-time-market-data-api-conformance.yml
- group: design
  href: https://artifacts.apis.io/infoway-real-time-market-data-api/data-model/infoway-real-time-market-data-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/infoway-real-time-market-data-api-data-model.yml
- group: agent
  href: https://artifacts.apis.io/infoway-real-time-market-data-api/llms/infoway-real-time-market-data-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infoway-real-time-market-data-api-llms.txt
- group: agent
  href: https://artifacts.apis.io/infoway-real-time-market-data-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.infoway.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.infoway.io/
- group: docs
  title: ''
  type: APIReference
  url: https://infoway.readme.io/reference/quick-start
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.infoway.io/getting-started/quick-start
- group: operate
  title: ''
  type: Support
  url: https://infoway.io/en/feedback
- group: company
  title: ''
  type: Blog
  url: https://blog.infoway.io/en/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/infoway-api
- group: commercial
  title: ''
  type: Pricing
  url: https://infoway.io/en#pricing
- group: start
  title: ''
  type: SignUp
  url: https://infoway.io/en/create-account
- group: start
  title: ''
  type: Login
  url: https://infoway.io/en/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://infoway.io/en/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://infoway.io/en/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/infoway-real-time-market-data-api/terms/infoway-real-time-market-data-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/infoway-real-time-market-data-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/infoway-real-time-market-data-api/privacy/infoway-real-time-market-data-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/infoway-real-time-market-data-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/infoway-real-time-market-data-api/eligibility/infoway-real-time-market-data-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/infoway-real-time-market-data-api-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/infoway-real-time-market-data-api/ai-preferences/infoway-real-time-market-data-api-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/infoway-real-time-market-data-api-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/infoway-real-time-market-data-api/data-license/infoway-real-time-market-data-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/infoway-real-time-market-data-api-data-license.yml
created: '2026-08-08'
description: 'Infoway is a real-time and historical financial market-data provider covering equities (US, Hong Kong, China A-shares, Japan, South Korea, India), forex, cryptocurrencies across 30+ exchanges, and commodities/futures. It ships two surfaces from the host data.infoway.io: a REST/HTTP API for symbol reference data, trading calendars, last-trade ticks, order-book depth and candlestick (K-line) history, and a WebSocket streaming API that pushes trades, depth, candles and multilingual news with millisecond latency. Both authenticate with a single API key whose entitlements follow the plan it was issued against (Free through Professional). Infoway publishes per-endpoint OpenAPI 3.0.0 definitions on its ReadMe developer hub, official Python, Node.js and Java SDKs, an llms.txt documentation index, and a stdio MCP server exposing 17 financial-data tools with a provider-authored Agent Skill.'
finops:
- has_sources: true
  method: derived
  name: Infoway Real-time Market Data API Finops
  primary_unit: subscription
  service_category: ''
  slug: infoway-real-time-market-data-api-finops
  template: false
image: https://infoway.io/favicon.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 17 tools listed.
  name: Infoway Real-time Market Data API MCP Server
  slug: infoway
modified: '2026-10-06'
name: Infoway Real-time Market Data API
nav: Providers
network: true
overview: 'Infoway Real-time Market Data API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Infoway WebSocket Streaming API, Common API, Crypto API, and 2 more. Tagged areas include Stock API, Forex API, Crypto API, Commodities API, and Futures API.


  The Infoway Real-time Market Data API catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Infoway Real-time Market Data API''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 28 more developer resources.'
plans:
- name: Infoway Real-time Market Data API Plans Pricing
  plan_count: 4
  slug: infoway-real-time-market-data-api-plans-pricing
- name: Infoway Real-time Market Data API Price Estimates
  plan_count: 0
  slug: infoway-real-time-market-data-api-price-estimates
random_paper: 9
rate_limits:
- limit_count: 0
  name: Infoway Real-time Market Data API Rate Limits
  slug: infoway-real-time-market-data-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Infoway Real-time Market Data API API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: infoway-real-time-market-data-api-rules
score:
  band: strong
  composite: 58.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.6
      score: 24.0
      weight: 0.15
    base: 57.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.5
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 58.6
    developer_ergonomics: 69.8
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 58.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/infoway-real-time-market-data-api/infoway-real-time-market-data-api-2026-08-17T081000.png
security:
- kind: authentication
  name: Infoway Real-time Market Data API Authentication
  slug: infoway-real-time-market-data-api-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Infoway Real-time Market Data API Domain Security
  slug: infoway-real-time-market-data-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: infoway-financial-data
  slug: infoway-real-time-market-data-api-financial-data-skill
  url: https://artifacts.apis.io/infoway-real-time-market-data-api/skills/infoway-real-time-market-data-api-financial-data-skill.md
- name: infoway-quote-and-kline
  slug: infoway-real-time-market-data-api-quote-and-kline
  url: https://artifacts.apis.io/infoway-real-time-market-data-api/skills/infoway-real-time-market-data-api-quote-and-kline.md
slug: infoway-real-time-market-data-api
tags:
- Stock API
- Forex API
- Crypto API
- Commodities API
- Futures API
- Market Data
- Real-Time Data
- WebSocket
- Financial Data
- Fintech
- Historical Data
- Real-Time
website: https://www.infoway.io/
---
