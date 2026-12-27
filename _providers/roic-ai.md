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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: roic-ai Agentic Access
  operation_count: 79
  slug: roic-ai-agentic-access
  summary_line: 79 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.roic.ai
  baseurl_source: declared
  description: Pre-generated CSV datasets delivered through short-lived signed URLs.
  name: roic-ai Bulk Downloads API
  phrasing_intents:
  - id: listBulkFundamentals
    intent: List pre-generated fundamental data files
    question: Where are the pre-computed fundamental data files for a year?
  - id: listBulkEarningsCalls
    intent: List pre-generated earnings call files
    question: Where are the pre-computed earnings call transcripts for a year?
  - id: listBulkStockPrices
    intent: List pre-generated stock price files
    question: Where are the pre-computed daily stock price files for a year?
  phrasing_ops: 3
  slug: roic-ai-bulk-downloads-api
- baseURL: https://api.roic.ai
  baseurl_source: declared
  description: Dated company event resources such as the earnings calendar.
  name: roic-ai Calendar API
  phrasing_intents:
  - id: listEarningsCalendar
    intent: List earnings calendar events
    question: When will a company's earnings be released and what are the estimates?
  phrasing_ops: 1
  slug: roic-ai-calendar-api
- baseURL: https://api.roic.ai
  baseurl_source: declared
  description: The Company API from roic-ai — 6 operation(s) for company.
  name: roic-ai Company API
  phrasing_intents:
  - id: getV2CompanyProfileByIdentifier
    intent: Get a company profile by identifier
    question: How do I look up a company's profile using its identifier?
  - id: getV2CompanyNewsByIdentifier
    intent: Get a company's news
    question: What news has been published about a company recently?
  - id: getV2CompanyLogoByIdentifier
    intent: Get a company logo
    question: How do I get a company's logo?
  - id: getV2CompanyEarnings-callsLatestByIdentifier
    intent: Get the latest earnings call
    question: What did a company say in its most recent earnings call?
  - id: getV2CompanyEarnings-callsListByIdentifier
    intent: List a company's earnings calls
    question: Which earnings calls has a company held?
  - id: getV2CompanyEarnings-callsTranscriptByIdentifier
    intent: Get an earnings call transcript
    question: What did a company say in a specific earnings call?
  phrasing_ops: 6
  slug: roic-ai-company-api
- baseURL: https://api.roic.ai
  baseurl_source: declared
  description: Earnings events with their transcripts, audio recordings, slide decks, and filings.
  name: roic-ai Company Events API
  phrasing_intents:
  - id: listCompanyEvents
    intent: List a company's earnings events
    question: What did a company say in its earnings call, with the transcript and slides?
  - id: retrieveRawTranscript
    intent: Get the plain-text earnings transcript
    question: Can I get the raw transcript of an earnings call without speaker labels?
  - id: retrieveEditedTranscript
    intent: Get the speaker-labelled earnings transcript
    question: Can I get the edited transcript with speaker labels?
  - id: retrieveSlides
    intent: Download an earnings slide deck
    question: Can I download the slides from an earnings call?
  - id: retrieveFiling
    intent: Download an earnings filing
    question: Can I download the earnings release or annual report as a PDF?
  - id: retrieveAudio
    intent: Download an earnings audio recording
    question: Can I download the audio of an earnings call?
  phrasing_ops: 6
  slug: roic-ai-company-events-api
- baseURL: https://api.roic.ai
  baseurl_source: declared
  description: Company earnings-call and future editorial content resources.
  name: roic-ai Content API
  phrasing_intents:
  - id: listEarningsCalls
    intent: List earnings call summaries
    question: What did major companies say in their latest earnings calls?
  - id: retrieveEarningsCall
    intent: Get an earnings call transcript
    question: Can I get the full transcript of a company's earnings call?
  phrasing_ops: 2
  slug: roic-ai-content-api
