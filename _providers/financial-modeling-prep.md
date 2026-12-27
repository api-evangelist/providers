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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Financial Modeling Prep Agentic Access
  operation_count: 245
  slug: financial-modeling-prep-agentic-access
  summary_line: 245 operations
api_count: 33
apis:
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: 'Balance sheet statements for a company: annual, quarterly, trailing twelve month, growth and as-reported.'
  name: Financial Modeling Prep Balance Sheet Statement API
  phrasing_intents:
  - id: getBalanceSheet
    intent: Get a company's balance sheet
    question: What are a company's assets, liabilities and equity over time?
  phrasing_ops: 1
  slug: financial-modeling-prep-balance-sheet-statement-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: 'Cash flow statements for a company: annual, quarterly, trailing twelve month, growth and as-reported.'
  name: Financial Modeling Prep Cash Flow Statement API
  phrasing_intents:
  - id: getCashFlowStatement
    intent: Get a company's cash flow statement
    question: What were Apple's cash flows from operating, investing and financing activities last year?
  phrasing_ops: 1
  slug: financial-modeling-prep-cash-flow-statement-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: End-of-day historical prices and volume for stocks, indexes, commodities, crypto and forex, in light, full, non-split-adjusted and dividend-adjusted forms.
  name: Financial Modeling Prep Historical Price Full API
  phrasing_intents:
  - id: getHistoricalPrice
    intent: Get a stock's historical daily prices
    question: What were the daily open, high, low and close prices for a stock last year?
  phrasing_ops: 1
  slug: financial-modeling-prep-historical-price-full-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: 'Income statements for a company: annual, quarterly, trailing twelve month, growth and as-reported.'
  name: Financial Modeling Prep Income Statement API
  phrasing_intents:
  - id: getIncomeStatement
    intent: Get a company's income statement
    question: What were Apple's revenues and net income over the last few years?
  phrasing_ops: 1
  slug: financial-modeling-prep-income-statement-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: 'Insider trades from SEC filings: latest, search, by reporting name, transaction types, statistics and beneficial ownership.'
  name: Financial Modeling Prep Insider Trading API
  phrasing_intents:
  - id: getInsiderTrading
    intent: Get insider transactions
    question: Who is buying or selling shares in a company?
  phrasing_ops: 1
  slug: financial-modeling-prep-insider-trading-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: Company profile data by ticker symbol or CIK.
  name: Financial Modeling Prep Profile API
  phrasing_intents:
  - id: getCompanyProfile
    intent: Get a company's profile
    question: What is the full company profile for a stock ticker?
  phrasing_ops: 1
  slug: financial-modeling-prep-profile-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: Real-time quotes for stocks, indexes, commodities, crypto, forex, ETFs and mutual funds, plus aftermarket trades and quotes. Overnight Trade returns the latest overnight trade for one U.S. stock and B
  name: Financial Modeling Prep Quote API
  phrasing_intents:
  - id: getQuote
    intent: Get the latest price for a stock
    question: What is the current price of a stock?
  phrasing_ops: 1
  slug: financial-modeling-prep-quote-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: Financial ratios and key metrics for a company, by period and trailing twelve months.
  name: Financial Modeling Prep Ratios API
  phrasing_intents:
  - id: getFinancialRatios
    intent: Get a company's financial ratios
    question: What is the P/E, P/B and ROE of a company?
  phrasing_ops: 1
  slug: financial-modeling-prep-ratios-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: Search by symbol, company name, CIK, CUSIP or ISIN, screen companies, and find exchange variants.
  name: Financial Modeling Prep Search API
  phrasing_intents:
  - id: searchSymbols
    intent: Search ticker symbols
    question: How do I find the ticker symbol for a company by name?
  phrasing_ops: 1
  slug: financial-modeling-prep-search-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: 'Lists of stock symbols: all symbols, actively trading, those with financial statements, and symbol changes.'
  name: Financial Modeling Prep Stock API
  slug: financial-modeling-prep-stock-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: Analyst estimates, ratings, price targets, and grades with their history and consensus.
  name: Financial Modeling Prep Analyst API
  slug: financial-modeling-prep-analyst-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: Bulk downloads of profiles, prices, ratings, scores, statements, growth, ratios, peers and earnings surprises. Included in the Ultimate plan.
  name: Financial Modeling Prep Bulk API
  slug: financial-modeling-prep-bulk-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: Dividends, earnings, IPO and stock split calendars, with per-company history.
  name: Financial Modeling Prep Calendar API
  slug: financial-modeling-prep-calendar-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: Commitment of Traders reports, analysis and the list of available symbols.
  name: Financial Modeling Prep Commitment Of Traders API
  slug: financial-modeling-prep-commitment-of-traders-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: Company notes, peers, employee counts, market capitalization, share float, mergers and acquisitions, executives and compensation, and delisted companies.
  name: Financial Modeling Prep Company API
  slug: financial-modeling-prep-company-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: 'U.S. Senate and House financial disclosures: latest filings, trades by symbol, name or ID, member profiles, positions and net worth.'
  name: Financial Modeling Prep Congressional Trading API
  slug: financial-modeling-prep-congressional-trading-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: Reference lists of ETFs, CIKs, exchanges, sectors, industries, countries, commodities, cryptocurrencies, forex pairs and transcripts.
  name: Financial Modeling Prep Directory API
  slug: financial-modeling-prep-directory-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: Discounted cash flow valuations, levered and unlevered, with custom assumptions.
  name: Financial Modeling Prep Discounted Cash Flow API
  slug: financial-modeling-prep-discounted-cash-flow-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: Earnings call transcripts by company, year and quarter, with available dates and the latest calls.
  name: Financial Modeling Prep Earnings Transcript API
  slug: financial-modeling-prep-earnings-transcript-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: Treasury rates, economic indicators, the economic releases calendar and market risk premium.
  name: Financial Modeling Prep Economics API
  slug: financial-modeling-prep-economics-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: ESG disclosures, ratings and sector benchmarks.
  name: Financial Modeling Prep ESG API
  slug: financial-modeling-prep-esg-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: ETF and mutual fund holdings, information, country and sector weightings, asset exposure and fund disclosures.
  name: Financial Modeling Prep ETF And Mutual Funds API
  slug: financial-modeling-prep-etf-and-mutual-funds-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: Latest statement filings, financial scores, owner earnings, enterprise values, growth, 10-K report data, revenue segmentation and as-reported statements.
  name: Financial Modeling Prep Financial Statements API
  slug: financial-modeling-prep-financial-statements-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: 'Institutional ownership from Form 13F filings: extracts, filing dates, holder performance and industry breakdowns, and position summaries.'
  name: Financial Modeling Prep Form 13F API
  slug: financial-modeling-prep-form-13f-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: 'Crowdfunding and equity offering filings: latest, search and by CIK.'
  name: Financial Modeling Prep Fundraisers API
  slug: financial-modeling-prep-fundraisers-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: Index list and current and historical constituents of the S&P 500, Nasdaq and Dow Jones.
  name: Financial Modeling Prep Indexes API
  slug: financial-modeling-prep-indexes-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: Intraday price charts at 1, 5, 15 and 30 minute and 1 and 4 hour intervals. Setting allSessions=true on a stock chart merges overnight, pre-market, regular and after-hours trading into one series; ove
  name: Financial Modeling Prep Intraday Chart API
  slug: financial-modeling-prep-intraday-chart-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: Exchange opening hours and holidays.
  name: Financial Modeling Prep Market Hours API
  slug: financial-modeling-prep-market-hours-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: Sector and industry performance and price-to-earnings snapshots and history, and the biggest gainers, losers and most active stocks.
  name: Financial Modeling Prep Market Performance API
  slug: financial-modeling-prep-market-performance-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: FMP articles, general, press release, stock, crypto and forex news, latest and by symbol.
  name: Financial Modeling Prep News API
  slug: financial-modeling-prep-news-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: 'SEC filings: 8-Ks, financial filings, search by form type, symbol or CIK, company search and profiles, and industry classification.'
  name: Financial Modeling Prep SEC Filings API
  slug: financial-modeling-prep-sec-filings-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: 'Technical indicators for a symbol: simple, exponential, weighted, double and triple moving averages, RSI, standard deviation, Williams and ADX.'
  name: Financial Modeling Prep Technical Indicators API
  slug: financial-modeling-prep-technical-indicators-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: 'TipRanks analyst ratings through FMP: search, point-in-time ratings, and symbol, analyst and firm summaries.'
  name: Financial Modeling Prep Tip Ranks API
  slug: financial-modeling-prep-tipranks-api
