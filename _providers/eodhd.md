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
  - security
  - sandbox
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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: EODHD Agentic Access
  operation_count: 84
  slug: eodhd-agentic-access
  summary_line: 84 operations
api_count: 3
apis:
- description: Provides intraday historical OHLCV data at 1-minute, 5-minute, and 1-hour intervals for US stocks and other supported markets, with multi-year lookbacks depending on the resolution.
  name: EODHD Intraday Historical Data API
  slug: intraday-historical-data-api
- description: Returns live or 15-20 minute delayed stock quotes including last price, change, volume, and bid/ask data for stocks, ETFs, indices, and forex pairs across global exchanges.
  name: EODHD Live (Delayed) Stock Prices API
  slug: live-prices-api
- baseURL: wss://ws.eodhistoricaldata.com
  baseurl_source: declared
  description: Streams real-time trade and quote updates over WebSockets for US stocks, forex, and cryptocurrencies, allowing low-latency consumption of live market data.
  name: EODHD WebSockets Real-Time API
  slug: websockets-api
- description: Provides company fundamentals including general info, financial statements (income statement, balance sheet, cash flow), earnings, valuation ratios, ETF holdings, and mutual fund details.
  name: EODHD Fundamental Data API
  slug: fundamental-data-api
- description: Returns US stock options chain data with strikes, expirations, bid/ask, open interest, implied volatility, and Greeks (delta, gamma, theta, vega).
  name: EODHD Stock Options API
  slug: options-data-api
- description: Computes common technical indicators server-side, including SMA, EMA, RSI, MACD, Bollinger Bands, ATR, and stochastic oscillators, on top of the EODHD historical price database.
  name: EODHD Technical Indicators API
  slug: technical-indicators-api
- description: Provides a global economic calendar of macroeconomic releases including country, event name, scheduled time, prior, forecast, and actual values.
  name: EODHD Economic Events Calendar API
  slug: economic-events-api
- description: Delivers financial news articles tagged by ticker symbol with sentiment scoring (positive, negative, neutral) for use in research, trading signals, and news-driven workflows.
  name: EODHD Financial News and Sentiment API
  slug: news-sentiment-api
- description: Lists supported exchanges and instruments with metadata including ticker, exchange code, name, type, and identifier mappings (CUSIP, ISIN, FIGI) to support symbol lookup and reference data workflows.
  name: EODHD Exchanges and Symbols API
  slug: exchanges-and-tickers-api
- baseURL: https://eodhd.com/api
  baseurl_source: declared
  description: The Eod API from EODHD — 1 operation(s) for eod.
  name: EODHD Eod API
  phrasing_intents:
  - id: getEodHistoricalData
    intent: Get end-of-day historical prices
    question: Can I pull daily OHLCV history for a stock over a date range?
  phrasing_ops: 1
  slug: eodhd-eod-api
- baseURL: https://eodhd.com/api
  baseurl_source: declared
  description: Calendar events including earnings, IPOs, splits, dividends, and trends
  name: EODHD Calendar API
  phrasing_intents:
  - id: GetUpcomingDividends
    intent: List upcoming and historical dividends
    question: Which stocks are paying dividends next week?
  - id: GetUpcomingEarnings
    intent: List upcoming earnings data
    question: When are the next earnings announcements?
  - id: GetUpcomingIPOs
    intent: List upcoming IPOs
    question: What IPOs are coming out this week?
  - id: GetUpcomingSplits
    intent: List upcoming and historical stock splits
    question: What stock splits are coming up for Apple?
  - id: GetEarningsTrends
    intent: Get earnings trends for stocks
    question: How are analysts revising earnings estimates for a stock?
  phrasing_ops: 5
  slug: eodhd-calendar-api
- baseURL: https://eodhd.com/api
  baseurl_source: declared
  description: CBOE index data and listings
  name: EODHD CBOE API
  phrasing_intents:
  - id: GetCBOEIndexData
    intent: Get historical data for a CBOE index
    question: Can I get daily open, high, low and close for the VIX?
  - id: GetCBOEIndices
    intent: List CBOE indices with latest values
    question: Which CBOE indices are available and what are their latest values?
  phrasing_ops: 2
  slug: eodhd-cboe-api
