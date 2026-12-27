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
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: RavenPack Agentic Access
  operation_count: 31
  slug: bigdata-agentic-access
  summary_line: 31 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.bigdata.com/
  baseurl_source: declared
  description: Analyst estimates and ratings including analyst ratings, estimates, target prices, and earnings surprises
  name: RavenPack Analyst Estimates API
  phrasing_intents:
  - id: query_analyst_estimates_v1_analyst_estimates_query_post
    intent: Get analyst estimates for a stock
    question: What does each analyst forecast for a company's revenue and EPS?
  - id: query_analyst_ratings_v1_analyst_ratings_query_post
    intent: Get analyst ratings and recommendations
    question: How many analysts rate a stock a buy versus a sell?
  - id: query_latest_surprise_v1_latest_surprise_query_post
    intent: Get the latest earnings surprise
    question: Did a company beat, miss or meet its earnings estimates last quarter?
  - id: query_target_price_v1_target_price_query_post
    intent: Get analyst target prices
    question: What is the analyst consensus target price for a stock?
  phrasing_ops: 4
  slug: bigdata-analyst-estimates-api
- baseURL: https://api.bigdata.com/
  baseurl_source: declared
  description: Company information and events including company profile and events calendar
  name: RavenPack Company & Events API
  phrasing_intents:
  - id: query_company_profile_v1_company_profile_query_post
    intent: Get a company's profile
    question: What is the CEO and market cap of a company?
  - id: query_company_screener_v1_company_screener_query_post
    intent: Screen stocks and funds
    question: Which stocks have a high dividend yield?
  - id: query_events_calendar_v1_events_calendar_query_post
    intent: Get corporate events
    question: When is a company's next earnings call?
  - id: query_esg_performance_score_v1_esg_performance_score__post
    intent: Get a company's ESG score
    question: How sustainable is a company's ESG performance?
  - id: query_economic_calendar_v1_economic_calendar_query__post
    intent: Get scheduled economic releases
    question: What inflation and employment data is scheduled for next week?
  phrasing_ops: 5
  slug: bigdata-company-events-api
- baseURL: https://api.bigdata.com/
  baseurl_source: declared
  description: Financial statements and ratios including balance sheet, income statement, cash flow statement, key metrics TTM, and company ratios TTM
  name: RavenPack Financials & Ratios API
  phrasing_intents:
  - id: query_balance_sheet_v1_balance_sheet_query_post
    intent: Get a company's balance sheet
    question: What are a company's assets, liabilities and equity over time?
  - id: query_cash_flow_statement_v1_cash_flow_statement_query_post
    intent: Get a company's cash flow statement
    question: How much cash did a company generate from operations, investing and financing?
  - id: query_company_ratios_ttm_v1_company_ratios_ttm_query_post
    intent: Get a company's trailing twelve-month ratios
    question: What revenue, expenses and profitability ratios does a company report for the last twelve months?
  - id: query_income_statement_v1_income_statement_query_post
    intent: Get a company's income statement
    question: What were a company's revenue and expenses over time?
  - id: query_key_metrics_TTM_v1_key_metrics_ttm_query_post
    intent: Get a company's trailing twelve-month key metrics
    question: What profitability, capital efficiency and liquidity metrics does a company report for the last year?
  - id: query_company_revenue_geographic_v1_company_revenue_geographic_segments_query_post
    intent: Get a company's revenue by geography
    question: How much revenue does a company make in each region?
  - id: query_company_revenue_product_v1_company_revenue_product_segments_query_post
    intent: Get a company's revenue by product
    question: Which products drive a company's revenue?
  phrasing_ops: 7
  slug: bigdata-financials-ratios-api
- baseURL: https://api.bigdata.com/
  baseurl_source: declared
  description: 'Bond reference data: the bonds a company has issued and their terms'
  name: RavenPack Fixed Income API
  phrasing_intents:
  - id: query_bonds_by_issuer_v1_fixed_income_corporate_issuer_query__post
    intent: List a company's issued bonds
    question: What bonds has a company issued, with their ISIN and maturity?
  - id: query_bond_by_isin_v1_fixed_income_corporate_isin_query__post
    intent: Look up bonds by ISIN
    question: What are the terms of a bond given its ISIN?
  phrasing_ops: 2
  slug: bigdata-fixed-income-api
