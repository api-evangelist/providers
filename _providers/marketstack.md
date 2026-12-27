---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: true
  source:
  - https://marketstack.com/pricing
  - https://marketstack.com/signup/free
  trial: true
  try_now: false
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
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Marketstack Agentic Access
  operation_count: 45
  slug: marketstack-agentic-access
  summary_line: 45 operations
api_count: 1
apis:
- baseURL: https://api.marketstack.com/v2
  baseurl_source: declared
  description: The Bonds API from Marketstack — 2 operation(s) for bonds.
  name: Marketstack Bonds API
  phrasing_intents:
  - id: getBondlist
    intent: List supported countries for bonds
    question: Which countries have government bond data available?
  - id: getBond
    intent: Get government bond data for a country
    question: What are the ten-year government bond yields for a country?
  phrasing_ops: 2
  slug: marketstack-bonds-api
- baseURL: https://api.marketstack.com/v2
  baseurl_source: declared
  description: The Commodities API from Marketstack — 2 operation(s) for commodities.
  name: Marketstack Commodities API
  phrasing_intents:
  - id: getCommodities
    intent: Get live prices for a commodity
    question: What is the current price of gold or silver?
  - id: getCommoditieshistory
    intent: Get historical prices for a commodity
    question: What did oil cost a year ago?
  phrasing_ops: 2
  slug: marketstack-commodities-api
- baseURL: https://api.marketstack.com/v2
  baseurl_source: declared
  description: The Company Ratings API from Marketstack — 1 operation(s) for company ratings.
  name: Marketstack Company Ratings API
  phrasing_intents:
  - id: getCompanyratings
    intent: Get analyst ratings for a stock
    question: What is the latest analyst rating for Apple?
  phrasing_ops: 1
  slug: marketstack-company-ratings-api
- baseURL: https://api.marketstack.com/v2
  baseurl_source: declared
  description: The Currencies API from Marketstack — 1 operation(s) for currencies.
  name: Marketstack Currencies API
  phrasing_intents:
  - id: getCurrencies
    intent: List supported currencies
    question: Which currencies does Marketstack support?
  phrasing_ops: 1
  slug: marketstack-currencies-api
- baseURL: https://api.marketstack.com/v2
  baseurl_source: declared
  description: The Dividends API from Marketstack — 1 operation(s) for dividends.
  name: Marketstack Dividends API
  phrasing_intents:
  - id: getDividends
    intent: Get dividend history for a stock
    question: What dividends has Apple paid over the last year?
  phrasing_ops: 1
  slug: marketstack-dividends-api
- baseURL: https://api.marketstack.com/v2
  baseurl_source: declared
  description: The EDGAR API from Marketstack — 6 operation(s) for edgar.
  name: Marketstack EDGAR API
  phrasing_intents:
  - id: getCikCode
    intent: Find a company's CIK code by name
    question: What is the CIK code for a company whose name I know?
  - id: getCompanyName
    intent: Look up a company name from its CIK code
    question: How do I get a company's name when I only have its CIK code?
  - id: getSubmissions
    intent: List a company's SEC filings
    question: What has a company filed with the SEC recently?
  - id: getCompanyFacts
    intent: Get a company's financial facts
    question: What financial facts are disclosed for a company?
  - id: getConceptAccountsPayable
    intent: Get accounts payable facts
    question: How much does a company owe in accounts payable?
  - id: getFramesAccountsPayableByUnit
    intent: Get accounts payable in a specific unit
    question: Can I see accounts payable in a particular currency?
  phrasing_ops: 6
  slug: marketstack-edgar-api
- baseURL: https://api.marketstack.com/v2
  baseurl_source: declared
  description: The End-of-day API from Marketstack — 3 operation(s) for end-of-day.
  name: Marketstack End Of Day API
  phrasing_intents:
  - id: getEod
    intent: Get end-of-day stock data for symbols
    question: Can I pull end-of-day stock prices for several tickers in one request?
  - id: getEodLatest
    intent: Get the most recent EOD data for symbols
    question: What was the most recent close for a stock today?
  - id: getEodByDate
    intent: Get end-of-day stock prices for a date
    question: How do I get end-of-day prices for AAPL and MSFT on a given day?
  phrasing_ops: 3
  slug: marketstack-end-of-day-api