artifact_total: 249
asyncapis:
- description: AsyncAPI 2.6 description of Financial Modeling Prep's real-time market data WebSocket surface, documented at https://site.financialmodelingprep.com/datasets/websocket and https://site.financialmodelin
  name: Financial Modeling Prep Real-Time WebSocket API
  slug: financial-modeling-prep-asyncapi
- description: Real-time market data streaming from Financial Modeling Prep. Authenticate with a login event carrying your API key, then subscribe to tickers. Derived by API Evangelist from the Websockets section th
  name: Financial Modeling Prep WebSocket API
  slug: financial-modeling-prep-websocket-asyncapi
collections:
- collection_type: postman
  name: Financial Modeling Prep Balance Sheet Statement API
  slug: postman-financial-modeling-prep-balance-sheet-statement-api
- collection_type: postman
  name: Financial Modeling Prep Cash Flow Statement API
  slug: postman-financial-modeling-prep-cash-flow-statement-api
- collection_type: postman
  name: Financial Modeling Prep Historical Price Full API
  slug: postman-financial-modeling-prep-historical-price-full-api
- collection_type: postman
  name: Financial Modeling Prep Income Statement API
  slug: postman-financial-modeling-prep-income-statement-api
- collection_type: postman
  name: Financial Modeling Prep Insider Trading API
  slug: postman-financial-modeling-prep-insider-trading-api
- collection_type: postman
  name: Financial Modeling Prep Profile API
  slug: postman-financial-modeling-prep-profile-api
- collection_type: postman
  name: Financial Modeling Prep Quote API
  slug: postman-financial-modeling-prep-quote-api
- collection_type: postman
  name: Financial Modeling Prep Ratios API
  slug: postman-financial-modeling-prep-ratios-api
- collection_type: postman
  name: Financial Modeling Prep Search API
  slug: postman-financial-modeling-prep-search-api
- collection_type: postman
  name: Financial Modeling Prep Stock API
  slug: postman-financial-modeling-prep-stock-api
- collection_type: open
  name: Financial Modeling Prep Analyst API
  slug: open-financial-modeling-prep-analyst-api
- collection_type: open
  name: Financial Modeling Prep Analyst Estimates API
  slug: open-financial-modeling-prep-analyst-estimates-api
- collection_type: open
  name: Financial Modeling Prep Balance Sheet Statement API
  slug: open-financial-modeling-prep-balance-sheet-statement-api
- collection_type: open
  name: Financial Modeling Prep Bulk API
  slug: open-financial-modeling-prep-bulk-api
- collection_type: open
  name: Financial Modeling Prep Calendar API
  slug: open-financial-modeling-prep-calendar-api
- collection_type: open
  name: Financial Modeling Prep Cash Flow Statement API
  slug: open-financial-modeling-prep-cash-flow-statement-api
