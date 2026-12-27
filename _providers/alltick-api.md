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
  - sandbox
  trial: false
  try_now: true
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
- description: Token-authenticated WebSocket streaming API for real-time market data. Two endpoints — wss://quote.alltick.co/quote-stock-b-ws-api for equities and wss://quote.alltick.co/quote-b-ws-api for forex, cry
  name: AllTick WebSocket Streaming API
  slug: alltick-websocket-streaming-api
- baseURL: https://quote.alltick.co
  baseurl_source: declared
  description: The Quote B Api API from AllTick API — 4 operation(s) for quote b api.
  name: AllTick API Quote B API
  phrasing_intents:
  - id: getForexKline
    intent: Get historical K-line data for forex and crypto
    question: How do I get 1-minute candlesticks for Bitcoin over the last month?
  - id: postForexBatchKline
    intent: Get the latest 2 K-lines for several products
    question: Can I get the latest two candles for BTC/USD and ETH/USD in one request?
  - id: getForexDepthTick
    intent: Get the latest order book for forex and crypto
    question: What is the best bid and ask for a currency pair right now?
  - id: getForexTradeTick
    intent: Get the latest trade price for forex and crypto
    question: What was the most recent trade price for a currency pair?
  phrasing_ops: 4
  slug: alltick-api-quote-b-api-api
- baseURL: https://quote.alltick.co
  baseurl_source: declared
  description: The Quote Stock B Api API from AllTick API — 5 operation(s) for quote stock b api.
  name: AllTick API Quote Stock B API
  phrasing_intents:
  - id: getStockKline
    intent: Get historical candlestick data for stocks
    question: How do I pull OHLCV candlestick data for a stock over a time range?
  - id: postStockBatchKline
    intent: Get the latest two K-lines for several stocks
    question: Can I get the latest two candlesticks for a list of stock products in one request?
  - id: getStockDepthTick
    intent: Get the latest order book depth for stocks
    question: What are the best bid and ask prices for a stock right now?
  - id: getStockTradeTick
    intent: Get the latest trade price for stocks
    question: What is the most recent traded price for a stock?
  - id: getStockStaticInfo
    intent: Get basic info for stock products
    question: What is the full name and current price of a stock?
  phrasing_ops: 5
  slug: alltick-api-quote-stock-b-api-api
- baseURL: https://quote.alltick.co
  baseurl_source: declared
  description: The Suspension API from AllTick API — 3 operation(s) for suspension.
  name: AllTick API Suspension API
  phrasing_intents:
  - id: getSseSuspension
    intent: Get Shanghai Stock Exchange suspensions
    question: Which stocks are suspended or resumed on the Shanghai Stock Exchange?
  - id: getNyseSuspension
    intent: Get New York Stock Exchange suspensions
    question: What stocks are suspended on the New York Stock Exchange?
  - id: getNasdaqSuspension
    intent: Get NASDAQ suspension data
    question: Which NASDAQ stocks are suspended?
  phrasing_ops: 3
  slug: alltick-api-suspension-api
artifact_total: 15
asyncapis:
- description: ''
  name: Alltick Api Event Surface
  slug: alltick-api-event-surface
common:
- group: company
  title: ''
  type: Website
  url: https://www.alltick.co/
- group: other
  href: https://artifacts.apis.io/alltick-api/overlays/alltick-api-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/alltick-api-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/alltick-api/security/alltick-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alltick-api-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apis.alltick.co/en
- group: docs
  title: ''
  type: Documentation
  url: https://en.apis.alltick.co/
- group: docs
  title: ''
  type: APIReference
  url: https://apis.alltick.co/en/api-reference/stock/kline
- group: start
  title: ''
  type: GettingStarted
  url: https://en.apis.alltick.co/integration-process/process-description
- group: operate
  title: ''
  type: Support
  url: https://alltick.co/#contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://alltick.co/faqs
- group: company
  title: ''
  type: Blog
  url: https://blog.alltick.co/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.alltick.co/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/alltick
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/alltick/alltick-realtime-forex-crypto-stock-tick-finance-websocket-api
- group: commercial
  title: ''
  type: Pricing
  url: https://alltick.co/pricing
- group: start
  title: ''
  type: SignUp
  url: https://alltick.co/register
- group: start
  title: ''
  type: Login
  url: https://alltick.co/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alltick.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alltick.co/policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.alltick.co/