- baseURL: https://api.marketstack.com/v2
  baseurl_source: declared
  description: The Exchanges API from Marketstack — 9 operation(s) for exchanges.
  name: Marketstack Exchanges API
  phrasing_intents:
  - id: getExchanges
    intent: List stock exchanges
    question: Which stock exchanges are supported by Marketstack?
  - id: getExchangesByMic
    intent: Get one stock exchange by MIC
    question: What details are available for a single exchange?
  - id: getExchangesByMicTickers
    intent: List tickers on an exchange
    question: Which stocks trade on a given exchange?
  - id: getExchangesByMicEod
    intent: Get end-of-day data for an exchange
    question: What were the closing prices for stocks on an exchange?
  - id: getExchangesByMicEodLatest
    intent: Get latest EOD data for an exchange
    question: What were the most recent closing prices for stocks on an exchange?
  - id: getExchangesByMicEodByDate
    intent: Get an exchange's end-of-day data for a past date
    question: What did stocks close at on a particular exchange on one specific past day?
  - id: getExchangesByMicIntraday
    intent: Get intraday data for an exchange
    question: What were the intraday price movements for stocks on an exchange?
  - id: getExchangesByMicIntradayLatest
    intent: Get intraday data for an exchange for the latest day
    question: What are the latest intraday price bars for an exchange?
  phrasing_ops: 9
  slug: marketstack-exchanges-api
- baseURL: https://api.marketstack.com/v2
  baseurl_source: declared
  description: The Indexes API from Marketstack — 2 operation(s) for indexes.
  name: Marketstack Indexes API
  phrasing_intents:
  - id: getIndexlist
    intent: List stock market indexes
    question: Which stock market indexes does Marketstack support?
  - id: getIndexinfo
    intent: Get information about a stock market index
    question: What are the details of a specific stock market index?
  phrasing_ops: 2
  slug: marketstack-indexes-api
- baseURL: https://api.marketstack.com/v2
  baseurl_source: declared
  description: The Intraday API from Marketstack — 3 operation(s) for intraday.
  name: Marketstack Intraday API
  phrasing_intents:
  - id: getIntraday
    intent: Get intraday bars for a date range
    question: Can I get minute-by-minute bars for a stock over a range of dates?
  - id: getIntradayLatest
    intent: Get the latest intraday bar for symbols
    question: What is the most recent intraday bar for a stock?
  - id: getIntradayByDate
    intent: Get intraday bars for a specific date
    question: Can I pull intraday bars for one exact date?
  phrasing_ops: 3
  slug: marketstack-intraday-api
- baseURL: https://api.marketstack.com/v2
  baseurl_source: declared
  description: The Splits API from Marketstack — 1 operation(s) for splits.
  name: Marketstack Splits API
  phrasing_intents:
  - id: getSplits
    intent: Get stock split factors for symbols
    question: What split factor has each of these stocks had?
  phrasing_ops: 1
  slug: marketstack-splits-api
- baseURL: https://api.marketstack.com/v2
  baseurl_source: declared
  description: The Stock Prices API from Marketstack — 1 operation(s) for stock prices.
  name: Marketstack Stock Prices API
  phrasing_intents:
  - id: getStockprice
    intent: Get a stock's real-time price
    question: What is the current price of a stock like Apple?
  phrasing_ops: 1
  slug: marketstack-stock-prices-api