- baseURL: https://eodhd.com/api
  baseurl_source: declared
  description: Symbol changes and insider transactions
  name: EODHD Corporate Actions API
  phrasing_intents:
  - id: GetInsiderTransactions
    intent: Get insider transactions for a stock
    question: What have insiders bought or sold in a company recently?
  - id: GetSymbolChangeHistory
    intent: Get a stock's symbol change history
    question: When did a company change its ticker symbol?
  phrasing_ops: 2
  slug: eodhd-corporate-actions-api
- baseURL: https://eodhd.com/api
  baseurl_source: declared
  description: Sovereign risk premiums, credit ratings, CDS spreads, and corporate credit metrics
  name: EODHD Credit & Sovereign Risk API
  phrasing_intents:
  - id: GetSovereignRiskPremium
    intent: Get sovereign country risk premiums
    question: What is the country risk premium for a given country?
  - id: GetSovereignCreditRatings
    intent: Get sovereign credit ratings
    question: What are the Moody's, S&P and Fitch ratings for a country?
  - id: GetSovereignCdsSpreads
    intent: Get sovereign CDS spreads
    question: What are the sovereign credit default swap spreads for a country?
  - id: GetSovereignDefaultSpreads
    intent: Get default spreads mapped to credit ratings
    question: What is the default spread for a given credit rating bucket?
  - id: GetCorporateCmdi
    intent: Get the corporate market debt index
    question: What is the Corporate Market Debt Index for investment-grade and high-yield bonds?
  - id: GetCorporateHqmYields
    intent: Get high-quality market corporate bond yields
    question: What are the par and spot yields on high-quality market corporate bonds?
  - id: GetCdsMarketAggregates
    intent: Get CDS market aggregate statistics
    question: What is the gross notional outstanding in the CDS market?
  phrasing_ops: 7
  slug: eodhd-credit-sovereign-risk-api
- baseURL: https://eodhd.com/api
  baseurl_source: declared
  description: Dividend and split history
  name: EODHD Dividends & Splits API
  phrasing_intents:
  - id: GetHistoricalDividends
    intent: Get a stock's historical dividends
    question: What dividends has a stock paid historically?
  - id: GetHistoricalSplits
    intent: Get a stock's historical splits
    question: What stock splits has a company had?
  phrasing_ops: 2
  slug: eodhd-dividends-splits-api
- baseURL: https://eodhd.com/api
  baseurl_source: declared
  description: Economic events and macro indicators
  name: EODHD Economic Data API
  phrasing_intents:
  - id: GetCommodityHistoricalData
    intent: Get historical prices for a commodity
    question: What were the historical prices for Brent crude oil?
  - id: GetEconomicEventsData
    intent: Get economic events for a date range
    question: What economic events happened in the US last week?
  - id: GetMacroIndicatorData
    intent: Get a country's macroeconomic indicator
    question: What is the current GDP for France?
  phrasing_ops: 3
  slug: eodhd-economic-data-api
- baseURL: https://eodhd.com/api
  baseurl_source: declared
  description: Historical and current end-of-day price data
  name: EODHD End-of-Day Data API
  phrasing_intents:
  - id: GetEODDataByTicker
    intent: Get end-of-day price history for a ticker
    question: How do I pull daily closing prices for a stock over a date range?
  - id: GetBulkEODData
    intent: Get end-of-day, splits or dividends for an exchange
    question: How do I download the last day of end-of-day data for every stock on an exchange?
  phrasing_ops: 2
  slug: eodhd-end-of-day-data-api