- group: commercial
  href: https://artifacts.apis.io/alltick-api/plans/alltick-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alltick-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/alltick-api/rate-limits/alltick-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alltick-api-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/alltick-api/authentication/alltick-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alltick-api-authentication.yml
- group: design
  href: https://artifacts.apis.io/alltick-api/errors/alltick-api-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/alltick-api-error-codes.yml
- group: design
  href: https://artifacts.apis.io/alltick-api/conventions/alltick-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alltick-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/alltick-api/lifecycle/alltick-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alltick-api-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/alltick-api/conformance/alltick-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alltick-api-conformance.yml
- group: start
  href: https://artifacts.apis.io/alltick-api/sandbox/alltick-api-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/alltick-api-sandbox.yml
- group: build
  href: https://artifacts.apis.io/alltick-api/packages/alltick-api-packages.yml
  title: ''
  type: Packages
  url: packages/alltick-api-packages.yml
- group: agent
  href: https://artifacts.apis.io/alltick-api/mcp/alltick-api-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/alltick-api-mcp.yml
- group: agent
  href: https://artifacts.apis.io/alltick-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/alltick-api/llms/alltick-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alltick-api-llms.txt
- group: commercial
  href: https://artifacts.apis.io/alltick-api/terms/alltick-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alltick-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alltick-api/privacy/alltick-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alltick-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alltick-api/eligibility/alltick-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alltick-api-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/alltick-api/data-license/alltick-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alltick-api-data-license.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://alltick.co/changelog
created: '2026-08-18'
description: AllTick (AllTick PTE. LTD., Singapore) sells real-time and historical financial market tick data through a token-authenticated HTTPS query API and two WebSocket streams, covering forex, Hong Kong / US / A-share equities, indices, precious metals, crude oil and cryptocurrencies across roughly 100,000 symbols. The HTTP surface returns candlesticks (1-minute through monthly, with ex-rights and forward-adjusted variants), latest trade ticks, order-book depth, equity reference data and SSE/NYSE/NASDAQ trading-halt listings; the WebSocket surface pushes tick-by-tick trades and order-book updates. Sold self-serve in USDT on a per-symbol-basket or whole-market basis, with a permanent free tier limited to ten demo symbols. Built for exchanges, brokers, quantitative teams, trading platforms and fintech developers.
finops:
- has_sources: true
  method: derived
  name: AllTick API Finops
  primary_unit: ''
  service_category: ''
  slug: alltick-api-finops
  template: true
image: https://alltick.co/images/logo.png
layout: provider
modified: '2026-08-18'
name: AllTick API
nav: Providers
network: true
overview: 'AllTick API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Quote B API, Quote Stock B API, Suspension API, and 1 more. Tagged areas include Financial market data, Real-Time Data, Stock Market Data, Forex Data, and Cryptocurrency Data.


  The AllTick API catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  AllTick API''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 29 more developer resources.'
plans:
- name: AllTick API Plans Pricing
  plan_count: 7
  slug: alltick-api-plans-pricing
- name: AllTick API Price Estimates
  plan_count: 0
  slug: alltick-api-price-estimates
random_paper: 19
rate_limits:
- limit_count: 13
  name: AllTick API Rate Limits
  slug: alltick-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: AllTick API API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: alltick-api-rules
score:
  band: strong
  composite: 56.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.35
  coverage:
    artifact_dirs: 36
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 55.2
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 59.5
  previous_composite: 56.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/alltick-api/alltick-api-2026-09-02T144121.png
security:
- kind: authentication
  name: AllTick API Authentication
  slug: alltick-api-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AllTick API Domain Security
  slug: alltick-api-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: alltick-api-check-trading-halts
  slug: alltick-api-check-trading-halts
  url: https://artifacts.apis.io/alltick-api/skills/alltick-api-check-trading-halts.md
- name: alltick-api-quote-a-symbol
  slug: alltick-api-quote-a-symbol
  url: https://artifacts.apis.io/alltick-api/skills/alltick-api-quote-a-symbol.md
- name: alltick-api-stream-realtime-ticks
  slug: alltick-api-stream-realtime-ticks
  url: https://artifacts.apis.io/alltick-api/skills/alltick-api-stream-realtime-ticks.md
slug: alltick-api
tags:
- Financial market data
- Real-Time Data
- Stock Market Data
- Forex Data
- Cryptocurrency Data
- Commodities Data
- Tick Data
- WebSocket streaming
- Fintech
- Quantitative Trading
- Market Data API
- Trading Halts
website: https://www.alltick.co/
---
