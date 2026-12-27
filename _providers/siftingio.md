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
  band: agent-native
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
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SiftingIO Agentic Access
  operation_count: 37
  slug: siftingio-agentic-access
  summary_line: 37 operations
api_count: 2
apis:
- baseURL: wss://stream.sifting.io/ws/v1
  baseurl_source: declared
  description: WebSocket streaming API for live market data, described by an AsyncAPI 3.0 contract. Also offers a documented FIX API.
  name: SiftingIO Live Stream
  slug: siftingio-live-stream
- description: Two editions. A hosted SiftingIO connector, listed in the ChatGPT and Claude connector directories, signs in with OAuth (scope market-data:read) and exposes read-only tools (last trade, last quote, st
  name: SiftingIO MCP Server
  slug: siftingio-mcp-server
- baseURL: https://api.sifting.io
  baseurl_source: declared
  description: Live and historical commodity data (metals, energy, agriculture) - current prices plus OHLCV bars over REST, with live updates over the shared WebSocket stream.
  name: SiftingIO Commodities API
  phrasing_intents:
  - id: getCommodityBars
    intent: Get historical bars for a commodity
    question: Can I pull daily bars for gold or copper over a date range?
  phrasing_ops: 1
  slug: siftingio-commodities-api
- baseURL: https://api.sifting.io
  baseurl_source: declared
  description: Live currency and token conversion across forex and crypto.
  name: SiftingIO Convert API
  phrasing_intents:
  - id: convertAmount
    intent: Convert an amount between currencies or tokens
    question: How many US dollars is one Bitcoin worth right now?
  phrasing_ops: 1
  slug: siftingio-convert-api
- baseURL: https://api.sifting.io
  baseurl_source: declared
  description: Live and historical crypto data - aggregated prices, snapshots and OHLCV bars for USD-quoted pairs over REST, with live updates over the shared WebSocket stream.
  name: SiftingIO Crypto API
  phrasing_intents:
  - id: getCryptoBars
    intent: Get historical crypto OHLCV bars
    question: How do I get daily bars for BTCUSD?
  phrasing_ops: 1
  slug: siftingio-crypto-api
- baseURL: https://api.sifting.io
  baseurl_source: declared
  description: On-chain wallet portfolios and historical DEX bars.
  name: SiftingIO DEX API
  phrasing_intents:
  - id: getDexBars
    intent: Get historical DEX OHLCV bars
    question: Can I pull historical candlestick bars for a DEX token?
  - id: getWalletPortfolio
    intent: Get a DEX wallet's token portfolio
    question: What tokens does a DEX wallet hold?
  phrasing_ops: 2
  slug: siftingio-dex-api
- baseURL: https://api.sifting.io
  baseurl_source: declared
  description: 13F institutional holdings.
  name: SiftingIO Filers API
  phrasing_intents:
  - id: getFilerHoldings
    intent: Get 13F institutional holdings
    question: Which stocks does a given institutional filer hold, per its 13F?
  phrasing_ops: 1
  slug: siftingio-filers-api
- baseURL: https://api.sifting.io
  baseurl_source: declared
  description: Live and historical forex data - aggregated bid/ask quotes and OHLCV bars for major, minor and exotic pairs over REST, with live updates over the shared WebSocket stream.
  name: SiftingIO Forex API
  phrasing_intents:
  - id: getForexBars
    intent: Get historical forex bars
    question: Can I pull 1-minute forex candles for a pair?
  phrasing_ops: 1
  slug: siftingio-forex-api
- baseURL: https://api.sifting.io
  baseurl_source: declared
  description: Live market data read from the engine's latest snapshot.
  name: SiftingIO Live API
  phrasing_intents:
  - id: getLastTrade
    intent: Get the latest trade price for a symbol
    question: What was the most recent trade price for AAPL on Nasdaq?
  - id: getLastQuote
    intent: Get the top-of-book bid and ask for a symbol
    question: What are the best bid and ask for BTC/USD right now?
  - id: getLastClose
    intent: Get the previous close for a symbol
    question: What was the official close of Tesla stock yesterday?
  - id: getLastTVL
    intent: Get the latest DEX pool TVL
    question: What is the total value locked in a DEX pool right now?
  - id: getSnapshot
    intent: Get a full market snapshot for a venue
    question: Can I get a full market snapshot for Nasdaq with gzip?
  phrasing_ops: 5
  slug: siftingio-live-api
- baseURL: https://api.sifting.io
  baseurl_source: declared
  description: Market catalog, status, hours, and holiday calendars.
  name: SiftingIO Markets API
  phrasing_intents:
  - id: listMarkets
    intent: List markets
    question: Which markets can I get fundamentals for?
  - id: getAllMarketStatus
    intent: Get all market statuses
    question: Are all markets open right now?
  - id: getMarketStatus
    intent: Check a market's current status
    question: Is the NYSE open or closed right now?
  - id: getMarketHours
    intent: Get a market's trading hours
    question: When does the crypto market open each day?
  - id: getMarketCalendar
    intent: Get a market's holiday calendar
    question: When are the holidays for a market?
  phrasing_ops: 5
  slug: siftingio-markets-api
- baseURL: https://api.sifting.io
  baseurl_source: declared
  description: Technical-analysis signals (live and historical) across stocks, forex, crypto, and commodities.
  name: SiftingIO Signals API
  phrasing_intents:
  - id: getLiveSignal
    intent: Get the live technical signal for a symbol
    question: What is the current technical signal for a stock or crypto?
  - id: getSignalHistory
    intent: Get the historical technical signal series
    question: How has the technical signal for a symbol changed over time?
  phrasing_ops: 2
  slug: siftingio-signals-api
- baseURL: https://api.sifting.io
  baseurl_source: declared
  description: Live and historical US equity data - quotes, OHLCV bars and SEC fundamentals (filings, XBRL financials, insiders, holdings) for US-listed stocks, ETFs and ADRs, over REST and the shared WebSocket stre
  name: SiftingIO Stocks API
  phrasing_intents:
  - id: searchStocks
    intent: Search stocks by ticker, name or CIK
    question: How do I find a company's ticker or CIK by searching its name?
  - id: getScreener
    intent: Compare one XBRL concept across many companies
    question: Can I compare a financial concept like net income across all companies in a sector?
  - id: getCompanyProfile
    intent: Get a company's profile
    question: What is the business description and key executives of a company?
  - id: listFilings
    intent: List a company's SEC filings
    question: What SEC filings has a company filed, and when?
  - id: getFiling
    intent: Get one SEC filing
    question: How do I fetch the full text of a specific SEC filing by accession number?
  - id: getFilingSections
    intent: List all sections of a filing
    question: Which sections does a company's 10-K filing include?
  - id: getFilingSection
    intent: Get one section of a filing
    question: How do I read just the risk factors section of a 10-K?
  - id: getRiskFactorsDiff
    intent: Compare a company's risk factors year over year
    question: How do I see what a company changed in its risk factors from one year to the next?
  phrasing_ops: 17
  slug: siftingio-stocks-api
- baseURL: https://api.sifting.io
  baseurl_source: declared
  description: Instrument catalog, search and reference metadata across asset classes.
  name: SiftingIO Symbols API
  slug: siftingio-symbols-api
- baseURL: https://api.sifting.io
  baseurl_source: declared
  description: US macro economic events.
  name: SiftingIO Economic Calendar API
  phrasing_intents:
  - id: getEconomicCalendar
    intent: Get the US economic calendar
    question: What US economic events are scheduled for next week?
  phrasing_ops: 1
  slug: siftingio-economic-calendar-api
artifact_total: 54
asyncapis:
- description: WebSocket API for live market data. Connect to `wss://stream.sifting.io/ws/v1`. Authenticate with the `key` query parameter or send {"op":"auth","key":"sft_..."} as your first message within the defau
  name: SiftingIO Live Stream
  slug: siftingio-asyncapi
common:
- group: commercial
  href: https://artifacts.apis.io/siftingio/finops/siftingio-finops.yml
  title: ''
  type: FinOps
  url: finops/siftingio-finops.yml
- group: design
  href: https://artifacts.apis.io/siftingio/rules/siftingio-rules.yml
  title: ''
  type: Spectral
  url: rules/siftingio-rules.yml
- group: design
  href: https://artifacts.apis.io/siftingio/json-ld/siftingio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/siftingio-context.jsonld
- group: design
  href: https://artifacts.apis.io/siftingio/vocabulary/siftingio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/siftingio-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/siftingio/hosts/siftingio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/siftingio-hosts.yml
- group: build
  href: https://artifacts.apis.io/siftingio/integrations/siftingio-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/siftingio-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/siftingio/vendors/siftingio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/siftingio-vendors.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://sifting.io/blog/feed.xml
- group: commercial
  title: MIT
  type: License
  url: https://github.com/SiftingIO/siftingio-mcp/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/siftingio/agentic-access/siftingio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/siftingio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/siftingio/security/siftingio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/siftingio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/siftingio/authentication/siftingio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/siftingio-authentication.yml
- group: build
  href: https://artifacts.apis.io/siftingio/packages/siftingio-packages.yml
  title: ''
  type: Packages
  url: packages/siftingio-packages.yml
- group: build
  href: https://artifacts.apis.io/siftingio/packages/siftingio-packages.yml
  title: ''
  type: SDKs
  url: packages/siftingio-packages.yml
- group: build
  title: SDKs & libraries
  type: SDKs
  url: https://sifting.io/sdks
- group: agent
  href: https://artifacts.apis.io/siftingio/llms/siftingio-llms.txt
  title: llms.txt (verbatim)
  type: LLMsTxt
  url: llms/siftingio-llms.txt
- group: agent
  href: https://artifacts.apis.io/siftingio/mcp/siftingio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/siftingio-mcp.yml
- group: build
  href: https://artifacts.apis.io/siftingio/mcp/siftingio-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/siftingio-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/siftingio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/siftingio/conventions/siftingio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/siftingio-conventions.yml
- group: design
  href: https://artifacts.apis.io/siftingio/errors/siftingio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/siftingio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/siftingio/conformance/siftingio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/siftingio-conformance.yml
- group: design
  href: https://artifacts.apis.io/siftingio/data-model/siftingio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/siftingio-data-model.yml
- group: design
  href: https://artifacts.apis.io/siftingio/lifecycle/siftingio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/siftingio-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://siftingio.instatus.com/
- group: operate
  title: Versioning & deprecation policy
  type: Deprecation
  url: https://sifting.io/docs/quickstart
- group: operate
  href: https://artifacts.apis.io/siftingio/changelog/siftingio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/siftingio-changelog.yml
- group: operate
  title: Changelog
  type: ChangeLog
  url: https://sifting.io/changelog
- group: commercial
  href: https://artifacts.apis.io/siftingio/plans/siftingio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/siftingio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/siftingio/rate-limits/siftingio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/siftingio-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/siftingio/sandbox/siftingio-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/siftingio-sandbox.yml
- group: design
  href: https://artifacts.apis.io/siftingio/components/siftingio-components.yml
  title: ''
  type: Components
  url: components/siftingio-components.yml
- group: other
  href: https://artifacts.apis.io/siftingio/overlays/siftingio-commodities-overlay.yaml
  title: Commodities API enhancements
  type: Overlay
  url: overlays/siftingio-commodities-overlay.yaml
- group: other
  href: https://artifacts.apis.io/siftingio/overlays/siftingio-convert-overlay.yaml
  title: Convert API enhancements
  type: Overlay
  url: overlays/siftingio-convert-overlay.yaml
- group: other
  href: https://artifacts.apis.io/siftingio/overlays/siftingio-crypto-overlay.yaml
  title: Crypto API enhancements
  type: Overlay
  url: overlays/siftingio-crypto-overlay.yaml
- group: other
  href: https://artifacts.apis.io/siftingio/overlays/siftingio-dex-overlay.yaml
  title: DEX API enhancements
  type: Overlay
  url: overlays/siftingio-dex-overlay.yaml
- group: other
  href: https://artifacts.apis.io/siftingio/overlays/siftingio-economiccalendar-overlay.yaml
  title: Economic Calendar API enhancements
  type: Overlay
  url: overlays/siftingio-economiccalendar-overlay.yaml
- group: other
  href: https://artifacts.apis.io/siftingio/overlays/siftingio-filers-overlay.yaml
  title: Filers API enhancements
  type: Overlay
  url: overlays/siftingio-filers-overlay.yaml
- group: other
  href: https://artifacts.apis.io/siftingio/overlays/siftingio-forex-overlay.yaml
  title: Forex API enhancements
  type: Overlay
  url: overlays/siftingio-forex-overlay.yaml
- group: other
  href: https://artifacts.apis.io/siftingio/overlays/siftingio-live-overlay.yaml
  title: Live API enhancements
  type: Overlay
  url: overlays/siftingio-live-overlay.yaml
- group: other
  href: https://artifacts.apis.io/siftingio/overlays/siftingio-markets-overlay.yaml
  title: Markets API enhancements
  type: Overlay
  url: overlays/siftingio-markets-overlay.yaml
- group: other
  href: https://artifacts.apis.io/siftingio/overlays/siftingio-signals-overlay.yaml
  title: Signals API enhancements
  type: Overlay
  url: overlays/siftingio-signals-overlay.yaml
- group: other
  href: https://artifacts.apis.io/siftingio/overlays/siftingio-stocks-overlay.yaml
  title: Stocks API enhancements
  type: Overlay
  url: overlays/siftingio-stocks-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://sifting.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sifting.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://sifting.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://sifting.io/docs
- group: start
  title: Quickstart
  type: GettingStarted
  url: https://sifting.io/docs/quickstart
- group: docs
  title: OpenAPI 3.1 (provider-hosted, canonical)
  type: OpenAPI
  url: https://sifting.io/openapi.yaml
- group: docs
  title: AsyncAPI 3.0 (provider-hosted, canonical)
  type: AsyncAPI
  url: https://sifting.io/asyncapi.yaml
- group: build
  title: Official Postman collection
  type: Postman
  url: https://www.postman.com/siftingio/siftingio-market-data-api
- group: operate
  title: ''
  type: Support
  url: https://sifting.io/contact
- group: operate
  title: Slack community
  type: Community
  url: https://sifting.io/community/slack
- group: company
  title: ''
  type: Blog
  url: https://sifting.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SiftingIO
- group: commercial
  title: ''
  type: Pricing
  url: https://sifting.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://sifting.io/register
- group: start
  title: ''
  type: Login
  url: https://sifting.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sifting.io/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sifting.io/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/siftingio/terms/siftingio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/siftingio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/siftingio/privacy/siftingio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/siftingio-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/siftingio/deprecation/siftingio-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/siftingio-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/siftingio/eligibility/siftingio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/siftingio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/siftingio/ai-preferences/siftingio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/siftingio-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/siftingio/data-license/siftingio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/siftingio-data-license.yml
created: '2026-08-17'
description: Cross-asset market data APIs covering US equities, forex, cryptocurrency, DeFi/on-chain, commodities, and SEC/EDGAR fundamentals, aggregated across venues and normalized into one JSON schema so every asset class shares the same fields, auth model and integration flow. Delivered over REST (37 operations under a public OpenAPI 3.1 contract), a WebSocket stream described by a public AsyncAPI 3.0 contract, and a documented FIX 4.4 market-data feed. Fundamentals cover filings, filing-text extraction and risk-factor diffs, XBRL financials, ratios, insiders, ownership and 13F holdings; reference data covers market status, hours and holiday calendars; derived data covers technical signals and on-chain TVL. Official Go, Python and JavaScript SDKs, a hosted OAuth MCP connector for ChatGPT and Claude (read-only tools, market-data:read) beside an open-source locally-run MCP server, and a provider-published agent ruleset. Operated by SaltingIO LLC, a Wyoming company; explicitly not a broker,
  exchange or trading venue.
finops:
- has_sources: true
  method: derived
  name: SiftingIO Finops
  primary_unit: market
  service_category: ''
  slug: siftingio-finops
  template: false
image: https://sifting.io/logo.svg
json_schemas:
- name: BarsResponse
  property_count: 2
  slug: siftingio-bars-response
- name: CompanyProfile
  property_count: 9
  slug: siftingio-company-profile
- name: ConvertResult
  property_count: 6
  slug: siftingio-convert-result
- name: EconomicCalendarResponse
  property_count: 3
  slug: siftingio-economic-calendar-response
- name: FilingSectionDetail
  property_count: 7
  slug: siftingio-filing-section-detail
- name: FilingSections
  property_count: 6
  slug: siftingio-filing-sections
- name: FinancialConcept
  property_count: 7
  slug: siftingio-financial-concept
- name: Holdings
  property_count: 8
  slug: siftingio-holdings
- name: LastClose
  property_count: 4
  slug: siftingio-last-close
- name: LastQuote
  property_count: 5
  slug: siftingio-last-quote
- name: LastTrade
  property_count: 4
  slug: siftingio-last-trade
- name: LastTVL
  property_count: 8
  slug: siftingio-last-tvl
- name: LiveSignalResponse
  property_count: 2
  slug: siftingio-live-signal-response
- name: MarketCalendarResponse
  property_count: 2
  slug: siftingio-market-calendar-response
- name: MarketHoursResponse
  property_count: 2
  slug: siftingio-market-hours-response
- name: MarketStatusResponse
  property_count: 2
  slug: siftingio-market-status-response
- name: MarketsListResponse
  property_count: 2
  slug: siftingio-markets-list-response
- name: MarketsStatusAllResponse
  property_count: 2
  slug: siftingio-markets-status-all-response
- name: RiskFactorsDiff
  property_count: 5
  slug: siftingio-risk-factors-diff
- name: ScreenerResult
  property_count: 7
  slug: siftingio-screener-result
- name: SignalHistoryResponse
  property_count: 2
  slug: siftingio-signal-history-response
- name: SnapshotResponse
  property_count: 2
  slug: siftingio-snapshot-response
- name: WalletPortfolio
  property_count: 5
  slug: siftingio-wallet-portfolio
jsonld:
- class_count: 82
  name: Siftingio Context
  property_count: 197
  slug: siftingio-context
layout: provider
mcp_servers:
- description: 'SiftingIO market data: live crypto/forex/metals prices, OHLCV bars, SEC fundamentals, 13F data. Returns the same normalized shapes as the REST API, with structuredContent alongside the text on the sna'
  name: SiftingIO MCP Server
  slug: io-sifting-mcp
- description: ''
  name: SiftingIO MCP Server
  slug: mcp
modified: '2026-12-06'
name: SiftingIO
nav: Providers
network: true
overview: 'SiftingIO publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Live Stream, Commodities API, Convert API, and 11 more. Tagged areas include Financial market data, Stocks/equities, Foreign Exchange, Cryptocurrency, and DeFi/on-chain.


  The SiftingIO catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SiftingIO''s developer surface includes authentication, changelog, sandbox, documentation, API reference, getting-started guide, support, and 59 more developer resources.'
plans:
- name: SiftingIO Plans Pricing
  plan_count: 12
  slug: siftingio-plans-pricing
- name: SiftingIO Price Estimates
  plan_count: 0
  slug: siftingio-price-estimates
random_paper: 12
rate_limits:
- limit_count: 9
  name: SiftingIO Rate Limits
  slug: siftingio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: SiftingIO API Rules
  rule_count: 63
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 8
  slug: siftingio-rules
score:
  band: exemplar
  composite: 69.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.6
      score: 24.0
      weight: 0.15
    base: 69.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.58
  coverage:
    artifact_dirs: 47
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 76.0
    developer_ergonomics: 80.7
    discoverability: 63.3
    operational_transparency: 64.3
  previous_composite: 69.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: unknown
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
screenshot: https://apis.io/screenshots/siftingio/siftingio-2026-09-02T155422.png
security:
- kind: authentication
  name: SiftingIO Authentication
  slug: siftingio-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: SiftingIO Domain Security
  slug: siftingio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: siftingio-agents
  slug: siftingio-agents
  url: https://artifacts.apis.io/siftingio/skills/siftingio-agents.md
- name: research-a-us-company-s-fundamentals-from-sec-filings
  slug: siftingio-company-fundamentals-research
  url: https://artifacts.apis.io/siftingio/skills/siftingio-company-fundamentals-research.md
- name: pull-live-prices-and-historical-ohlcv-bars-across-asset-classes
  slug: siftingio-cross-asset-prices-and-bars
  url: https://artifacts.apis.io/siftingio/skills/siftingio-cross-asset-prices-and-bars.md
- name: check-whether-a-market-is-open-and-read-its-calendar
  slug: siftingio-market-hours-and-calendars
  url: https://artifacts.apis.io/siftingio/skills/siftingio-market-hours-and-calendars.md
- name: read-technical-signals-and-on-chain-positions
  slug: siftingio-technical-signals-and-onchain
  url: https://artifacts.apis.io/siftingio/skills/siftingio-technical-signals-and-onchain.md
slug: siftingio
tags:
- Financial market data
- Stocks/equities
- Foreign Exchange
- Cryptocurrency
- DeFi/on-chain
- Commodities
- SEC Filings
- XBRL
- Fundamentals
- Fintech
- Quant/trading infrastructure
- Real-Time Streaming
- WebSocket
- FIX
- Financial Data
- Market Data
- Stocks
- DeFi
- Real-Time
- REST API
- MCP Server
- Agent-Native
website: https://sifting.io
---