- baseURL: https://eodhd.com/api
  baseurl_source: declared
  description: Environmental, Social, and Governance ratings (Investverte)
  name: EODHD ESG API
  phrasing_intents:
  - id: GetESGCompanies
    intent: List companies with ESG ratings
    question: Which companies have ESG ratings available?
  - id: GetESGCountries
    intent: List countries by ESG score
    question: What are the ESG scores for each country?
  - id: GetESGCountryDetails
    intent: Get detailed ESG scores for a country
    question: What are the ESG scores and metrics for a specific country?
  - id: GetESGRating
    intent: Get a company's ESG rating
    question: What is the ESG rating of a company like Apple?
  - id: GetESGSectorDetails
    intent: Get detailed ESG scores for a sector
    question: What are the ESG scores for a sector like utilities?
  - id: GetESGSectors
    intent: List sectors by ESG score
    question: Which sectors have the best ESG scores?
  phrasing_ops: 6
  slug: eodhd-esg-api
- baseURL: https://eodhd.com/api
  baseurl_source: declared
  description: Exchange information and symbols
  name: EODHD Exchanges API
  phrasing_intents:
  - id: GetExchangeDetails
    intent: Get details for a single exchange
    question: What are the trading hours and holidays for one exchange?
  - id: GetExchangeSymbolList
    intent: List tickers for an exchange
    question: Which stocks trade on a given exchange?
  - id: GetListOfExchanges
    intent: List supported exchanges
    question: Which exchanges does the API support?
  - id: GetIdMapping
    intent: Map securities between identifiers
    question: How do I find a stock's FIGI from its ticker?
  - id: ListExchangeDetailsV2
    intent: List exchange codes for the v2 endpoint
    question: Which exchange codes does the v2 endpoint accept?
  - id: GetExchangeDetailsV2
    intent: Get trading hours and holidays for an exchange
    question: What are the pre-market and after-hours hours for an exchange?
  phrasing_ops: 6
  slug: eodhd-exchanges-api
- baseURL: https://eodhd.com/api
  baseurl_source: declared
  description: Fundamental data for stocks and companies
  name: EODHD Fundamentals API
  phrasing_intents:
  - id: GetBulkFundamentals
    intent: Download fundamental data for an exchange
    question: Can I pull fundamental data for every stock on an exchange at once?
  - id: GetFundamentalData
    intent: Get filtered fundamental data for one stock
    question: What are the quarterly balance sheets for a company?
  - id: GetBulkFundamentalsV1_1
    intent: Download fundamentals via v1.1 (json only)
    question: Does v1.1 of bulk fundamentals only return JSON?
  - id: GetFundamentalDataV1_1
    intent: Get filtered fundamentals via v1.1
    question: In v1.1, are quarterly and annual earnings trends split?
  phrasing_ops: 4
  slug: eodhd-fundamentals-api
- baseURL: https://eodhd.com/api
  baseurl_source: declared
  description: S&P/Dow Jones indices data and components
  name: EODHD Indices API
  phrasing_intents:
  - id: getIndexComponents
    intent: Get the components of an index
    question: Who are the current and historical components of an index like GSPC?
  - id: listIndicesWithDetails
    intent: List S&P and Dow Jones indices with details
    question: What are the essential details for the S&P and Dow Jones indices?
  phrasing_ops: 2
  slug: eodhd-indices-api
- baseURL: https://eodhd.com/api
  baseurl_source: declared
  description: Reference rates, central bank policy rates, and funding-stress spreads
  name: EODHD Interest Rates API
  phrasing_intents:
  - id: GetReferenceRates
    intent: Get benchmark reference interest rates
    question: What is the SOFR rate for USD today?
  - id: GetPolicyRates
    intent: Get central bank policy rates
    question: What is the target interest rate set by the Federal Reserve?
  - id: GetFundingStressSpreads
    intent: Get funding-stress spread series
    question: What is the funding-stress spread between SOFR and OIS?
  phrasing_ops: 3
  slug: eodhd-interest-rates-api
- baseURL: https://eodhd.com/api
  baseurl_source: declared
  description: Intraday historical price data (time-based bars)
  name: EODHD Intraday Data API
  phrasing_intents:
  - id: GetIntradayHistoricalData
    intent: Get intraday price history for a stock
    question: Can I pull minute-by-minute stock prices for a ticker?
  phrasing_ops: 1
  slug: eodhd-intraday-data-api