- collection_type: open
  name: Financial Modeling Prep Commitment Of Traders API
  slug: open-financial-modeling-prep-commitment-of-traders-api
- collection_type: open
  name: Financial Modeling Prep Company API
  slug: open-financial-modeling-prep-company-api
- collection_type: open
  name: Financial Modeling Prep Congressional Trading API
  slug: open-financial-modeling-prep-congressional-trading-api
- collection_type: open
  name: Financial Modeling Prep Directory API
  slug: open-financial-modeling-prep-directory-api
- collection_type: open
  name: Financial Modeling Prep Discounted Cash Flow API
  slug: open-financial-modeling-prep-discounted-cash-flow-api
- collection_type: open
  name: Financial Modeling Prep Earnings Transcript API
  slug: open-financial-modeling-prep-earnings-transcript-api
- collection_type: open
  name: Financial Modeling Prep Analyst Estimates Economic Data API
  slug: open-financial-modeling-prep-economic-data-api
- collection_type: open
  name: Financial Modeling Prep Economics API
  slug: open-financial-modeling-prep-economics-api
- collection_type: open
  name: Financial Modeling Prep ESG API
  slug: open-financial-modeling-prep-esg-api
- collection_type: open
  name: Financial Modeling Prep ETF And Mutual Funds API
  slug: open-financial-modeling-prep-etf-and-mutual-funds-api
- collection_type: open
  name: Financial Modeling Prep Financial Statements API
  slug: open-financial-modeling-prep-financial-statements-api
- collection_type: open
  name: Financial Modeling Prep Form 13F API
  slug: open-financial-modeling-prep-form-13f-api
- collection_type: open
  name: Financial Modeling Prep Analyst Estimates Fundamentals API
  slug: open-financial-modeling-prep-fundamentals-api
- collection_type: open
  name: Financial Modeling Prep Fundraisers API
  slug: open-financial-modeling-prep-fundraisers-api
- collection_type: open
  name: Financial Modeling Prep Historical Price Full API
  slug: open-financial-modeling-prep-historical-price-full-api
- collection_type: open
  name: Financial Modeling Prep Income Statement API
  slug: open-financial-modeling-prep-income-statement-api
- collection_type: open
  name: Financial Modeling Prep Indexes API
  slug: open-financial-modeling-prep-indexes-api
- collection_type: open
  name: Financial Modeling Prep Insider Trading API
  slug: open-financial-modeling-prep-insider-trading-api
- collection_type: open
  name: Financial Modeling Prep Intraday Chart API
  slug: open-financial-modeling-prep-intraday-chart-api
- collection_type: open
  name: Financial Modeling Prep Market Hours API
  slug: open-financial-modeling-prep-market-hours-api
- collection_type: open
  name: Financial Modeling Prep Market Performance API
  slug: open-financial-modeling-prep-market-performance-api
- collection_type: open
  name: Financial Modeling Prep News API
  slug: open-financial-modeling-prep-news-api
- collection_type: open
  name: Financial Modeling Prep Profile API
  slug: open-financial-modeling-prep-profile-api
- collection_type: open
  name: Financial Modeling Prep Quote API
  slug: open-financial-modeling-prep-quote-api
- collection_type: open
  name: Financial Modeling Prep Analyst Estimates Quotes and Prices API
  slug: open-financial-modeling-prep-quotes-and-prices-api
- collection_type: open
  name: Financial Modeling Prep Ratios API
  slug: open-financial-modeling-prep-ratios-api
- collection_type: open
  name: Financial Modeling Prep Search API
  slug: open-financial-modeling-prep-search-api
- collection_type: open
  name: Financial Modeling Prep SEC Filings API
  slug: open-financial-modeling-prep-sec-filings-api
- collection_type: open
  name: Financial Modeling Prep Stock API
  slug: open-financial-modeling-prep-stock-api
- collection_type: open
  name: Financial Modeling Prep Technical Indicators API
  slug: open-financial-modeling-prep-technical-indicators-api
- collection_type: open
  name: Financial Modeling Prep Tip Ranks API
  slug: open-financial-modeling-prep-tipranks-api
- collection_type: open
  name: Financial Modeling Prep API
  slug: open-financial-modeling-prep
- collection_type: open
  name: Financial Modeling Prep API
  slug: open-financialmodelingprep
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.financialmodelingprep.com/
- group: build
  href: https://artifacts.apis.io/financial-modeling-prep/packages/financial-modeling-prep-packages.yml
  title: ''
  type: SDKs
  url: packages/financial-modeling-prep-packages.yml
- group: build
  href: https://artifacts.apis.io/financial-modeling-prep/packages/financial-modeling-prep-packages.yml
  title: ''
  type: Packages
  url: packages/financial-modeling-prep-packages.yml
- group: auth
  href: https://artifacts.apis.io/financial-modeling-prep/security/financial-modeling-prep-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/financial-modeling-prep-trust-center.yml
- group: other
  href: https://artifacts.apis.io/financial-modeling-prep/capabilities/financial-modeling-prep-capability-edges.yml
  title: Financial Modeling Prep Business Capability Map
  type: X-CapabilityMap
  url: capabilities/financial-modeling-prep-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/financial-modeling-prep/rules/financial-modeling-prep-rules.yml
  title: ''
  type: Spectral
  url: rules/financial-modeling-prep-rules.yml
- group: design
  href: https://artifacts.apis.io/financial-modeling-prep/rules/financial-modeling-prep-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/financial-modeling-prep-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/financial-modeling-prep/json-ld/financial-modeling-prep-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/financial-modeling-prep-context.jsonld
- group: design
  href: https://artifacts.apis.io/financial-modeling-prep/vocabulary/financial-modeling-prep-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/financial-modeling-prep-vocabulary.yml