- baseURL: https://api.roic.ai
  baseurl_source: declared
  description: The Countries API from roic-ai — 1 operation(s) for countries.
  name: roic-ai Countries API
  phrasing_intents:
  - id: getV2CountriesList
    intent: List countries via v2
    question: What does the v2 countries list endpoint return?
  phrasing_ops: 1
  slug: roic-ai-countries-api
- baseURL: https://api.roic.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Excel API from roic-ai — 2 operation(s) for excel.
  name: roic-ai Excel API
  phrasing_intents:
  - id: getV2ExcelMetrics
    intent: Get metrics for the V2 Excel connector
    question: What does the older V2 Excel connector report?
  - id: postV2ExcelData
    intent: Request Excel data for tickers
    question: How do I request Excel data for a list of tickers?
  phrasing_ops: 2
  slug: roic-ai-excel-api
- baseURL: https://api.roic.ai
  baseurl_source: declared
  description: The Exchanges API from roic-ai — 1 operation(s) for exchanges.
  name: roic-ai Exchanges API
  phrasing_intents:
  - id: getV2ExchangesList
    intent: List exchanges (v2)
    question: What exchanges are available through the v2 exchanges list?
  phrasing_ops: 1
  slug: roic-ai-exchanges-api
- baseURL: https://api.roic.ai
  baseurl_source: declared
  description: Currency pair reference data and foreign-exchange rate resources.
  name: roic-ai Forex API
  phrasing_intents:
  - id: listForexPairs
    intent: List tradable currency pairs
    question: Which currency pairs can I trade?
  - id: listLatestForexPrices
    intent: Get the latest forex prices
    question: What is the most recent daily OHLC price for each forex pair?
  - id: listHistoricalForexPrices
    intent: Get historical forex prices
    question: Can I pull daily forex prices for a currency pair over a date range?
  - id: retrieveLatestForexPrice
    intent: Get the latest price for one pair
    question: What is the most recent daily price for a single currency pair?
  phrasing_ops: 4
  slug: roic-ai-forex-api
- baseURL: https://api.roic.ai
  baseurl_source: declared
  description: The Fundamental API from roic-ai — 11 operation(s) for fundamental.
  name: roic-ai Fundamental API
  phrasing_intents:
  - id: getV2FundamentalIncome-statementByIdentifier
    intent: Get a company's income statement
    question: What revenue and expenses does a company report on its income statement?
  - id: getV2FundamentalBalance-sheetByIdentifier
    intent: Get a company's balance sheet
    question: What assets and liabilities does a company hold on its balance sheet?
  - id: getV2FundamentalCash-flowByIdentifier
    intent: Get a company's cash flow statement
    question: How much cash does a company generate from operations?
  - id: getV2FundamentalRatiosProfitabilityByIdentifier
    intent: Get a company's profitability ratios
    question: What are a company's profit margins and ROE?
  - id: getV2FundamentalRatiosCreditByIdentifier
    intent: Get a company's credit ratios
    question: How leveraged is a company, and what are its debt ratios?
  - id: getV2FundamentalRatiosLiquidityByIdentifier
    intent: Get a company's liquidity ratios
    question: Is a company liquid enough to cover its short-term obligations?
  - id: getV2FundamentalRatiosWorking-capitalByIdentifier
    intent: Get a company's working capital ratios
    question: What is a company's working capital and how is it changing?
  - id: getV2FundamentalRatiosYield-analysisByIdentifier
    intent: Get a company's yield analysis ratios
    question: What are a company's dividend and earnings yields?
  phrasing_ops: 11
  slug: roic-ai-fundamental-api
