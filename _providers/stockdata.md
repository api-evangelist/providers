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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 28.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: StockData Agentic Access
  operation_count: 16
  slug: stockdata-agentic-access
  summary_line: 16 operations
api_count: 1
apis:
- baseURL: https://api.stockdata.org/v1
  baseurl_source: declared
  description: Entity search and metadata
  name: StockData Entities API
  phrasing_intents:
  - id: searchEntities
    intent: Search financial entities by symbol or name
    question: How do I find the stock ticker for a company by its name?
  - id: listEntityTypes
    intent: List supported entity types
    question: Which entity types are supported, like stocks, ETFs and currencies?
  - id: listIndustries
    intent: List supported industries
    question: What industries can I filter entities by?
  phrasing_ops: 3
  slug: stockdata-entities-api
- baseURL: https://api.stockdata.org/v1
  baseurl_source: declared
  description: Global financial news with sentiment analysis
  name: StockData News API
  phrasing_intents:
  - id: getFinancialNews
    intent: Get global financial news with sentiment
    question: What is the latest sentiment on Tesla and Apple from global news?
  - id: getSimilarNews
    intent: Find articles similar to one
    question: Which articles are most similar to a news story I already read?
  - id: getNewsByUuid
    intent: Retrieve a news article by UUID
    question: How do I fetch one specific news article when I have its UUID?
  - id: getNewsStatsIntraday
    intent: Get intraday news sentiment for entities
    question: How has sentiment on a stock changed minute by minute today?
  - id: getNewsStatsAggregation
    intent: Get best and worst news-performing entities
    question: Which stocks had the best and worst sentiment in the news yesterday?
  - id: getTrendingEntities
    intent: Find trending entities by news volume and sentiment
    question: What stocks are trending up or down in the news right now?
  - id: getNewsSources
    intent: List news sources available for filtering
    question: Which news outlets feed the financial news API?
  phrasing_ops: 7
  slug: stockdata-news-api
- baseURL: https://api.stockdata.org/v1
  baseurl_source: declared
  description: Real-time and historical stock market price data
  name: StockData Stock Data API
  phrasing_intents:
  - id: getStockQuote
    intent: Get real-time stock prices
    question: What is the current price of Apple stock?
  - id: getIntradayAdjusted
    intent: Get split-adjusted intraday data
    question: Can I get minute-by-minute adjusted prices for a stock over a date range?
  - id: getIntradayRaw
    intent: Get raw intraday data
    question: Can I get raw intraday OHLCV data without split adjustments?
  - id: getEndOfDayData
    intent: Get end-of-day historical data
    question: Can I get historical daily prices adjusted for splits?
  - id: getStockSplits
    intent: Get historical stock split records
    question: What stock splits has Tesla had in the past?
  - id: getStockDividends
    intent: Get historical dividend payments
    question: What dividends has Microsoft paid over the years?
  phrasing_ops: 6
  slug: stockdata-stock-data-api
artifact_total: 28
collections:
- collection_type: postman
  name: StockData Entities API
  slug: postman-stockdata-entities-api
- collection_type: postman
  name: StockData Entities News API
  slug: postman-stockdata-news-api
- collection_type: postman
  name: StockData Entities Stock Data API
  slug: postman-stockdata-stock-data-api
- collection_type: open
  name: StockData Entities API
  slug: open-stockdata-entities-api
- collection_type: open
  name: StockData Entities News API
  slug: open-stockdata-news-api
- collection_type: open
  name: StockData Entities Stock Data API
  slug: open-stockdata-stock-data-api
- collection_type: open
  name: StockData API
  slug: open-stockdata
common:
- group: commercial
  href: https://artifacts.apis.io/stockdata/finops/stockdata-finops.yml
  title: ''
  type: FinOps
  url: finops/stockdata-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/stockdata/overview
- group: agent
  href: https://artifacts.apis.io/stockdata/agentic-access/stockdata-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stockdata-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/stockdata/security/stockdata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stockdata-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/stockdata/authentication/stockdata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stockdata-authentication.yml
- group: agent
  href: https://artifacts.apis.io/stockdata/mcp/stockdata-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/stockdata-mcp.yml
- group: agent
  href: https://artifacts.apis.io/stockdata/llms/stockdata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stockdata-llms.txt
- group: design
  href: https://artifacts.apis.io/stockdata/conventions/stockdata-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stockdata-conventions.yml
- group: design
  href: https://artifacts.apis.io/stockdata/errors/stockdata-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stockdata-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stockdata/conformance/stockdata-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stockdata-conformance.yml
- group: design
  href: https://artifacts.apis.io/stockdata/lifecycle/stockdata-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stockdata-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/stockdata/data-model/stockdata-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stockdata-data-model.yml
- group: agent
  href: https://artifacts.apis.io/stockdata/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stockdata/vocabulary/stockdata-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stockdata-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/stockdata/rate-limits/stockdata-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stockdata-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stockdata/plans/stockdata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stockdata-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stockdata/rules/stockdata-rules.yml
  title: ''
  type: SpectralRules
  url: rules/stockdata-rules.yml
- group: docs
  href: https://artifacts.apis.io/stockdata/json-schema/stockdata-quote-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/stockdata-quote-schema.json