- group: docs
  href: https://artifacts.apis.io/financial-modeling-prep/asyncapi/financial-modeling-prep-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/financial-modeling-prep-asyncapi.yml
- group: other
  href: https://artifacts.apis.io/financial-modeling-prep/hosts/financial-modeling-prep-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/financial-modeling-prep-hosts.yml
- group: build
  href: https://artifacts.apis.io/financial-modeling-prep/integrations/financial-modeling-prep-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/financial-modeling-prep-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/financial-modeling-prep/vendors/financial-modeling-prep-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/financial-modeling-prep-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://site.financialmodelingprep.com/playground
- group: start
  title: ''
  type: Login
  url: https://site.financialmodelingprep.com/login
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/financial-modeling-prep/overview
- group: agent
  href: https://artifacts.apis.io/financial-modeling-prep/agentic-access/financial-modeling-prep-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/financial-modeling-prep-agentic-access.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.financialmodelingprep.com/
- group: auth
  href: https://artifacts.apis.io/financial-modeling-prep/security/financial-modeling-prep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/financial-modeling-prep-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/financial-modeling-prep/authentication/financial-modeling-prep-authentication.yml
  title: ''
  type: Authentication
  url: authentication/financial-modeling-prep-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FinancialModelingPrep
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/financial-modeling-prep
- group: company
  href: https://site.financialmodelingprep.com/
  title: ''
  type: Website
  url: https://site.financialmodelingprep.com/?utm_source=publicapis&utm_medium=referral&utm_campaign=new-campaign&utm_content=apis-io
- group: docs
  title: ''
  type: Documentation
  url: https://site.financialmodelingprep.com/developer/docs
- group: operate
  title: ''
  type: Support
  url: https://site.financialmodelingprep.com/help-center
- group: start
  title: ''
  type: GettingStarted
  url: https://site.financialmodelingprep.com/developer/docs/quickstart
- group: start
  title: ''
  type: Signup
  url: https://site.financialmodelingprep.com/register
- group: commercial
  title: ''
  type: Pricing
  url: https://site.financialmodelingprep.com/pricing-plans
- group: company
  title: ''
  type: Blog
  url: https://site.financialmodelingprep.com/market-news
- group: docs
  title: ''
  type: APIReference
  url: https://site.financialmodelingprep.com/developer/docs
- group: operate
  title: ''
  type: Support
  url: https://site.financialmodelingprep.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://site.financialmodelingprep.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://site.financialmodelingprep.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.financialmodelingprep.com/
- group: operate
  href: https://artifacts.apis.io/financial-modeling-prep/changelog/financial-modeling-prep-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/financial-modeling-prep-changelog.yml
- group: operate
  href: https://artifacts.apis.io/financial-modeling-prep/lifecycle/financial-modeling-prep-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/financial-modeling-prep-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/financial-modeling-prep/lifecycle/financial-modeling-prep-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/financial-modeling-prep-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/financial-modeling-prep/conventions/financial-modeling-prep-conventions.yml
  title: ''
  type: Conventions
  url: conventions/financial-modeling-prep-conventions.yml
- group: design
  href: https://artifacts.apis.io/financial-modeling-prep/errors/financial-modeling-prep-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/financial-modeling-prep-problem-types.yml
- group: design
  href: https://artifacts.apis.io/financial-modeling-prep/conformance/financial-modeling-prep-conformance.yml
  title: ''
  type: Conformance
  url: conformance/financial-modeling-prep-conformance.yml
- group: agent
  href: https://artifacts.apis.io/financial-modeling-prep/well-known/financial-modeling-prep-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/financial-modeling-prep-well-known.yml
- group: agent
  href: https://artifacts.apis.io/financial-modeling-prep/llms/financial-modeling-prep-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/financial-modeling-prep-llms.txt
- group: docs
  href: https://artifacts.apis.io/financial-modeling-prep/asyncapi/financial-modeling-prep-websocket-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/financial-modeling-prep-websocket-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/financial-modeling-prep/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/financial-modeling-prep/data-model/financial-modeling-prep-data-model.yml
  title: ''
  type: DataModel
  url: data-model/financial-modeling-prep-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/financial-modeling-prep/plans/financial-modeling-prep-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/financial-modeling-prep-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/financial-modeling-prep/rate-limits/financial-modeling-prep-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/financial-modeling-prep-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/financial-modeling-prep/finops/financial-modeling-prep-finops.yml
  title: ''
  type: FinOps
  url: finops/financial-modeling-prep-finops.yml
- group: build
  href: https://artifacts.apis.io/financial-modeling-prep/collections/financial-modeling-prep.postman_collection.json
  title: ''
  type: Postman
  url: collections/financial-modeling-prep.postman_collection.json
- group: agent
  href: https://artifacts.apis.io/financial-modeling-prep/mcp/financial-modeling-prep-mcp.yml
  title: FMP MCP Server
  type: MCPServer
  url: mcp/financial-modeling-prep-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/financial-modeling-prep/terms/financial-modeling-prep-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/financial-modeling-prep-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/financial-modeling-prep/privacy/financial-modeling-prep-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/financial-modeling-prep-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/financial-modeling-prep/eligibility/financial-modeling-prep-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/financial-modeling-prep-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/financial-modeling-prep/data-license/financial-modeling-prep-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/financial-modeling-prep-data-license.yml
- group: build
  href: https://artifacts.apis.io/financial-modeling-prep/mcp/financial-modeling-prep-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/financial-modeling-prep-tool-crosswalk.yml
- group: operate
  title: Changelog
  type: ChangeLog
  url: https://site.financialmodelingprep.com/developer/docs/changelog