- baseURL: https://api.roic.ai
  baseurl_source: declared
  description: Financial statements, ratios, and valuation resources.
  name: roic-ai Fundamentals API
  phrasing_intents:
  - id: listIncomeStatements
    intent: List a company's income statement line items
    question: How do I pull the P&L line items for a company, period by period?
  - id: listBalanceSheets
    intent: List a company's balance sheet line items
    question: Where do I find a company's assets, liabilities and equity line items?
  - id: listCashFlowStatements
    intent: List a company's cash flow line items
    question: What cash flow line items does a company report each period?
  - id: listProfitabilityRatios
    intent: List a company's profitability ratios
    question: How profitable is a company, by period?
  - id: listCreditRatios
    intent: List a company's debt and credit ratios
    question: What are a company's debt ratios like over time?
  - id: listLiquidityRatios
    intent: List a company's liquidity ratios
    question: Is a company liquid enough to cover its short-term liabilities?
  - id: listWorkingCapitalRatios
    intent: List a company's working capital ratios
    question: What is a company's working capital and days of inventory?
  - id: listYieldAnalysisRatios
    intent: List yield-analysis ratios for a company
    question: What yield-analysis ratios are reported for a company?
  phrasing_ops: 11
  slug: roic-ai-fundamentals-api
- baseURL: https://api.roic.ai
  baseurl_source: declared
  description: The Industries API from roic-ai — 1 operation(s) for industries.
  name: roic-ai Industries API
  phrasing_intents:
  - id: getV2IndustriesList
    intent: List industries (v2)
    question: What industries does the v2 industries list return?
  phrasing_ops: 1
  slug: roic-ai-industries-api
- baseURL: https://api.roic.ai
  baseurl_source: declared
  description: Historical and current market data resources.
  name: roic-ai Market Data API
  phrasing_intents:
  - id: listStockSplits
    intent: List stock split events
    question: Has a stock split happened on a company I follow?
  - id: listLatestStockPrices
    intent: Get the latest stock prices
    question: What is the most recent closing price for each stock on my watchlist?
  - id: listHistoricalStockPrices
    intent: Get a stock's historical prices
    question: Can I pull daily historical prices for a stock adjusted for splits and dividends?
  - id: retrieveLatestStockPrice
    intent: Get one stock's latest price
    question: What is the very latest price for a single ticker?
  phrasing_ops: 4
  slug: roic-ai-market-data-api
- baseURL: https://api.roic.ai
  baseurl_source: declared
  description: Ticker identity and discovery resources.
  name: roic-ai Reference Data API
  phrasing_intents:
  - id: listExchanges
    intent: List exchanges and their MICs
    question: Which exchanges are available and how many symbols does each have?
  - id: retrieveExchangeTradingHours
    intent: Get an exchange's trading hours history
    question: What are the regular and extended trading hours for a stock exchange?
  - id: retrieveExchangeHolidays
    intent: Get an exchange's holiday calendar
    question: When is a stock exchange closed for holidays?
  - id: listMarkets
    intent: List every market and its exchanges
    question: Which exchanges and listing countries are covered by each market?
  - id: listSectors
    intent: List company sectors
    question: What company sectors are available and how many symbols in each?
  - id: listIndustries
    intent: List company industries
    question: What company industries are available and how many symbols in each?
  - id: listCountries
    intent: List company countries
    question: Which countries are listed and what are their ISO codes?
  - id: listTickers
    intent: List tickers on an exchange
    question: What ticker symbols trade on a given exchange?
  phrasing_ops: 13
  slug: roic-ai-reference-data-api
- baseURL: https://api.roic.ai
  baseurl_source: declared
  description: The Sectors API from roic-ai — 1 operation(s) for sectors.
  name: roic-ai Sectors API
  phrasing_intents:
  - id: getV2SectorsList
    intent: List sectors via v2
    question: How do I get the list of sectors with the v2 API?
  phrasing_ops: 1
  slug: roic-ai-sectors-api
- baseURL: https://api.roic.ai
  baseurl_source: declared
  description: The Stock Prices API from roic-ai — 2 operation(s) for stock prices.
  name: roic-ai Stock Prices API
  phrasing_intents:
  - id: getV2Stock-pricesByIdentifier
    intent: Get stock prices for an identifier
    question: Can I pull a stock's historical prices for a date range?
  - id: getV2Stock-pricesLatestByIdentifier
    intent: Get the latest stock price for an identifier
    question: What is the most recent price for a stock?
  phrasing_ops: 2
  slug: roic-ai-stock-prices-api