- baseURL: https://eodhd.com/api
  baseurl_source: declared
  description: Risk scoring, bond analysis, bank financials, reports (PRAAMS)
  name: EODHD Investment Analytics API
  phrasing_intents:
  - id: AnalysePRAAMSBond
    intent: Get PRAAMS risk analysis for a bond
    question: How risky is a specific bond according to PRAAMS?
  - id: AnalysePRAAMSEquityByISIN
    intent: Get PRAAMS risk analysis for an equity by ISIN
    question: What is the PRAAMS risk score for a stock when I know its ISIN?
  - id: AnalysePRAAMSEquityByTicker
    intent: Get PRAAMS risk score for an equity
    question: What is the PRAAMS risk score for a stock like Apple?
  - id: GetPRAAMSBankBalanceSheetByISIN
    intent: Get a bank's PRAAMS balance sheet analysis by ISIN
    question: What does PRAAMS say about a bank's balance sheet by ISIN?
  - id: GetPRAAMSBankBalanceSheetByTicker
    intent: Get a bank's PRAAMS balance sheet
    question: How do I get the PRAAMS balance sheet for JPMorgan Chase?
  - id: GetPRAAMSBankIncomeByISIN
    intent: Get a bank's PRAAMS income statement by ISIN
    question: What does PRAAMS say about a bank's income statement by ISIN?
  - id: GetPRAAMSBankIncomeByTicker
    intent: Get a bank's income statement analysis by ticker
    question: Can I see a bank's income statement analysis from PRAAMS using its ticker symbol?
  - id: ExplorePRAAMSBonds
    intent: Search bonds by PRAAMS risk category and yield
    question: Which bonds have a low risk category and a yield above 3%?
  phrasing_ops: 12
  slug: eodhd-investment-analytics-api
- baseURL: https://eodhd.com/api
  baseurl_source: declared
  description: Delayed real-time stock prices and US delayed quotes
  name: EODHD Live (Delayed) Data API
  phrasing_intents:
  - id: GetLiveDelayedStockPrices
    intent: Get delayed real-time stock prices
    question: How do I get delayed live prices for a stock like AAPL.US?
  - id: GetUSQuoteDelayed
    intent: Get delayed US equity quotes
    question: What delayed quote data is available for US stocks?
  phrasing_ops: 2
  slug: eodhd-live-delayed-data-api
- baseURL: https://eodhd.com/api
  baseurl_source: declared
  description: Company and ticker logos
  name: EODHD Logos API
  phrasing_intents:
  - id: getTickerLogo
    intent: Get a ticker's logo as PNG
    question: Can I get a 200x200 PNG logo for a company's ticker?
  - id: getTickerLogoSvg
    intent: Get a ticker's logo as SVG
    question: Can I get a scalable vector logo for a company's ticker?
  phrasing_ops: 2
  slug: eodhd-logos-api
- baseURL: https://eodhd.com/api
  baseurl_source: declared
  description: Market capitalization and other market data
  name: EODHD Market Data API
  phrasing_intents:
  - id: GetHistoricalMarketCap
    intent: Get a stock's historical market cap
    question: What has been Apple's market capitalization over time?
  phrasing_ops: 1
  slug: eodhd-market-data-api
- baseURL: https://eodhd.com/api
  baseurl_source: declared
  description: Financial news and sentiment analysis
  name: EODHD News API
  phrasing_intents:
  - id: GetFinancialNews
    intent: Get financial news articles for a ticker
    question: What news is coming out about a stock like Tesla?
  - id: getNewsWordWeights
    intent: Find top news keywords for a ticker
    question: Which words appear most in news about a stock?
  - id: GetSentimentData
    intent: Get sentiment analysis for news about tickers
    question: What is the overall sentiment on news about a stock?
  phrasing_ops: 3
  slug: eodhd-news-api