- baseURL: https://api.marketstack.com/v2
  baseurl_source: declared
  description: The Tickers API from Marketstack — 10 operation(s) for tickers.
  name: Marketstack Tickers API
  phrasing_intents:
  - id: getTickersBySymbol
    intent: Get a stock ticker's full profile
    question: What company and exchange does a ticker symbol belong to?
  - id: getTickersBySymbolEod
    intent: Get end-of-day data for one stock
    question: What did a stock close at yesterday?
  - id: getTickersBySymbolSplits
    intent: Get a stock's split history
    question: Has a stock split before, and when?
  - id: getTickersBySymbolDividends
    intent: Get a stock's dividend history
    question: What dividends has a stock paid over time?
  - id: getTickersBySymbolIntraday
    intent: Get a stock's intraday data
    question: What were a stock's intraday prices today?
  - id: getTickersBySymbolEodByDate
    intent: Get a single day's EOD data for a stock
    question: What were a stock's OHLC and volume for a specific day?
  - id: getTickersBySymbolEodLatest
    intent: Get a stock's latest end-of-day data
    question: What was a stock's most recent close?
  - id: getTickersBySymbolIntradayLatest
    intent: Get a stock's latest intraday data
    question: What are a stock's latest intraday prices?
  phrasing_ops: 10
  slug: marketstack-tickers-api
- baseURL: https://api.marketstack.com/v2
  baseurl_source: declared
  description: The Timezones API from Marketstack — 1 operation(s) for timezones.
  name: Marketstack Timezones API
  phrasing_intents:
  - id: getTimezones
    intent: List supported timezones
    question: Which timezones does Marketstack support for stock market data?
  phrasing_ops: 1
  slug: marketstack-timezones-api
- baseURL: https://api.marketstack.com/v2
  baseurl_source: declared
  description: The ETFs API from Marketstack — 2 operation(s) for etfs.
  name: Marketstack ET Fs API
  phrasing_intents:
  - id: getEtflist
    intent: List supported ETF tickers
    question: Which ETFs does Marketstack support?
  - id: getEtfholdings
    intent: Get an ETF's holdings over a date range
    question: What stocks does an ETF hold?
  phrasing_ops: 2
  slug: marketstack-etfs-api
artifact_total: 60
collections:
- collection_type: open
  name: Marketstack API v2
  slug: open-marketstack-v2
common:
- group: agent
  href: https://artifacts.apis.io/marketstack/agentic-access/marketstack-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/marketstack-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/marketstack/finops/marketstack-finops.yml
  title: ''
  type: FinOps
  url: finops/marketstack-finops.yml
- group: commercial
  href: https://artifacts.apis.io/marketstack/plans/marketstack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marketstack-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/marketstack/rules/marketstack-rules.yml
  title: ''
  type: Spectral
  url: rules/marketstack-rules.yml
- group: design
  href: https://artifacts.apis.io/marketstack/json-ld/marketstack-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/marketstack-context.jsonld
- group: design
  href: https://artifacts.apis.io/marketstack/vocabulary/marketstack-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/marketstack-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/marketstack/mcp/marketstack-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/marketstack-mcp.yml
- group: other
  href: https://artifacts.apis.io/marketstack/hosts/marketstack-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marketstack-hosts.yml
- group: build
  href: https://artifacts.apis.io/marketstack/integrations/marketstack-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/marketstack-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/marketstack/vendors/marketstack-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marketstack-vendors.yml
- group: build
  href: https://artifacts.apis.io/marketstack/packages/marketstack-packages.yml
  title: ''
  type: SDKs
  url: packages/marketstack-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apilayer/
- group: company
  title: ''
  type: Website
  url: https://marketstack.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.apilayer.com/marketstack
- group: docs
  title: ''
  type: Documentation
  url: https://docs.apilayer.com/marketstack/docs/api-documentation
- group: docs
  title: ''
  type: APIReference
  url: https://marketstack.com/documentation_v2
- group: start
  title: ''
  type: GettingStarted
  url: https://marketstack.com/quickstart
- group: operate
  title: ''
  type: Support
  url: https://marketstack.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://marketstack.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://marketstack.com/signup/free
- group: start
  title: ''
  type: Login
  url: https://marketstack.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://marketstack.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marketstack.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.marketstack.com
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/apilayer
- group: company
  title: ''
  type: Blog
  url: https://blog.apilayer.com/feed/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: auth
  href: https://artifacts.apis.io/marketstack/security/marketstack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marketstack-domain-security.yml