- baseURL: https://api.bigdata.com/
  baseurl_source: declared
  description: Institutional fund holdings from SEC 13F filings including fund holdings and stock fund holdings
  name: RavenPack Fund Holdings API
  phrasing_intents:
  - id: Holdings_v1_holdings_funds_stocks_post
    intent: Get a fund's disclosed holdings
    question: How many stocks does a fund hold according to its 13F filings?
  - id: Stock_Funds_Holdings_v1_holdings_stocks_funds_post
    intent: Find funds holding a stock
    question: Which institutional funds hold a particular stock?
  - id: Fund_Position_Signals_v1_holdings_funds_trends__post
    intent: See hedge fund position trends
    question: Where are hedge funds increasing or reducing positions on stocks?
  phrasing_ops: 3
  slug: bigdata-fund-holdings-api
- baseURL: https://api.bigdata.com/
  baseurl_source: declared
  description: Market data endpoints including intraday prices, daily prices, price changes, and real-time quotes
  name: RavenPack Market Data API
  phrasing_intents:
  - id: query_daily_prices_v1_price_daily_query_post
    intent: Get daily historical prices and volume
    question: Can I pull daily open, high, low, close and volume for a stock over a date range?
  - id: query_intraday_prices_v1_price_intraday_query_post
    intent: Get intraday prices at an interval
    question: Can I get minute-by-minute prices for a stock over a session?
  - id: query_aftermarket_v1_price_aftermarket_query_post
    intent: Get after-hours trade and quote data
    question: What were the latest after-hours trades and quotes for a stock?
  - id: query_dividends_v1_dividends_query_post
    intent: Get historical and upcoming dividends
    question: What dividends have been paid and declared for a stock?
  - id: query_price_changes_v1_price_changes_query_post
    intent: Track percentage price changes
    question: How much has a stock's price changed in a day, month or year?
  - id: query_company_quote_v1_quote_query_post
    intent: Get real-time quotes for an asset
    question: What is the current price and volume of a stock right now?
  - id: query_entity_sentiment_v1_entity_sentiment__post
    intent: Get daily sentiment for an entity
    question: How is sentiment trending for a company over a date range?
  phrasing_ops: 7
  slug: bigdata-market-data-api
- baseURL: https://api.bigdata.com/
  baseurl_source: declared
  description: Private company data including profile, headquarters, funding totals and valuation
  name: RavenPack Private Markets API
  phrasing_intents:
  - id: Private_Company_Overview_v1_private_companies_query_post
    intent: Get an overview of private companies
    question: What has a private company raised and what was it last valued at?
  - id: Private_Company_Funding_Rounds_v1_funding_rounds_query_post
    intent: List a private company's funding rounds
    question: When did a private company raise each of its funding rounds and how much?
  - id: Private_Company_People_v1_private_company_people_query_post
    intent: List a private company's people
    question: Who holds or has held a position at a private company?
  phrasing_ops: 3
  slug: bigdata-private-markets-api
artifact_total: 52
common:
- group: other
  href: https://artifacts.apis.io/bigdata/capabilities/bigdata-capability-edges.yml
  title: RavenPack Business Capability Map
  type: CapabilityMap
  url: capabilities/bigdata-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/bigdata/well-known/bigdata-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bigdata-status-security.txt
- group: start
  title: ''
  type: Login
  url: https://app.bigdata.com/login
- group: agent
  href: https://artifacts.apis.io/bigdata/agentic-access/bigdata-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bigdata-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/bigdata/rate-limits/bigdata-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bigdata-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bigdata/plans/bigdata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bigdata-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bigdata/rules/bigdata-rules.yml
  title: ''
  type: Spectral
  url: rules/bigdata-rules.yml
- group: design
  href: https://artifacts.apis.io/bigdata/json-ld/bigdata-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bigdata-context.jsonld
