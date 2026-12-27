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
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Market Data Agentic Access
  operation_count: 29
  slug: marketdata-app-agentic-access
  summary_line: 29 operations
api_count: 2
apis:
- baseURL: https://api.marketdata.app/v1
  baseurl_source: declared
  description: Real-time and historical index candles and quotes.
  name: Market Data Indices API
  phrasing_intents:
  - id: getIndexCandles
    intent: Get OHLC candles for an index
    question: Can I get daily candles for the VIX over a date range?
  - id: getIndexQuote
    intent: Get a quote for an index
    question: What is the current value and change for the VIX?
  phrasing_ops: 2
  slug: marketdata-app-indices-api
- baseURL: https://api.marketdata.app/v1/markets
  baseurl_source: declared
  description: Reference and status data about the markets covered by Market Data.
  name: Market Data Markets API
  phrasing_intents:
  - id: v1_markets_status_retrieve
    intent: Get market status for a date or range
    question: Is the US stock market open on a given trading day?
  - id: getMarketStatus
    intent: Check whether a market is open or closed
    question: Is the market open today?
  phrasing_ops: 2
  slug: marketdata-app-markets-api
- baseURL: https://api.marketdata.app/v1/options
  baseurl_source: declared
  description: Options chains, per-contract quotes, expirations, strikes, and OCC symbol lookup.
  name: Market Data Options API
  phrasing_intents:
  - id: v1_options_chain_retrieve
    intent: Get an options chain for a stock
    question: What calls and puts are trading on Tesla right now?
  - id: v1_options_expirations_retrieve
    intent: List options expiration dates
    question: When do the options on Apple expire?
  - id: v1_options_lookup_retrieve
    intent: Convert a human option description to an OCC symbol
    question: How do I turn "AAPL 7/26/23 $200 Call" into an OCC option symbol?
  - id: v1_options_quotes_retrieve
    intent: Get quotes for an option contract
    question: What are the bid, ask and last prices for an option contract?
  - id: v1_options_strikes_retrieve
    intent: List option strikes for a stock
    question: What strike prices are available for options on a stock?
  - id: getOptionExpirations
    intent: List options expirations (legacy)
    question: What expirations does the options chain for a stock have?
  - id: getOptionLookup
    intent: Convert a human option description to an OCC symbol (legacy)
    question: How do I convert a human option description to an OCC symbol with the legacy endpoint?
  - id: getOptionStrikes
    intent: Get option strikes for an underlying
    question: What strike prices are available for an options chain?
  phrasing_ops: 10
  slug: marketdata-app-options-api
- baseURL: https://api.marketdata.app/v1/stocks
  baseurl_source: declared
  description: Real-time and historical stock candles, quotes, bulk data, prices, earnings, and news.
  name: Market Data Stocks API
  phrasing_intents:
  - id: v1_stocks_bulkcandles_retrieve
    intent: Get daily candle data for several stocks
    question: Can I pull daily candlesticks for many stocks from the v1 endpoint?
  - id: v1_stocks_bulkquotes_retrieve
    intent: Get real-time quotes for many stocks at once
    question: How do I get live quotes for a whole portfolio of stocks in one request?
  - id: v1_stocks_candles_retrieve
    intent: Get historical candles for one stock
    question: How do I get daily candles for a single stock over a date range?
  - id: v1_stocks_earnings_retrieve
    intent: Get a stock's earnings history or calendar
    question: How do I get a company's past earnings per share history?
  - id: v1_stocks_news_retrieve
    intent: Get news headlines for a stock
    question: How do I get the latest news headlines about a company?
  - id: stocks_prices
    intent: Get last prices for several stocks
    question: How do I get the most recent closing price for a list of stocks?
  - id: stocks_price_by_symbol
    intent: Get the last price for a stock
    question: What is the most recent price for a stock symbol?
  - id: stocks_quotes
    intent: Get last quotes for several stocks
    question: How do I get the latest bid, ask and volume for a portfolio of stocks?
  phrasing_ops: 15
  slug: marketdata-app-stocks-api
artifact_total: 30
collections:
- collection_type: postman
  name: Market Data Indices API
  slug: postman-marketdata-app-indices-api
- collection_type: postman
  name: Market Data Indices Markets API
  slug: postman-marketdata-app-markets-api
- collection_type: postman
  name: Market Data Indices Options API
  slug: postman-marketdata-app-options-api
- collection_type: postman
  name: Market Data Indices Stocks API
  slug: postman-marketdata-app-stocks-api
- collection_type: open
  name: Market Data Indices API
  slug: open-marketdata-app-indices-api