- group: build
  href: https://artifacts.apis.io/marketstack/packages/marketstack-packages.yml
  title: ''
  type: Packages
  url: packages/marketstack-packages.yml
- group: agent
  href: https://artifacts.apis.io/marketstack/mcp/marketstack-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/marketstack-mcp.yml
- group: agent
  href: https://artifacts.apis.io/marketstack/llms/marketstack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marketstack-llms.txt
- group: other
  href: https://artifacts.apis.io/marketstack/overlays/marketstack-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/marketstack-v2-overlay.yaml
- group: design
  href: https://artifacts.apis.io/marketstack/conformance/marketstack-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marketstack-conformance.yml
- group: design
  href: https://artifacts.apis.io/marketstack/errors/marketstack-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/marketstack-problem-types.yml
- group: design
  href: https://artifacts.apis.io/marketstack/lifecycle/marketstack-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/marketstack-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/marketstack/authentication/marketstack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marketstack-authentication.yml
- group: design
  href: https://artifacts.apis.io/marketstack/conventions/marketstack-conventions.yml
  title: ''
  type: Conventions
  url: conventions/marketstack-conventions.yml
- group: design
  href: https://artifacts.apis.io/marketstack/data-model/marketstack-data-model.yml
  title: ''
  type: DataModel
  url: data-model/marketstack-data-model.yml
- group: operate
  href: https://artifacts.apis.io/marketstack/rate-limits/marketstack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/marketstack-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/marketstack/plans/marketstack-plans.yml
  title: ''
  type: Plans
  url: plans/marketstack-plans.yml
- group: agent
  href: https://artifacts.apis.io/marketstack/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/marketstack/privacy/marketstack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/marketstack-privacy-policy.yml
coverage:
  checked: '2026-12-10'
  detail: OpenAPI spec requires an access_key query parameter, returning 401 when missing.
  evidence:
  - status: 401
    url: https://api.marketstack.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-05-28'
description: Marketstack is a real-time, intraday, and historical stock market data API from APILayer, delivering JSON data for tickers across 70+ global stock exchanges. The REST API covers end-of-day and intraday prices, real-time stock prices, splits, dividends, commodities, company ratings, market indexes, bonds, ETF holdings, currencies, timezones, and SEC EDGAR company filings and facts, all authenticated with a simple access_key query parameter.
finops:
- has_sources: true
  method: derived
  name: Marketstack Finops
  primary_unit: requests
  service_category: ''
  slug: marketstack-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/marketstack.png
json_schemas:
- name: AccountsPayableResponse
  property_count: 1
  slug: marketstack-accounts-payable-response
- name: BondInfoResponse
  property_count: 2
  slug: marketstack-bond-info-response
- name: BondListResponse
  property_count: 2
  slug: marketstack-bond-list-response
- name: CIKSearchResponse
  property_count: 2
  slug: marketstack-ciksearch-response
- name: CommodityHistoricalResponse
  property_count: 1
  slug: marketstack-commodity-historical-response
- name: CommodityResponse
  property_count: 1
  slug: marketstack-commodity-response
- name: CompanyFactsByCIKResponse
  property_count: 1
  slug: marketstack-company-facts-by-cikresponse
- name: CompanyNameByCIKResponse
  property_count: 2
  slug: marketstack-company-name-by-cikresponse
- name: CompanyRatingsResponse
  property_count: 2
  slug: marketstack-company-ratings-response
- name: CurrenciesResponse
  property_count: 2
  slug: marketstack-currencies-response
- name: DividendsResponse
  property_count: 2
  slug: marketstack-dividends-response
- name: EODBar
  property_count: 19
  slug: marketstack-eodbar
- name: EODResponse
  property_count: 2
  slug: marketstack-eodresponse
- name: ETFHoldingsResponse
  property_count: 2
  slug: marketstack-etfholdings-response