- baseURL: https://api.roic.ai
  baseurl_source: declared
  description: The Stock Splits API from roic-ai — 2 operation(s) for stock splits.
  name: roic-ai Stock Splits API
  phrasing_intents:
  - id: getV2Stock-splits
    intent: List stock splits
    question: What stock splits happened between two dates?
  - id: getV2Stock-splitsByIdentifier
    intent: Get stock splits for one stock
    question: What stock splits happened for a particular stock?
  phrasing_ops: 2
  slug: roic-ai-stock-splits-api
- baseURL: https://api.roic.ai
  baseurl_source: declared
  description: The Tickers API from roic-ai — 7 operation(s) for tickers.
  name: roic-ai Tickers API
  phrasing_intents:
  - id: getV2TickersList
    intent: List tickers
    question: Which tickers are available in the ROIC ticker list?
  - id: getV2TickersSearch
    intent: Search tickers
    question: How do I find tickers by name?
  - id: getV2TickersSearchName
    intent: Search tickers by name
    question: Can I search tickers by company name?
  - id: getV2TickersSearchCikByCik
    intent: Find a ticker by CIK
    question: How do I look up a ticker using its Central Index Key?
  - id: getV2TickersSearchCusipByCusip
    intent: Find a ticker by CUSIP
    question: Can I find a ticker using its CUSIP?
  - id: getV2TickersSearchIsinByIsin
    intent: Find a ticker by ISIN
    question: How do I look up a security by ISIN?
  - id: getV2TickersSearchExchangeByExchange
    intent: Search tickers by exchange (v2)
    question: What symbols are listed on a particular exchange?
  phrasing_ops: 7
  slug: roic-ai-tickers-api
- baseURL: https://api.roic.ai
  baseurl_source: declared
  description: The Usage API from roic-ai — 1 operation(s) for usage.
  name: roic-ai Usage API
  phrasing_intents:
  - id: getV2Usage
    intent: Get usage for the v2 API
    question: How do I check my usage against the v2 API?
  phrasing_ops: 1
  slug: roic-ai-usage-api
artifact_total: 47
common:
- group: other
  href: https://artifacts.apis.io/roic-ai/capabilities/roic-ai-capability-edges.yml
  title: roic-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/roic-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/roic-ai/agentic-access/roic-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/roic-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/roic-ai/rate-limits/roic-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/roic-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/roic-ai/plans/roic-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/roic-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/roic-ai/rules/roic-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/roic-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/roic-ai/json-ld/roic-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/roic-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/roic-ai/vocabulary/roic-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/roic-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/roic-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/roic-ai/data-model/roic-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/roic-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/roic-ai/authentication/roic-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/roic-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/roic-ai/errors/roic-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/roic-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/roic-ai/conformance/roic-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/roic-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/roic-ai/llms/roic-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roic-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/roic-ai/mcp/roic-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/roic-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/roic-ai/mcp/roic-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/roic-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/roic-ai/well-known/roic-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/roic-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/roic-ai/hosts/roic-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roic-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/roic-ai/vendors/roic-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roic-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/roic-ai/packages/roic-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/roic-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/roic-ai/packages/roic-ai-packages.yml
  title: ''
  type: Packages
  url: packages/roic-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.roic.ai/tos
- group: operate
  title: ''
  type: StatusPage
  url: https://status.roic.ai
- group: start
  title: ''
  type: SignUp
  url: https://www.roic.ai/signup
- group: company
  title: ''
  type: Newsroom
  url: https://www.roic.ai/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.roic.ai/changelog
- group: auth
  href: https://artifacts.apis.io/roic-ai/security/roic-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roic-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roic.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.roic.ai/api/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.roic.ai/api/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.roic.ai/api/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.roic.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.roic.ai/blog
- group: commercial
  href: https://artifacts.apis.io/roic-ai/terms/roic-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/roic-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/roic-ai/eligibility/roic-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/roic-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/roic-ai/ai-preferences/roic-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/roic-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/roic-ai/data-license/roic-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/roic-ai-data-license.yml