- group: docs
  title: MCP Server documentation
  type: Documentation
  url: https://site.financialmodelingprep.com/developer/docs/mcp-server
- group: docs
  title: API documentation (Markdown)
  type: Documentation
  url: https://site.financialmodelingprep.com/api-docs.md
- group: company
  title: Insights
  type: Blog
  url: https://site.financialmodelingprep.com/insights
- group: company
  title: FMP Adds Overnight U.S. Stock Data for 23/5 Trading
  type: Blog
  url: https://site.financialmodelingprep.com/insights/platform/fmp-adds-overnight-us-stock-data-for-trading
- group: operate
  title: FAQs
  type: FAQ
  url: https://site.financialmodelingprep.com/faqs
- group: operate
  title: ''
  type: IncidentNotification
  url: https://site.financialmodelingprep.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://site.financialmodelingprep.com/privacy-policy
created: '2025-02-24'
description: 'Financial Modeling Prep (FMP), operated by Utradea Inc. in Toronto, sells financial market data through a REST API and a hosted MCP server. It covers real-time and historical quotes, intraday and end-of-day charts, company profiles, financial statements and ratios, analyst estimates, SEC filings, insider and congressional trading, institutional 13F holdings, earnings transcripts, ETFs and mutual funds, news, and economic, crypto, forex and commodity data. In December 2026 FMP added overnight U.S. stock data for 23/5 trading: a latest overnight trade endpoint for one symbol, a batch version for up to 1,000 symbols, and intraday charts that can merge overnight, pre-market, regular and after-hours sessions. Overnight data covers stocks listed on Nasdaq, NYSE and NYSE American, excludes indexes, and is included in the Commercial and Ultimate plans at launch.'
finops:
- has_sources: true
  method: derived
  name: Financial Modeling Prep Finops
  primary_unit: subscription
  service_category: ''
  slug: financial-modeling-prep-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/financial-modeling-prep.png
json_schemas:
- name: AcquisitionOfBeneficialOwnership
  property_count: 15
  slug: financial-modeling-prep-acquisition-of-beneficial-ownership
- name: ActivelyTradingList
  property_count: 2
  slug: financial-modeling-prep-actively-trading-list
- name: AllExchangeMarketHours
  property_count: 6
  slug: financial-modeling-prep-all-exchange-market-hours
- name: AllIndustryClassification
  property_count: 7
  slug: financial-modeling-prep-all-industry-classification
- name: AnalystEstimates
  property_count: 22
  slug: financial-modeling-prep-analyst-estimates
- name: AvailableExchanges
  property_count: 6
  slug: financial-modeling-prep-available-exchanges
- name: BalanceSheet
  property_count: 61
  slug: financial-modeling-prep-balance-sheet
- name: BalanceSheetStatementAsReported
  property_count: 6
  slug: financial-modeling-prep-balance-sheet-statement-as-reported
- name: BalanceSheetStatementBulk
  property_count: 61
  slug: financial-modeling-prep-balance-sheet-statement-bulk
- name: BalanceSheetStatementGrowthBulk
  property_count: 56
  slug: financial-modeling-prep-balance-sheet-statement-growth-bulk
- name: BalanceSheetStatementGrowth
  property_count: 57
  slug: financial-modeling-prep-balance-sheet-statement-growth
- name: BalanceSheetStatementTtm
  property_count: 61
  slug: financial-modeling-prep-balance-sheet-statement-ttm
- name: BiggestGainers
  property_count: 6
  slug: financial-modeling-prep-biggest-gainers
- name: BiggestLosers
  property_count: 6
  slug: financial-modeling-prep-biggest-losers
- name: CashFlowStatementAsReported
  property_count: 6
  slug: financial-modeling-prep-cash-flow-statement-as-reported
- name: CashFlowStatementBulk
  property_count: 47
  slug: financial-modeling-prep-cash-flow-statement-bulk
- name: CashFlowStatementGrowthBulk
  property_count: 42
  slug: financial-modeling-prep-cash-flow-statement-growth-bulk
- name: CashFlowStatementGrowth
  property_count: 43
  slug: financial-modeling-prep-cash-flow-statement-growth
- name: CashFlowStatement
  property_count: 47
  slug: financial-modeling-prep-cash-flow-statement
- name: CashFlowStatementTtm
  property_count: 47
  slug: financial-modeling-prep-cash-flow-statement-ttm
- name: CikList
  property_count: 2
  slug: financial-modeling-prep-cik-list
- name: CommitmentOfTradersAnalysis
  property_count: 16
  slug: financial-modeling-prep-commitment-of-traders-analysis
- name: CommitmentOfTradersList
  property_count: 2
  slug: financial-modeling-prep-commitment-of-traders-list
- name: CommitmentOfTradersReport
  property_count: 128
  slug: financial-modeling-prep-commitment-of-traders-report
- name: CommoditiesList
  property_count: 5
  slug: financial-modeling-prep-commodities-list
- name: CompanyProfile
  property_count: 10
  slug: financial-modeling-prep-company-profile
- name: CompanyScreener
  property_count: 16
  slug: financial-modeling-prep-company-screener
- name: CrowdfundingOfferingsLatest
  property_count: 48
  slug: financial-modeling-prep-crowdfunding-offerings-latest
- name: CrowdfundingOfferings
  property_count: 48
  slug: financial-modeling-prep-crowdfunding-offerings
- name: CrowdfundingOfferingsSearch
  property_count: 3
  slug: financial-modeling-prep-crowdfunding-offerings-search
- name: CryptocurrencyList
  property_count: 6
  slug: financial-modeling-prep-cryptocurrency-list
- name: CustomDiscountedCashFlow
  property_count: 47
  slug: financial-modeling-prep-custom-discounted-cash-flow