- baseURL: https://eodhd.com/api
  baseurl_source: declared
  description: Options contracts and pricing data
  name: EODHD Options API
  phrasing_intents:
  - id: getOptionsContracts
    intent: List options contracts
    question: What options contracts are available for a stock?
  - id: getOptionsEOD
    intent: Get end-of-day options trades
    question: What did options trade for at the close?
  - id: listUnderlyingSymbols
    intent: List stocks with options
    question: Which stocks have options contracts?
  phrasing_ops: 3
  slug: eodhd-options-api
- baseURL: https://eodhd.com/api
  baseurl_source: declared
  description: Sanctioned entities, vessels, programs, and sources (OFAC and others)
  name: EODHD Sanctions API
  phrasing_intents:
  - id: GetSanctionsEntities
    intent: Search sanctioned individuals and organizations
    question: Who is on sanctions lists from OFAC and other sources?
  - id: GetSanctionsVessels
    intent: Search sanctioned vessels
    question: Which ships are on sanctions lists?
  - id: GetSanctionsPrograms
    intent: List sanctions programs and entity counts
    question: How many sanctioned entities are on each program?
  - id: GetSanctionsSources
    intent: List sanctions data sources
    question: Which sanctions data sources does the dataset include?
  phrasing_ops: 4
  slug: eodhd-sanctions-api
- baseURL: https://eodhd.com/api
  baseurl_source: declared
  description: Stock screening tools
  name: EODHD Screening API
  phrasing_intents:
  - id: GetStockScreenerData
    intent: Screen stocks by filters
    question: Which stocks have a market cap over $100 billion?
  - id: SearchStocksByQuery
    intent: Search stocks and ISINs
    question: How do I find a company's stock by its ISIN?
  phrasing_ops: 2
  slug: eodhd-screening-api
- baseURL: https://eodhd.com/api
  baseurl_source: declared
  description: Technical analysis indicators
  name: EODHD Technical API
  phrasing_intents:
  - id: GetTechnicalIndicatorData
    intent: Get technical indicator data for a stock
    question: How do I get a stock's moving average or other technical indicator?
  phrasing_ops: 1
  slug: eodhd-technical-api
- baseURL: https://eodhd.com/api
  baseurl_source: declared
  description: Historical and marketplace tick-level trade data
  name: EODHD Tick Data API
  phrasing_intents:
  - id: GetMarketplaceTickData
    intent: Get tick data from UnicornBay marketplace
    question: Can I pull trade-by-trade tick data for a symbol from UnicornBay?
  - id: GetTickData
    intent: Get US stock tick data by time
    question: Can I get historical tick data for a US stock by UNIX time?
  phrasing_ops: 2
  slug: eodhd-tick-data-api
- baseURL: https://eodhd.com/api
  baseurl_source: declared
  description: US Treasury interest rates (bills, yields, long-term, real yields)
  name: EODHD US Treasury API
  phrasing_intents:
  - id: GetUSTBillRates
    intent: Get US Treasury bill rates
    question: What are the 4-week, 8-week and 13-week Treasury bill rates?
  - id: GetUSTLongTermRates
    intent: Get US Treasury long-term rates
    question: What are the long-term Treasury rates and extrapolation factors?
  - id: GetUSTRealYieldRates
    intent: Get US Treasury real yield curve rates
    question: What are the TIPS-derived real yields for 5-year and 10-year Treasuries?
  - id: GetUSTYieldRates
    intent: Get US Treasury yield curve rates
    question: What are the 1-month to 30-year US Treasury yields for today?
  phrasing_ops: 4
  slug: eodhd-us-treasury-api
- baseURL: https://eodhd.com/api
  baseurl_source: declared
  description: User account and subscription information
  name: EODHD User API
  phrasing_intents:
  - id: GetInternalUserInfo
    intent: Get my internal account details
    question: What subscription type and usage stats does my internal account have?
  - id: GetUserDetails
    intent: Get my user account details
    question: What subscription and API usage does my user account have?
  phrasing_ops: 2
  slug: eodhd-user-api