- group: design
  href: https://artifacts.apis.io/bigdata/vocabulary/bigdata-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bigdata-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bigdata/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bigdata/data-model/bigdata-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bigdata-data-model.yml
- group: operate
  href: https://artifacts.apis.io/bigdata/changelog/bigdata-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bigdata-changelog.yml
- group: design
  href: https://artifacts.apis.io/bigdata/errors/bigdata-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bigdata-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bigdata/conformance/bigdata-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bigdata-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bigdata/llms/bigdata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bigdata-llms.txt
- group: other
  href: https://artifacts.apis.io/bigdata/a2a/bigdata-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/bigdata-a2a.yml
- group: agent
  href: https://artifacts.apis.io/bigdata/well-known/bigdata-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bigdata-well-known.yml
- group: other
  href: https://artifacts.apis.io/bigdata/hosts/bigdata-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bigdata-hosts.yml
- group: other
  href: https://artifacts.apis.io/bigdata/vendors/bigdata-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bigdata-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bigdata.com/terms-and-conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bigdata.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bigdata.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.bigdata.com/release-notes/api_changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.bigdata.com\
- group: auth
  href: https://artifacts.apis.io/bigdata/authentication/bigdata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bigdata-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bigdata/security/bigdata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bigdata-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bigdata.com/
- group: docs
  title: ''
  type: Documentation
  url: https://bigdata.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://bigdata.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://bigdata.com/how-it-works
- group: commercial
  title: ''
  type: Pricing
  url: https://bigdata.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://bigdata.com/blog
- group: commercial
  href: https://artifacts.apis.io/bigdata/terms/bigdata-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bigdata-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bigdata/privacy/bigdata-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bigdata-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bigdata/eligibility/bigdata-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bigdata-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bigdata/ai-preferences/bigdata-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bigdata-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bigdata/data-license/bigdata-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bigdata-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.bigdata.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.bigdata.com/.well-known/skills/index.json
created: '2026-10-19'
description: RavenPack provides AI-driven analytics and data solutions for finance, delivering real-time insights, sentiment analysis, and predictive modeling to help firms make data‑driven decisions across markets, risk, and strategy. The platform aggregates news, social media, and alternative data, transforming it into structured, searchable signals for investors, traders, and analysts.
finops:
- has_sources: true
  method: derived
  name: RavenPack Finops
  primary_unit: ''
  service_category: ''
  slug: bigdata-finops
  template: true
image: https://framerusercontent.com/images/VrOQfwdVdsAIUHQ1aYd2eKd1ICM.webp
json_schemas:
- name: AftermarketResponse
  property_count: 5
  slug: bigdata-aftermarket-response
- name: AnalystRatingsResponse
  property_count: 5
  slug: bigdata-analyst-ratings-response
- name: BondByIsinQuery
  property_count: 1
  slug: bigdata-bond-by-isin-query
- name: BondByIsinResponse
  property_count: 5
  slug: bigdata-bond-by-isin-response
- name: BondsByIssuerQuery
  property_count: 3
  slug: bigdata-bonds-by-issuer-query
- name: BondsByIssuerResponse
  property_count: 6
  slug: bigdata-bonds-by-issuer-response
- name: CompanyRatiosTTMResponse
  property_count: 5
  slug: bigdata-company-ratios-ttmresponse
- name: DailyPricesResponse
  property_count: 5
  slug: bigdata-daily-prices-response
- name: DividendsResponse
  property_count: 5
  slug: bigdata-dividends-response
- name: EconomicCalendarQuery
  property_count: 5
  slug: bigdata-economic-calendar-query
- name: EconomicCalendarResponse
  property_count: 5
  slug: bigdata-economic-calendar-response
- name: EventsCalendarQuery
  property_count: 8
  slug: bigdata-events-calendar-query
- name: EventsCalendarResponse
  property_count: 7
  slug: bigdata-events-calendar-response
- name: IntradayPricesQuery
  property_count: 3
  slug: bigdata-intraday-prices-query