- name: CustomLeveredDiscountedCashFlow
  property_count: 34
  slug: financial-modeling-prep-custom-levered-discounted-cash-flow
- name: DelistedCompanies
  property_count: 5
  slug: financial-modeling-prep-delisted-companies
- name: DiscountedCashFlow
  property_count: 4
  slug: financial-modeling-prep-discounted-cash-flow
- name: DividendsCalendar
  property_count: 9
  slug: financial-modeling-prep-dividends-calendar
- name: Dividends
  property_count: 9
  slug: financial-modeling-prep-dividends
- name: DowjonesConstituent
  property_count: 8
  slug: financial-modeling-prep-dowjones-constituent
- name: EarningCallTranscriptDates
  property_count: 3
  slug: financial-modeling-prep-earning-call-transcript-dates
- name: EarningCallTranscriptLatest
  property_count: 4
  slug: financial-modeling-prep-earning-call-transcript-latest
- name: EarningCallTranscript
  property_count: 5
  slug: financial-modeling-prep-earning-call-transcript
- name: Earnings
  property_count: 7
  slug: financial-modeling-prep-earnings
- name: EarningsTranscriptList
  property_count: 3
  slug: financial-modeling-prep-earnings-transcript-list
- name: EconomicCalendar
  property_count: 11
  slug: financial-modeling-prep-economic-calendar
- name: EmployeeCount
  property_count: 9
  slug: financial-modeling-prep-employee-count
- name: EsgBenchmark
  property_count: 7
  slug: financial-modeling-prep-esg-benchmark
- name: EsgDisclosures
  property_count: 11
  slug: financial-modeling-prep-esg-disclosures
- name: EsgRatings
  property_count: 7
  slug: financial-modeling-prep-esg-ratings
- name: EtfAssetExposure
  property_count: 5
  slug: financial-modeling-prep-etf-asset-exposure
- name: EtfHoldings
  property_count: 9
  slug: financial-modeling-prep-etf-holdings
- name: EtfInfo
  property_count: 19
  slug: financial-modeling-prep-etf-info
- name: ExchangeMarketHours
  property_count: 6
  slug: financial-modeling-prep-exchange-market-hours
- name: FinancialGrowth
  property_count: 44
  slug: financial-modeling-prep-financial-growth
- name: FinancialRatios
  property_count: 66
  slug: financial-modeling-prep-financial-ratios
- name: FinancialReportsJson
  property_count: 70
  slug: financial-modeling-prep-financial-reports-json
- name: FinancialReportsXlsx
  property_count: 70
  slug: financial-modeling-prep-financial-reports-xlsx
- name: FinancialScores
  property_count: 11
  slug: financial-modeling-prep-financial-scores
- name: FinancialStatementSymbolList
  property_count: 4
  slug: financial-modeling-prep-financial-statement-symbol-list
- name: ForexList
  property_count: 5
  slug: financial-modeling-prep-forex-list
- name: FundraisingLatest
  property_count: 43
  slug: financial-modeling-prep-fundraising-latest
- name: Fundraising
  property_count: 43
  slug: financial-modeling-prep-fundraising
- name: FundraisingSearch
  property_count: 3
  slug: financial-modeling-prep-fundraising-search
- name: FundsDisclosureHoldersLatest
  property_count: 7
  slug: financial-modeling-prep-funds-disclosure-holders-latest
- name: FundsDisclosureHoldersSearch
  property_count: 13
  slug: financial-modeling-prep-funds-disclosure-holders-search
- name: FundsDisclosure
  property_count: 23
  slug: financial-modeling-prep-funds-disclosure
- name: GovernanceExecutiveCompensation
  property_count: 15
  slug: financial-modeling-prep-governance-executive-compensation
- name: GradesHistorical
  property_count: 7
  slug: financial-modeling-prep-grades-historical
- name: Grades
  property_count: 6
  slug: financial-modeling-prep-grades
- name: HistoricalChart15min
  property_count: 6
  slug: financial-modeling-prep-historical-chart15min
- name: HistoricalChart1hour
  property_count: 6
  slug: financial-modeling-prep-historical-chart1hour
- name: HistoricalChart1min
  property_count: 6
  slug: financial-modeling-prep-historical-chart1min
- name: HistoricalChart30min
  property_count: 6
  slug: financial-modeling-prep-historical-chart30min
- name: HistoricalChart4hour
  property_count: 6
  slug: financial-modeling-prep-historical-chart4hour
- name: HistoricalChart5min
  property_count: 6
  slug: financial-modeling-prep-historical-chart5min
- name: HistoricalDowjonesConstituent
  property_count: 9
  slug: financial-modeling-prep-historical-dowjones-constituent
- name: HistoricalEmployeeCount
  property_count: 9
  slug: financial-modeling-prep-historical-employee-count
- name: HistoricalNasdaqConstituent
  property_count: 9
  slug: financial-modeling-prep-historical-nasdaq-constituent
- name: HistoricalPriceResponse
  property_count: 2
  slug: financial-modeling-prep-historical-price-response
- name: HistoricalSp500Constituent
  property_count: 9
  slug: financial-modeling-prep-historical-sp500-constituent
- name: HolidaysByExchange
  property_count: 7
  slug: financial-modeling-prep-holidays-by-exchange
- name: HouseLatest
  property_count: 16
  slug: financial-modeling-prep-house-latest
- name: HouseTradesById
  property_count: 16
  slug: financial-modeling-prep-house-trades-by-id
- name: HouseTrades
  property_count: 16
  slug: financial-modeling-prep-house-trades
- name: IncomeStatement
  property_count: 9
  slug: financial-modeling-prep-income-statement
- name: InsiderTradingLatest
  property_count: 16
  slug: financial-modeling-prep-insider-trading-latest