- group: docs
  href: https://artifacts.apis.io/stockdata/json-schema/stockdata-news-article-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/stockdata-news-article-schema.json
- group: design
  href: https://artifacts.apis.io/stockdata/json-structure/stockdata-quote-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/stockdata-quote-structure.json
- group: design
  href: https://artifacts.apis.io/stockdata/json-ld/stockdata-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/stockdata-context.jsonld
- group: build
  href: https://artifacts.apis.io/stockdata/examples/stockdata-get-stock-quote-example.json
  title: ''
  type: Examples
  url: examples/stockdata-get-stock-quote-example.json
- group: build
  href: https://artifacts.apis.io/stockdata/examples/stockdata-get-financial-news-example.json
  title: ''
  type: Examples
  url: examples/stockdata-get-financial-news-example.json
- group: build
  href: https://artifacts.apis.io/stockdata/collections/stockdata.postman_collection.json
  title: ''
  type: PostmanCollection
  url: collections/stockdata.postman_collection.json
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stockdata-org
- group: start
  title: ''
  type: Portal
  url: https://www.stockdata.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.stockdata.org/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://www.stockdata.org/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://www.stockdata.org/documentation#introduction
- group: operate
  title: ''
  type: Support
  url: https://www.stockdata.org/contact
- group: start
  title: ''
  type: Signup
  url: https://www.stockdata.org/register
- group: start
  title: ''
  type: Login
  url: https://www.stockdata.org/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stockdata.org/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stockdata.org/privacy
- group: company
  title: ''
  type: Website
  url: https://www.stockdata.org/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.stockdata.org/pricing
- group: commercial
  href: https://artifacts.apis.io/stockdata/terms/stockdata-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stockdata-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stockdata/privacy/stockdata-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stockdata-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stockdata/eligibility/stockdata-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stockdata-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/stockdata/ai-preferences/stockdata-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/stockdata-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/stockdata/data-license/stockdata-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stockdata-data-license.yml
created: '2025-02-24'
description: StockData.org provides real-time, intraday, and historical stock, forex, and cryptocurrency data along with global financial news and sentiment analysis. The REST API delivers market data for US-listed stocks including OHLCV data, splits, dividends, and entity-level news sentiment from 5,000+ sources in 30+ languages.
examples:
- key_count: 2
  name: StockData Get Financial News Example
  slug: stockdata-get-financial-news-example
- key_count: 2
  name: StockData Get Stock Quote Example
  slug: stockdata-get-stock-quote-example
finops:
- has_sources: true
  method: derived
  name: StockData Finops
  primary_unit: subscription
  service_category: ''
  slug: stockdata-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stockdata.png
json_schemas:
- name: StockData News Article
  property_count: 12
  slug: stockdata-news-article
- name: StockData Quote
  property_count: 16
  slug: stockdata-quote
json_structures:
- name: StockData Quote Structure
  property_count: 0
  slug: stockdata-quote-structure
jsonld:
- class_count: 39
  name: Stockdata Context
  property_count: 0
  slug: stockdata-context
layout: provider
modified: '2026-07-22'
name: StockData
nav: Providers
network: true
overview: 'StockData publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Entities API, News API, and Stock Data API. Tagged areas include Finance, Financial Data, Stock Market, Market Data, and News.


  The StockData catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  StockData''s developer surface includes authentication, code examples, developer portal, documentation, API reference, getting-started guide, support, and 34 more developer resources.'
plans:
- name: StockData Plans Pricing
  plan_count: 10
  slug: stockdata-plans-pricing
- name: StockData Price Estimates
  plan_count: 0
  slug: stockdata-price-estimates
random_paper: 38
rate_limits:
- limit_count: 6
  name: StockData Rate Limits
  slug: stockdata-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: StockData — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: stockdata-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: StockData API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 0
    info: 2
    warn: 3
  slug: stockdata-rules
score:
  band: strong
  composite: 58.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.6
      score: 24.0
      weight: 0.15
    base: 58.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.58
  coverage:
    artifact_dirs: 38
    catalog_earned: 81.0
    catalog_earned_first_party: 24.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 64.2
    developer_ergonomics: 56.4
    discoverability: 66.1
    operational_transparency: 28.6
  previous_composite: 58.6
  provenance:
    agentic_access: derived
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
screenshot: https://apis.io/screenshots/stockdata/stockdata-2026-06-20T194552.png
security:
- kind: authentication
  name: StockData Authentication
  slug: stockdata-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: StockData Domain Security
  slug: stockdata-domain-security
  summary_line: TLSv1.3 · DNSSEC
skill_count: 3
skills:
- name: Discover entities and build symbol filters
  slug: stockdata-entity-discovery
  url: https://artifacts.apis.io/stockdata/skills/stockdata-entity-discovery.md
- name: Monitor financial news and sentiment for a watchlist
  slug: stockdata-news-sentiment-monitor
  url: https://artifacts.apis.io/stockdata/skills/stockdata-news-sentiment-monitor.md
- name: Get quotes and price history for US-listed stocks
  slug: stockdata-quote-and-history
  url: https://artifacts.apis.io/stockdata/skills/stockdata-quote-and-history.md
slug: stockdata
tags:
- Finance
- Financial Data
- Stock Market
- Market Data
- News
- Sentiment Analysis
website: https://www.stockdata.org/
---