artifact_total: 70
asyncapis:
- description: Real-time streaming of US equity trades and quotes, forex, and cryptocurrency prices over WebSockets with sub-50ms latency. Authenticates with the same api_token used by the REST API (validated during
  name: EODHD WebSockets Real-Time API
  slug: eodhd-websockets-asyncapi
collections:
- collection_type: postman
  name: EODHD End-Of-Day Historical Data Eod API
  slug: postman-eodhd-eod-api
- collection_type: postman
  name: EODHD Financial Data API
  slug: postman-eodhd-financial-data
- collection_type: open
  name: EODHD End-Of-Day Historical Data Eod API
  slug: open-eodhd-eod-api
- collection_type: open
  name: EODHD End-Of-Day Historical Data API
  slug: open-eodhd-eod-historical-data
- collection_type: open
  name: EODHD Financial Data API
  slug: open-eodhd-financial-data
common:
- group: design
  href: https://artifacts.apis.io/eodhd/rules/eodhd-rules.yml
  title: ''
  type: Spectral
  url: rules/eodhd-rules.yml
- group: design
  href: https://artifacts.apis.io/eodhd/rules/eodhd-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/eodhd-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/eodhd/json-ld/eodhd-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eodhd-context.jsonld
- group: design
  href: https://artifacts.apis.io/eodhd/vocabulary/eodhd-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eodhd-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/eodhd/hosts/eodhd-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eodhd-hosts.yml
- group: build
  href: https://artifacts.apis.io/eodhd/integrations/eodhd-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/eodhd-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/eodhd/vendors/eodhd-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eodhd-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://eodhd.com/financial-apis-blog/tag/news
- group: company
  title: ''
  type: Website
  url: https://eodhd.com
- group: other
  href: https://artifacts.apis.io/eodhd/capabilities/eodhd-capability-edges.yml
  title: EODHD Business Capability Map
  type: CapabilityMap
  url: capabilities/eodhd-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/eodhd/plans/eodhd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eodhd-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/eodhd/finops/eodhd-finops.yml
  title: ''
  type: FinOps
  url: finops/eodhd-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/eodhd/overview
- group: agent
  href: https://artifacts.apis.io/eodhd/agentic-access/eodhd-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eodhd-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/eodhd/security/eodhd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eodhd-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/eodhd/authentication/eodhd-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eodhd-authentication.yml
- group: auth
  href: https://artifacts.apis.io/eodhd/scopes/eodhd-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/eodhd-scopes.yml
- group: build
  href: https://artifacts.apis.io/eodhd/packages/eodhd-packages.yml
  title: ''
  type: Packages
  url: packages/eodhd-packages.yml
- group: build
  href: https://artifacts.apis.io/eodhd/packages/eodhd-packages.yml
  title: ''
  type: SDKs
  url: packages/eodhd-packages.yml
- group: agent
  href: https://artifacts.apis.io/eodhd/well-known/eodhd-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eodhd-well-known.yml
- group: build
  href: https://artifacts.apis.io/eodhd/mcp/eodhd-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/eodhd-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/eodhd/llms/eodhd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eodhd-llms.txt
- group: other
  href: https://artifacts.apis.io/eodhd/overlays/eodhd-financial-data-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eodhd-financial-data-overlay.yaml
- group: design
  href: https://artifacts.apis.io/eodhd/conformance/eodhd-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eodhd-conformance.yml
- group: design
  href: https://artifacts.apis.io/eodhd/errors/eodhd-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eodhd-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eodhd/lifecycle/eodhd-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/eodhd-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/eodhd/sandbox/eodhd-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/eodhd-sandbox.yml
- group: design
  href: https://artifacts.apis.io/eodhd/conventions/eodhd-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eodhd-conventions.yml
- group: operate
  href: https://artifacts.apis.io/eodhd/changelog/eodhd-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/eodhd-changelog.yml
- group: design
  href: https://artifacts.apis.io/eodhd/components/eodhd-components.yml
  title: ''
  type: Components
  url: components/eodhd-components.yml
- group: design
  href: https://artifacts.apis.io/eodhd/data-model/eodhd-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eodhd-data-model.yml
- group: operate
  href: https://artifacts.apis.io/eodhd/rate-limits/eodhd-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eodhd-rate-limits.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EodHistoricalData
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/eodhd-apis
- group: company
  title: Website
  type: Website
  url: https://eodhd.com/
- group: start
  title: Developer Portal
  type: DeveloperPortal
  url: https://eodhd.com/financial-apis/
- group: docs
  title: API Documentation
  type: Documentation
  url: https://eodhd.com/financial-apis/
- group: docs
  title: Interactive API Reference (Swagger UI)
  type: APIReference
  url: https://eodhd.com/docs
- group: start
  title: Getting Started
  type: GettingStarted
  url: https://eodhd.com/financial-apis
- group: commercial
  title: Pricing
  type: Pricing
  url: https://eodhd.com/pricing
- group: start
  title: Register / Get API Key
  type: SignUp
  url: https://eodhd.com/register
- group: start
  title: Login
  type: Login
  url: https://eodhd.com/login
- group: operate
  title: Financial Data Forum
  type: Support
  url: https://forum.eodhd.com/
- group: other
  title: Marketplace for the Global Financial Data APIs
  type: Marketplace
  url: https://eodhd.com/marketplace
- group: company
  title: Financial Blog | EODHD APIs
  type: Blog
  url: https://eodhd.com/financial-apis-blog/
- group: operate
  title: Financial Data Forum
  type: Forums
  url: https://forum.eodhd.com/
- group: learn
  title: EODHD Academy (200+ tutorials)
  type: Training
  url: https://eodhd.com/financial-academy
- group: build
  title: EODHD Postman Workspace
  type: Postman
  url: https://www.postman.com/eodhd
- group: other
  title: EODHD Affiliate Program
  type: Affiliate
  url: https://eodhd.com/financial-apis/eodhd-affiliate-program
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://eodhd.com/financial-apis/privacy-policy
- group: commercial
  title: Terms and Conditions
  type: TermsOfService
  url: https://eodhd.com/financial-apis/terms-conditions
- group: build
  title: ''
  type: Integrations
  url: https://eodhd.com/marketplace
- group: agent
  href: https://artifacts.apis.io/eodhd/mcp/eodhd-mcp.yml
  title: MCP Server
  type: MCPServer
  url: mcp/eodhd-mcp.yml
- group: agent
  title: MCP Server announcement
  type: MCPServer
  url: https://eodhd.com/financial-apis-blog/eodhd-mcp-server-update-75-tools-oauth-and-api-versioning
- group: agent
  href: https://artifacts.apis.io/eodhd/skills/_index.yml
  title: Agent Skills
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  title: Agent Skills announcement
  type: AgentSkills
  url: https://eodhd.com/financial-apis-blog/announcing-eodhd-claude-skills-teach-your-ai-the-entire-financial-api
- group: agent
  title: ''
  type: LlmsText
  url: https://eodhd.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/eodhd/terms/eodhd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eodhd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eodhd/privacy/eodhd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eodhd-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eodhd/eligibility/eodhd-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eodhd-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/eodhd/data-license/eodhd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eodhd-data-license.yml
created: '2025-02-24'
description: Access historical end-of-day stock prices, intraday data, US stock options, and real-time prices with free and advanced plans. EODHD provides financial data for 150,000+ tickers, including stocks, ETFs, funds, and currencies worldwide, through 68+ REST endpoints, WebSocket streaming, an official OpenAPI 3.1.0 specification, an OAuth-secured MCP server with 86 tools, and a published Claude Skills plugin.
finops:
- has_sources: true
  method: derived
  name: EODHD Finops
  primary_unit: add-on
  service_category: ''
  slug: eodhd-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/eodhd.png
json_schemas:
- name: EodBar
  property_count: 7
  slug: eodhd-eod-bar
- name: EodBar
  property_count: 7
  slug: eodhd-eodbar
json_structures:
- name: EODHD Structure
  property_count: 0
  slug: eodhd-structure
jsonld:
- class_count: 1
  name: Eodhd Context
  property_count: 7
  slug: eodhd-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcpv2.eodhd.dev over HTTP; 86 tools listed.
  name: MCP Server
  slug: eodhd
- description: ''
  name: MCP Server announcement
  slug: mcp-server-announcement
modified: '2026-07-22'
name: EODHD
nav: Providers
network: true
overview: 'EODHD publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 35 APIs, including WebSockets Real-Time API, Eod API, Calendar API, and 32 more. Tagged areas include Finance, Market Data, Stock Options, Stocks, and ETFs.


  The EODHD catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  EODHD''s developer surface includes authentication, sandbox, changelog, documentation, API reference, getting-started guide, pricing, and 54 more developer resources.'
plans:
- name: EODHD Plans Pricing
  plan_count: 23
  slug: eodhd-plans-pricing
- name: EODHD Price Estimates
  plan_count: 0
  slug: eodhd-price-estimates
random_paper: 36
rate_limits:
- limit_count: 3
  name: EODHD Rate Limits
  slug: eodhd-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: EODHD — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: eodhd-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: EODHD API Rules
  rule_count: 70
  severity_counts:
    error: 55
    hint: 0
    info: 3
    warn: 12
  slug: eodhd-rules
scopes:
- name: EODHD Scopes
  scope_count: 12
  slug: eodhd-scopes
  summary_line: 12 scopes · authorizationCode
score:
  band: strong
  composite: 64.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 20.6
      score: 31.8
      weight: 0.15
    base: 62.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.56
  coverage:
    artifact_dirs: 51
    catalog_earned: 74.2
    catalog_earned_first_party: 12.0
    catalog_gap: 40.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 81.4
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 64.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 26
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 31.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/eodhd/eodhd-2026-06-20T180745.png
security:
- kind: authentication
  name: EODHD Authentication
  slug: eodhd-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: EODHD Domain Security
  slug: eodhd-domain-security
  summary_line: TLSv1.3
skill_count: 13
skills:
- name: eodhd-analyze
  slug: eodhd-analyze
  url: https://artifacts.apis.io/eodhd/skills/eodhd-analyze.md
- name: eodhd-api
  slug: eodhd-api
  url: https://artifacts.apis.io/eodhd/skills/eodhd-api.md
- name: company-brief
  slug: eodhd-company-brief
  url: https://artifacts.apis.io/eodhd/skills/eodhd-company-brief.md
- name: eodhd-compare
  slug: eodhd-compare
  url: https://artifacts.apis.io/eodhd/skills/eodhd-compare.md
- name: earnings-monitor
  slug: eodhd-earnings-monitor
  url: https://artifacts.apis.io/eodhd/skills/eodhd-earnings-monitor.md
- name: macro-dashboard
  slug: eodhd-macro-dashboard
  url: https://artifacts.apis.io/eodhd/skills/eodhd-macro-dashboard.md
- name: eodhd-macro
  slug: eodhd-macro
  url: https://artifacts.apis.io/eodhd/skills/eodhd-macro.md
- name: market-overview
  slug: eodhd-market-overview
  url: https://artifacts.apis.io/eodhd/skills/eodhd-market-overview.md
- name: eodhd-market
  slug: eodhd-market
  url: https://artifacts.apis.io/eodhd/skills/eodhd-market.md
- name: options-analyzer
  slug: eodhd-options-analyzer
  url: https://artifacts.apis.io/eodhd/skills/eodhd-options-analyzer.md
- name: portfolio-risk
  slug: eodhd-portfolio-risk
  url: https://artifacts.apis.io/eodhd/skills/eodhd-portfolio-risk.md
- name: eodhd-screen
  slug: eodhd-screen
  url: https://artifacts.apis.io/eodhd/skills/eodhd-screen.md
- name: stock-screener
  slug: eodhd-stock-screener
  url: https://artifacts.apis.io/eodhd/skills/eodhd-stock-screener.md
slug: eodhd
tags:
- Finance
- Market Data
- Stock Options
- Stocks
- ETFs
- Foreign Exchange
- Cryptocurrency
- Fundamentals
- News
- Real-Time
- Financial Data
website: https://eodhd.com
---