- name: IntradayPricesResponse
  property_count: 5
  slug: bigdata-intraday-prices-response
- name: KeyMetricsTTMResponse
  property_count: 5
  slug: bigdata-key-metrics-ttmresponse
- name: LatestSurpriseQuery
  property_count: 1
  slug: bigdata-latest-surprise-query
- name: LatestSurpriseResponse
  property_count: 5
  slug: bigdata-latest-surprise-response
- name: PublicAnalystEstimatesQuery
  property_count: 3
  slug: bigdata-public-analyst-estimates-query
- name: PublicAnalystEstimatesResponse
  property_count: 5
  slug: bigdata-public-analyst-estimates-response
- name: PublicCashFlowResponse
  property_count: 5
  slug: bigdata-public-cash-flow-response
- name: PublicCompanyProfileResponse
  property_count: 4
  slug: bigdata-public-company-profile-response
- name: PublicCompanyRevenueGeographicResponse
  property_count: 5
  slug: bigdata-public-company-revenue-geographic-response
- name: PublicCompanyRevenueProductResponse
  property_count: 5
  slug: bigdata-public-company-revenue-product-response
- name: PublicFundingRoundsQuery
  property_count: 3
  slug: bigdata-public-funding-rounds-query
- name: PublicFundingRoundsResponse
  property_count: 6
  slug: bigdata-public-funding-rounds-response
- name: PublicGetHoldingsOverviewResponse
  property_count: 5
  slug: bigdata-public-get-holdings-overview-response
- name: PublicIncomeStatementResponse
  property_count: 5
  slug: bigdata-public-income-statement-response
- name: PublicPeopleQuery
  property_count: 3
  slug: bigdata-public-people-query
- name: PublicPeopleResponse
  property_count: 6
  slug: bigdata-public-people-response
- name: PublicPrivateCompanyOverviewQuery
  property_count: 1
  slug: bigdata-public-private-company-overview-query
- name: PublicPrivateCompanyOverviewResponse
  property_count: 5
  slug: bigdata-public-private-company-overview-response
- name: PublicTargetPriceResponse
  property_count: 5
  slug: bigdata-public-target-price-response
- name: TimeSeriesSentimentResponse
  property_count: 5
  slug: bigdata-time-series-sentiment-response
jsonld:
- class_count: 120
  name: Bigdata Context
  property_count: 298
  slug: bigdata-context
layout: provider
modified: '2026-10-19'
name: RavenPack
nav: Providers
network: true
overview: 'RavenPack publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Analyst Estimates API, Company & Events API, Financials & Ratios API, and 4 more. Tagged areas include Company, Finance, Artificial Intelligence, Data Analytics, and Market Insights.


  The RavenPack catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RavenPack''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 32 more developer resources.'
plans:
- name: RavenPack Plans Pricing
  plan_count: 2
  slug: bigdata-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: RavenPack Rate Limits
  slug: bigdata-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: RavenPack API Rules
  rule_count: 49
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 7
  slug: bigdata-rules
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.84
  coverage:
    artifact_dirs: 41
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 72.9
    developer_ergonomics: 48.3
    discoverability: 83.9
    operational_transparency: 57.1
  previous_composite: 60.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bigdata/bigdata-2026-11-03T121713.png
security:
- kind: authentication
  name: RavenPack Authentication
  slug: bigdata-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: RavenPack Domain Security
  slug: bigdata-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: bigdata-company-profile-and-events
  slug: bigdata-company-profile-and-events
  url: https://artifacts.apis.io/bigdata/skills/bigdata-company-profile-and-events.md
- name: bigdata-fetch-financial-statements
  slug: bigdata-fetch-financial-statements
  url: https://artifacts.apis.io/bigdata/skills/bigdata-fetch-financial-statements.md
- name: bigdata-fetch-market-data
  slug: bigdata-fetch-market-data
  url: https://artifacts.apis.io/bigdata/skills/bigdata-fetch-market-data.md
slug: bigdata
tags:
- Company
- Finance
- Artificial Intelligence
- Data Analytics
- Market Insights
website: https://bigdata.com/
---