- collection_type: open
  name: Market Data Indices Markets API
  slug: open-marketdata-app-markets-api
- collection_type: open
  name: Market Data Indices Options API
  slug: open-marketdata-app-options-api
- collection_type: open
  name: Market Data Indices Stocks API
  slug: open-marketdata-app-stocks-api
- collection_type: open
  name: Market Data API
  slug: open-marketdata-app
common:
- group: design
  href: https://artifacts.apis.io/marketdata-app/rules/marketdata-app-rules.yml
  title: ''
  type: Spectral
  url: rules/marketdata-app-rules.yml
- group: design
  href: https://artifacts.apis.io/marketdata-app/json-ld/marketdata-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/marketdata-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/marketdata-app/vocabulary/marketdata-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/marketdata-app-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/marketdata-app/hosts/marketdata-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marketdata-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/marketdata-app/integrations/marketdata-app-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/marketdata-app-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/marketdata-app/vendors/marketdata-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marketdata-app-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.marketdata.app/news/
- group: company
  title: ''
  type: Blog
  url: https://www.marketdata.app/topics/blog/
- group: other
  href: https://artifacts.apis.io/marketdata-app/capabilities/marketdata-app-capability-edges.yml
  title: Market Data Business Capability Map
  type: CapabilityMap
  url: capabilities/marketdata-app-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/market-data/overview
- group: docs
  href: https://artifacts.apis.io/marketdata-app/openapi/_original/marketdata-app-openapi-original.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/marketdata-app-openapi-original.yml
- group: auth
  href: https://artifacts.apis.io/marketdata-app/security/marketdata-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marketdata-app-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/marketdata-app/agentic-access/marketdata-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/marketdata-app-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/marketdata-app/authentication/marketdata-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marketdata-app-authentication.yml
- group: build
  href: https://artifacts.apis.io/marketdata-app/packages/marketdata-app-packages.yml
  title: ''
  type: Packages
  url: packages/marketdata-app-packages.yml
- group: build
  href: https://artifacts.apis.io/marketdata-app/packages/marketdata-app-packages.yml
  title: ''
  type: SDKs
  url: packages/marketdata-app-packages.yml
- group: agent
  href: https://artifacts.apis.io/marketdata-app/well-known/marketdata-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marketdata-app-well-known.yml
- group: agent
  href: https://artifacts.apis.io/marketdata-app/mcp/marketdata-app-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/marketdata-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/marketdata-app/llms/marketdata-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marketdata-app-llms.txt
- group: design
  href: https://artifacts.apis.io/marketdata-app/conformance/marketdata-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marketdata-app-conformance.yml
- group: design
  href: https://artifacts.apis.io/marketdata-app/errors/marketdata-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/marketdata-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/marketdata-app/lifecycle/marketdata-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/marketdata-app-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.marketdata.app/
- group: operate
  href: https://artifacts.apis.io/marketdata-app/changelog/marketdata-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/marketdata-app-changelog.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://roadmap.marketdata.app/
- group: start
  href: https://artifacts.apis.io/marketdata-app/sandbox/marketdata-app-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/marketdata-app-sandbox.yml
- group: design
  href: https://artifacts.apis.io/marketdata-app/conventions/marketdata-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/marketdata-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/marketdata-app/components/marketdata-app-components.yml
  title: ''
  type: Components
  url: components/marketdata-app-components.yml
- group: design
  href: https://artifacts.apis.io/marketdata-app/data-model/marketdata-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/marketdata-app-data-model.yml
- group: agent
  href: https://artifacts.apis.io/marketdata-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: Postman
  url: https://app.getpostman.com/run-collection/27146376-b1331cd2-4749-4708-96fe-2f1708b02854?action=collection%2Ffork&source=rip_markdown&collection-url=entityId%3D27146376-b1331cd2-4749-4708-96fe-2f1708b02854%26entityType%3Dcollection%26workspaceId%3Dbd65af1d-3c36-4e62-ae64-f71008c154b4
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MarketDataApp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/marketdataapp
- group: company
  title: ''
  type: Website
  url: https://www.marketdata.app
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.marketdata.app/dashboard/
- group: docs
  title: ''
  type: Documentation
  url: https://www.marketdata.app/docs/api/
- group: docs
  title: ''
  type: APIReference
  url: https://www.marketdata.app/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.marketdata.app/docs/api/
- group: operate
  title: ''
  type: Support
  url: https://www.marketdata.app/helpdesk/
- group: start
  title: ''
  type: SignUp
  url: https://www.marketdata.app/signup/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.marketdata.app/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.marketdata.app/privacy/