created: '2026-10-31'
description: ROIC.ai provides a free financial data API delivering up to 40+ years of company financial statements, earnings call transcripts, and historical stock-price data. Users can access comprehensive financial metrics across multiple plans, including a free tier with no credit‑card required.
finops:
- has_sources: true
  method: derived
  name: roic-ai Finops
  primary_unit: ''
  service_category: ''
  slug: roic-ai-finops
  template: true
image: https://www.roic.ai/opengraph-image-xglmiy?f4f2a206cab2754f
json_schemas:
- name: v3.BalanceSheetFinancialPeriodList
  property_count: 3
  slug: roic-ai-v3-balance-sheet-financial-period-list
- name: v3.BulkFileList
  property_count: 3
  slug: roic-ai-v3-bulk-file-list
- name: v3.CashFlowFinancialPeriodList
  property_count: 3
  slug: roic-ai-v3-cash-flow-financial-period-list
- name: v3.CompanyEventList
  property_count: 3
  slug: roic-ai-v3-company-event-list
- name: v3.CompanyProfile
  property_count: 28
  slug: roic-ai-v3-company-profile
- name: v3.EarningsCallList
  property_count: 3
  slug: roic-ai-v3-earnings-call-list
- name: v3.EarningsCall
  property_count: 0
  slug: roic-ai-v3-earnings-call
- name: v3.EarningsEventList
  property_count: 3
  slug: roic-ai-v3-earnings-event-list
- name: v3.ForexPairList
  property_count: 3
  slug: roic-ai-v3-forex-pair-list
- name: v3.ForexPriceList
  property_count: 4
  slug: roic-ai-v3-forex-price-list
- name: v3.ForexPrice
  property_count: 6
  slug: roic-ai-v3-forex-price
- name: v3.HistoricalPriceList
  property_count: 5
  slug: roic-ai-v3-historical-price-list
- name: v3.HistoricalPrice
  property_count: 8
  slug: roic-ai-v3-historical-price
- name: v3.IncomeStatementFinancialPeriodList
  property_count: 3
  slug: roic-ai-v3-income-statement-financial-period-list
- name: v3.LatestForexPriceList
  property_count: 3
  slug: roic-ai-v3-latest-forex-price-list
- name: v3.LatestStockPriceList
  property_count: 3
  slug: roic-ai-v3-latest-stock-price-list
- name: v3.StockSplitList
  property_count: 3
  slug: roic-ai-v3-stock-split-list
- name: v3.ValuationMultiplesFinancialPeriodList
  property_count: 3
  slug: roic-ai-v3-valuation-multiples-financial-period-list
jsonld:
- class_count: 120
  name: Roic Ai Context
  property_count: 436
  slug: roic-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.roic.ai requiring OAuth.
  name: roic-ai MCP Server
  slug: roic-ai-mcp-yml
modified: '2026-10-31'
name: roic-ai
nav: Providers
network: true
overview: 'roic-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Bulk Downloads API, Calendar API, Company API, and 16 more. Tagged areas include Company, Finance, Data, and Stocks.


  The roic-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  roic-ai''s developer surface includes authentication, signup flow, changelog, documentation, API reference, getting-started guide, pricing, and 29 more developer resources.'
plans:
- name: roic-ai Plans Pricing
  plan_count: 4
  slug: roic-ai-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 4
  name: roic-ai Rate Limits
  slug: roic-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: roic-ai API Rules
  rule_count: 7
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 1
  slug: roic-ai-rules
score:
  band: strong
  composite: 55.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.57
  coverage:
    artifact_dirs: 38
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 59.3
    developer_ergonomics: 55.1
    discoverability: 68.3
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/roic-ai/roic-ai-2026-11-03T142401.png
security:
- kind: authentication
  name: roic-ai Authentication
  slug: roic-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: roic-ai Domain Security
  slug: roic-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: get-income-statement
  slug: roic-ai-get-income-statement
  url: https://artifacts.apis.io/roic-ai/skills/roic-ai-get-income-statement.md
slug: roic-ai
tags:
- Company
- Finance
- Data
- Stocks
website: https://roic.ai/
---