- name: InsiderTradingReportingName
  property_count: 2
  slug: financial-modeling-prep-insider-trading-reporting-name
- name: InsiderTrading
  property_count: 16
  slug: financial-modeling-prep-insider-trading
- name: InsiderTradingStatistics
  property_count: 13
  slug: financial-modeling-prep-insider-trading-statistics
- name: InsiderTradingTransactionType
  property_count: 1
  slug: financial-modeling-prep-insider-trading-transaction-type
- name: InstitutionalOwnershipExtractAnalyticsHolder
  property_count: 39
  slug: financial-modeling-prep-institutional-ownership-extract-analytics-holder
- name: InstitutionalOwnershipExtract
  property_count: 14
  slug: financial-modeling-prep-institutional-ownership-extract
- name: InstitutionalOwnershipHolderIndustryBreakdown
  property_count: 12
  slug: financial-modeling-prep-institutional-ownership-holder-industry-breakdown
- name: InstitutionalOwnershipHolderPerformanceSummary
  property_count: 33
  slug: financial-modeling-prep-institutional-ownership-holder-performance-summary
- name: InstitutionalOwnershipLatest
  property_count: 8
  slug: financial-modeling-prep-institutional-ownership-latest
- name: InstitutionalOwnershipSymbolPositionsSummary
  property_count: 36
  slug: financial-modeling-prep-institutional-ownership-symbol-positions-summary
- name: IposCalendar
  property_count: 10
  slug: financial-modeling-prep-ipos-calendar
- name: IposDisclosure
  property_count: 7
  slug: financial-modeling-prep-ipos-disclosure
- name: IposProspectus
  property_count: 13
  slug: financial-modeling-prep-ipos-prospectus
- name: KeyMetrics
  property_count: 47
  slug: financial-modeling-prep-key-metrics
- name: KeyMetricsTtmBulk
  property_count: 43
  slug: financial-modeling-prep-key-metrics-ttm-bulk
- name: KeyMetricsTtm
  property_count: 43
  slug: financial-modeling-prep-key-metrics-ttm
- name: LeveredDiscountedCashFlow
  property_count: 4
  slug: financial-modeling-prep-levered-discounted-cash-flow
- name: MarketRiskPremium
  property_count: 4
  slug: financial-modeling-prep-market-risk-premium
- name: MergersAcquisitionsLatest
  property_count: 9
  slug: financial-modeling-prep-mergers-acquisitions-latest
- name: MergersAcquisitionsSearch
  property_count: 9
  slug: financial-modeling-prep-mergers-acquisitions-search
- name: NasdaqConstituent
  property_count: 8
  slug: financial-modeling-prep-nasdaq-constituent
- name: NewsCryptoLatest
  property_count: 8
  slug: financial-modeling-prep-news-crypto-latest
- name: NewsCrypto
  property_count: 8
  slug: financial-modeling-prep-news-crypto
- name: NewsForexLatest
  property_count: 8
  slug: financial-modeling-prep-news-forex-latest
- name: NewsForex
  property_count: 8
  slug: financial-modeling-prep-news-forex
- name: NewsPressReleasesLatest
  property_count: 8
  slug: financial-modeling-prep-news-press-releases-latest
- name: NewsPressReleases
  property_count: 8
  slug: financial-modeling-prep-news-press-releases
- name: PriceTargetSummary
  property_count: 10
  slug: financial-modeling-prep-price-target-summary
- name: Quote
  property_count: 20
  slug: financial-modeling-prep-quote
- name: RatingsHistorical
  property_count: 10
  slug: financial-modeling-prep-ratings-historical
- name: RatingsSnapshot
  property_count: 9
  slug: financial-modeling-prep-ratings-snapshot
- name: RatiosTtmBulk
  property_count: 60
  slug: financial-modeling-prep-ratios-ttm-bulk
- name: RatiosTtm
  property_count: 62
  slug: financial-modeling-prep-ratios-ttm
- name: RevenueGeographicSegmentation
  property_count: 6
  slug: financial-modeling-prep-revenue-geographic-segmentation
- name: RevenueProductSegmentation
  property_count: 6
  slug: financial-modeling-prep-revenue-product-segmentation
- name: SearchCik
  property_count: 6
  slug: financial-modeling-prep-search-cik
- name: SearchCusip
  property_count: 4
  slug: financial-modeling-prep-search-cusip
- name: SearchExchangeVariants
  property_count: 36
  slug: financial-modeling-prep-search-exchange-variants
- name: SearchName
  property_count: 5
  slug: financial-modeling-prep-search-name
- name: SecFilingsCompanySearchCik
  property_count: 7
  slug: financial-modeling-prep-sec-filings-company-search-cik
- name: SecFilingsCompanySearchName
  property_count: 7
  slug: financial-modeling-prep-sec-filings-company-search-name
- name: SecFilingsFinancials
  property_count: 8
  slug: financial-modeling-prep-sec-filings-financials
- name: SecFilings8k
  property_count: 8
  slug: financial-modeling-prep-sec-filings8k
- name: SecProfile
  property_count: 35
  slug: financial-modeling-prep-sec-profile
- name: SenateNetWorthAggregated
  property_count: 17
  slug: financial-modeling-prep-senate-net-worth-aggregated
- name: SenateNetWorth
  property_count: 17
  slug: financial-modeling-prep-senate-net-worth
- name: Sp500Constituent
  property_count: 8
  slug: financial-modeling-prep-sp500-constituent
- name: StockSymbol
  property_count: 2
  slug: financial-modeling-prep-stock-symbol
- name: SymbolChange
  property_count: 4
  slug: financial-modeling-prep-symbol-change