- group: commercial
  href: https://artifacts.apis.io/marketdata-app/plans/marketdata-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marketdata-app-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/marketdata-app/rate-limits/marketdata-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/marketdata-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/marketdata-app/finops/marketdata-app-finops.yml
  title: ''
  type: FinOps
  url: finops/marketdata-app-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.marketdata.app/pricing/
- group: commercial
  href: https://artifacts.apis.io/marketdata-app/terms/marketdata-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/marketdata-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/marketdata-app/privacy/marketdata-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/marketdata-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/marketdata-app/eligibility/marketdata-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/marketdata-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/marketdata-app/ai-preferences/marketdata-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/marketdata-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/marketdata-app/data-license/marketdata-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/marketdata-app-data-license.yml
coverage:
  checked: '2026-12-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.marketdata.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-11'
description: Market Data (marketdata.app) is a financial market data provider offering a REST API for real-time and historical U.S. stock, options, and index data. The API (base https://api.marketdata.app/v1, Bearer-token authenticated) covers stock candles and quotes - single and bulk - plus earnings and news; full options chains with per-contract quotes, expirations, strikes, and OCC symbol lookup; index candles and quotes; and market open/closed status. Responses are JSON or CSV and are billed on a daily API-credit model, where multi-symbol responses (bulk quotes, options chains) consume one credit per symbol. A 30-day trial, a Free Forever tier, and paid Starter, Trader, and Prime plans are available. Note that the API may return HTTP 203 from its caching tier and clients must treat it as success.
finops:
- has_sources: true
  method: derived
  name: Market Data Finops
  primary_unit: subscription
  service_category: ''
  slug: marketdata-app-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/marketdata-app.png
json_schemas:
- name: CandlesResponse
  property_count: 7
  slug: marketdata-app-candles-response
- name: GenericResponse
  property_count: 1
  slug: marketdata-app-generic-response
- name: MarketStatusResponse
  property_count: 3
  slug: marketdata-app-market-status-response
- name: OptionQuoteResponse
  property_count: 12
  slug: marketdata-app-option-quote-response
- name: QuoteResponse
  property_count: 7
  slug: marketdata-app-quote-response
jsonld:
- class_count: 6
  name: Marketdata App Context
  property_count: 24
  slug: marketdata-app-context
layout: provider
modified: '2026-09-16'
name: Market Data
nav: Providers
network: true
overview: 'Market Data publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Indices API, Markets API, Options API, and 1 more. Tagged areas include Market Data, Financial Data, Stocks, Options, and Indices.


  The Market Data catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Market Data''s developer surface includes engineering blog, authentication, changelog, sandbox, documentation, API reference, getting-started guide, and 44 more developer resources.'
plans:
- name: Market Data Plans Pricing
  plan_count: 2
  slug: marketdata-app-plans-pricing
- name: Market Data Price Estimates
  plan_count: 0
  slug: marketdata-app-price-estimates
random_paper: 20
rate_limits:
- limit_count: 7
  name: Market Data Rate Limits
  slug: marketdata-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Market Data API Rules
  rule_count: 54
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 6
  slug: marketdata-app-rules
score:
  band: strong
  composite: 63.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.6
      score: 24.0
      weight: 0.15
    base: 62.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.27
  coverage:
    artifact_dirs: 47
    catalog_earned: 76.8
    catalog_earned_first_party: 8.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 66.4
    developer_ergonomics: 76.2
    discoverability: 75.0
    operational_transparency: 45.2
  previous_composite: 63.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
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
screenshot: https://apis.io/screenshots/marketdata-app/marketdata-app-2026-07-22T202452.png
security:
- kind: authentication
  name: Market Data Authentication
  slug: marketdata-app-authentication
  summary_line: http/apiKey · 2 schemes
- kind: domain-security
  name: Market Data Domain Security
  slug: marketdata-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: check-market-status-before-trading-hours-logic
  slug: marketdata-app-market-status-check
  url: https://artifacts.apis.io/marketdata-app/skills/marketdata-app-market-status-check.md
- name: analyze-an-options-chain-without-exhausting-credits
  slug: marketdata-app-options-chain-analysis
  url: https://artifacts.apis.io/marketdata-app/skills/marketdata-app-options-chain-analysis.md
- name: fetch-stock-quotes-and-historical-candles
  slug: marketdata-app-stock-quotes-and-candles
  url: https://artifacts.apis.io/marketdata-app/skills/marketdata-app-stock-quotes-and-candles.md
slug: marketdata-app
tags:
- Market Data
- Financial Data
- Stocks
- Options
- Indices
- Real-Time Data
- Historical Data
- Quotes
website: https://www.marketdata.app
---