- name: ETFListResponse
  property_count: 2
  slug: marketstack-etflist-response
- name: ExchangeMicTickersResponse
  property_count: 2
  slug: marketstack-exchange-mic-tickers-response
- name: ExchangesMicEod
  property_count: 2
  slug: marketstack-exchanges-mic-eod
- name: ExchangesResponse
  property_count: 2
  slug: marketstack-exchanges-response
- name: FrameResponse
  property_count: 2
  slug: marketstack-frame-response
- name: IndexInfoResponse
  property_count: 0
  slug: marketstack-index-info-response
- name: IndexListResponse
  property_count: 2
  slug: marketstack-index-list-response
- name: IntradayResponse
  property_count: 2
  slug: marketstack-intraday-response
- name: SplitsResponse
  property_count: 2
  slug: marketstack-splits-response
- name: StockPriceResponse
  property_count: 1
  slug: marketstack-stock-price-response
- name: SubmissionsByCIKResponse
  property_count: 1
  slug: marketstack-submissions-by-cikresponse
- name: TickerDividendsResponse
  property_count: 2
  slug: marketstack-ticker-dividends-response
- name: TickerInfoResponse
  property_count: 1
  slug: marketstack-ticker-info-response
- name: TickerIntradayLatestResponse
  property_count: 16
  slug: marketstack-ticker-intraday-latest-response
- name: TickerIntradayResponse
  property_count: 2
  slug: marketstack-ticker-intraday-response
- name: TickerResponse
  property_count: 14
  slug: marketstack-ticker-response
- name: TimezonesResponse
  property_count: 2
  slug: marketstack-timezones-response
jsonld:
- class_count: 49
  name: Marketstack Context
  property_count: 114
  slug: marketstack-context
layout: provider
modified: '2026-07-22'
name: Marketstack
nav: Providers
network: true
overview: 'Marketstack publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Bonds API, Commodities API, Company Ratings API, and 12 more. Tagged areas include Finance, Stock Market, Market Data, End of Day, and Intraday Data.


  The Marketstack catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Marketstack''s developer surface includes documentation, API reference, getting-started guide, support, pricing, signup flow, engineering blog, and 35 more developer resources.'
plans:
- name: Marketstack Plans Pricing
  plan_count: 4
  slug: marketstack-plans-pricing
- name: Marketstack Plans
  plan_count: 8
  slug: marketstack-plans
- name: Marketstack Price Estimates
  plan_count: 0
  slug: marketstack-price-estimates
random_paper: 18
rate_limits:
- limit_count: 6
  name: Marketstack Rate Limits
  slug: marketstack-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Marketstack API Rules
  rule_count: 56
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 6
  slug: marketstack-rules
score:
  band: strong
  composite: 61.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 20.6
      score: 23.2
      weight: 0.15
    base: 61.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.59
  coverage:
    artifact_dirs: 37
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 35.6
    contract_quality: 62.9
    developer_ergonomics: 66.9
    discoverability: 71.7
    operational_transparency: 47.6
  previous_composite: 61.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: third-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/marketstack/marketstack-2026-06-20T184956.png
security:
- kind: authentication
  name: Marketstack Authentication
  slug: marketstack-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Marketstack Domain Security
  slug: marketstack-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: discover-tickers-and-exchanges
  slug: marketstack-discover-tickers
  url: https://artifacts.apis.io/marketstack/skills/marketstack-discover-tickers.md
- name: fetch-end-of-day-price-history-for-a-ticker
  slug: marketstack-eod-history
  url: https://artifacts.apis.io/marketstack/skills/marketstack-eod-history.md
- name: get-real-time-and-intraday-prices
  slug: marketstack-realtime-intraday
  url: https://artifacts.apis.io/marketstack/skills/marketstack-realtime-intraday.md
slug: marketstack
tags:
- Finance
- Stock Market
- Market Data
- End of Day
- Intraday Data
- Commodities
- Bonds
- ETFs
- SEC EDGAR
- Dividends
website: https://marketstack.com
---