- name: SymbolSearchResult
  property_count: 5
  slug: financial-modeling-prep-symbol-search-result
- name: TechnicalIndicatorsAdx
  property_count: 7
  slug: financial-modeling-prep-technical-indicators-adx
- name: TechnicalIndicatorsDema
  property_count: 7
  slug: financial-modeling-prep-technical-indicators-dema
- name: TechnicalIndicatorsEma
  property_count: 7
  slug: financial-modeling-prep-technical-indicators-ema
- name: TechnicalIndicatorsStandarddeviation
  property_count: 7
  slug: financial-modeling-prep-technical-indicators-standarddeviation
- name: TechnicalIndicatorsTema
  property_count: 7
  slug: financial-modeling-prep-technical-indicators-tema
- name: TechnicalIndicatorsWilliams
  property_count: 7
  slug: financial-modeling-prep-technical-indicators-williams
- name: TipranksAnalystSummary
  property_count: 15
  slug: financial-modeling-prep-tipranks-analyst-summary
- name: TipranksFirmSummary
  property_count: 15
  slug: financial-modeling-prep-tipranks-firm-summary
- name: TipranksPitAnalyst
  property_count: 16
  slug: financial-modeling-prep-tipranks-pit-analyst
- name: TipranksPitSymbol
  property_count: 16
  slug: financial-modeling-prep-tipranks-pit-symbol
- name: TipranksSearch
  property_count: 13
  slug: financial-modeling-prep-tipranks-search
- name: TipranksSymbolSummary
  property_count: 15
  slug: financial-modeling-prep-tipranks-symbol-summary
- name: TreasuryRates
  property_count: 13
  slug: financial-modeling-prep-treasury-rates
jsonld:
- class_count: 120
  name: Financial Modeling Prep Context
  property_count: 878
  slug: financial-modeling-prep-context
layout: provider
mcp_servers:
- description: Official hosted FMP MCP server at https://financialmodelingprep.com/mcp (Streamable HTTP; API key or OAuth). An anonymous call on 2026-12-24 answered 401 with protected-resource metadata.
  name: FMP MCP Server
  slug: financial-modeling-prep
modified: '2026-12-24'
name: Financial Modeling Prep
nav: Providers
network: true
overview: 'Financial Modeling Prep is listed with 33 APIs on the [APIs.io](https://apis.io/) network, including Balance Sheet Statement API, Cash Flow Statement API, Historical Price Full API, and 30 more. Tagged areas include Financial Data, Market Data, Stocks, Quotes, and Fundamentals.


  The Financial Modeling Prep catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Financial Modeling Prep''s developer surface includes sandbox, authentication, documentation, support, getting-started guide, signup flow, pricing, and 56 more developer resources.'
plans:
- name: Financial Modeling Prep Plans Pricing
  plan_count: 5
  slug: financial-modeling-prep-plans-pricing
- name: Financial Modeling Prep Price Estimates
  plan_count: 0
  slug: financial-modeling-prep-price-estimates
random_paper: 29
rate_limits:
- limit_count: 9
  name: Financial Modeling Prep Rate Limits
  slug: financial-modeling-prep-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Financial Modeling Prep — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: financial-modeling-prep-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Financial Modeling Prep API Rules
  rule_count: 65
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 9
  slug: financial-modeling-prep-rules
score:
  band: strong
  composite: 64.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.22
      facet: regulatory
      mean: 20.6
      score: 35.4
      weight: 0.15
    base: 61.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.21
  coverage:
    artifact_dirs: 47
    catalog_earned: 92.8
    catalog_earned_first_party: 24.0
    catalog_gap: 22.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -6.4
  facets:
    access_clarity: 93.6
    contract_governance: 35.6
    contract_quality: 37.4
    developer_ergonomics: 63.4
    discoverability: 80.0
    operational_transparency: 69.0
  previous_composite: 70.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 34
      marker_coverage: 100.0
      total: 34
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 35.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: falling
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/financial-modeling-prep/financial-modeling-prep-2026-08-17T080057.png
security:
- kind: authentication
  name: Financial Modeling Prep Authentication
  slug: financial-modeling-prep-authentication
  summary_line: apiKey · 4 schemes
- kind: domain-security
  name: Financial Modeling Prep Domain Security
  slug: financial-modeling-prep-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Financial Modeling Prep Trust Center
  slug: financial-modeling-prep-trust-center
  summary_line: SOC 2
skill_count: 5
skills:
- name: review-company-fundamentals
  slug: financial-modeling-prep-company-fundamentals
  url: https://artifacts.apis.io/financial-modeling-prep/skills/financial-modeling-prep-company-fundamentals.md
- name: get-quote
  slug: financial-modeling-prep-get-quote
  url: https://artifacts.apis.io/financial-modeling-prep/skills/financial-modeling-prep-get-quote.md
- name: screen-insider-trading
  slug: financial-modeling-prep-insider-trading-screen
  url: https://artifacts.apis.io/financial-modeling-prep/skills/financial-modeling-prep-insider-trading-screen.md
- name: track-overnight-trading
  slug: financial-modeling-prep-overnight-trading
  url: https://artifacts.apis.io/financial-modeling-prep/skills/financial-modeling-prep-overnight-trading.md
- name: look-up-a-quote-and-price-history
  slug: financial-modeling-prep-quote-and-history
  url: https://artifacts.apis.io/financial-modeling-prep/skills/financial-modeling-prep-quote-and-history.md
slug: financial-modeling-prep
tags:
- Financial Data
- Market Data
- Stocks
- Quotes
- Fundamentals
- Financial Statements
- Historical
- Real-Time
- Overnight Trading
- MCP
- ETFs
- SEC Filings
- Economic Data
website: https://site.financialmodelingprep.com/
---
