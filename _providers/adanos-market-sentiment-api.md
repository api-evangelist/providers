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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Adanos Market Sentiment API Agentic Access
  operation_count: 69
  slug: adanos-market-sentiment-api-agentic-access
  summary_line: 69 operations · 2 acting
api_count: 7
apis:
- baseURL: https://api.adanos.com
  baseurl_source: declared
  conformant_ops: 6
  description: Operational health and freshness checks. Useful for monitoring, not required for normal client integrations.
  name: Adanos Market Sentiment API Health Check API
  phrasing_intents:
  - id: getHealth
    intent: Check Reddit stock data collection
    question: Is the Reddit stock data collection currently running?
  - id: getRedditCryptoHealth
    intent: Check Reddit crypto data collection
    question: Is the Reddit crypto data collection up?
  - id: getXHealth
    intent: Check X/Twitter data collection
    question: Is the X/Twitter stock data collection running?
  - id: getPolymarketHealth
    intent: Check Polymarket data collection
    question: Is the Polymarket data collection working?
  - id: getNewsHealth
    intent: Check news data collection
    question: Is the financial news data collection running?
  - id: getRootHealth
    intent: Check health of all data platforms
    question: Is every data collection platform up?
  phrasing_ops: 6
  slug: adanos-market-sentiment-api-health-check-api
- baseURL: https://api.adanos.com
  baseurl_source: declared
  description: Prediction-market based stock sentiment and attention from Polymarket prices, trades, liquidity and orderbook signals. Metrics are market-centric rather than mention-based.
  name: Adanos Market Sentiment API Polymarket Stocks API
  phrasing_intents:
  - id: getPolymarketTrendingStocks
    intent: List stocks with the most Polymarket prediction-market buzz
    question: Which stocks are showing the strongest prediction-market activity right now?
  - id: getPolymarketTrendingSectors
    intent: List sectors with the most Polymarket prediction-market buzz
    question: Which sectors are seeing the most prediction-market activity?
  - id: getPolymarketTrendingCountries
    intent: Rank countries by Polymarket prediction market activity
    question: Which countries have the most Polymarket activity on prediction markets?
  - id: getPolymarketStock
    intent: Get Polymarket sentiment for one stock
    question: What is the Polymarket sentiment on a specific stock?
  - id: getPolymarketMarketSentiment
    intent: Get overall Polymarket stock sentiment
    question: What is the overall sentiment across all stock-related Polymarket activity?
  - id: comparePolymarketStocks
    intent: Compare Polymarket activity for several stocks
    question: How do a few stocks compare in Polymarket prediction-market activity?
  - id: searchPolymarketStocks
    intent: Search stocks and ETFs by name or ticker
    question: How do I find a stock by its company name or listing symbol?
  - id: getPolymarketStats
    intent: Get Polymarket stock dataset coverage statistics
    question: How much Polymarket stock activity is indexed in the dataset?
  phrasing_ops: 9
  slug: adanos-market-sentiment-api-polymarket-stocks-api
- baseURL: https://api.adanos.com
  baseurl_source: declared
  description: Retail stock discussion data from Reddit. Start with `/trending`, then drill into `/stock/{ticker}` or build watchlists with `/compare`.
  name: Adanos Market Sentiment API Reddit Stocks API
  phrasing_intents:
  - id: getTrendingStocks
    intent: List stocks with the strongest Reddit buzz
    question: Which stocks are getting the most Reddit discussion right now?
  - id: getTrendingSectors
    intent: List sectors with the strongest Reddit buzz
    question: What sectors are seeing the most Reddit discussion?
  - id: getTrendingCountries
    intent: List countries with the strongest Reddit stock buzz
    question: Which countries have the most Reddit discussion about stocks?
  - id: getStockSentiment
    intent: Get Reddit sentiment for a stock
    question: What is the Reddit sentiment on Tesla right now?
  - id: getRedditMarketSentiment
    intent: Get overall Reddit market sentiment
    question: What is the overall Reddit sentiment on the stock market today?
  - id: getStockExplanation
    intent: Explain why a stock is trending on Reddit
    question: Why is GameStop trending on Reddit right now?
  - id: compareStocks
    intent: Compare Reddit sentiment across stocks
    question: How do Tesla and Nvidia compare on Reddit sentiment?
  - id: searchStocks
    intent: Search stocks by ticker or company name
    question: Can I find a stock by its company name or alias?
  phrasing_ops: 10
  slug: adanos-market-sentiment-api-reddit-stocks-api
- baseURL: https://api.adanos.com
  baseurl_source: declared
  description: Fast-moving stock attention from X/Twitter cashtags and tweet engagement, useful for momentum discovery and validation.
  name: Adanos Market Sentiment API X/Twitter Stocks API
  phrasing_intents:
  - id: getXTrendingStocks
    intent: List stocks with the most X/Twitter buzz
    question: Which stocks are getting the most discussion on X right now?
  - id: getXTrendingSectors
    intent: List sectors with the most X/Twitter buzz
    question: Which sectors are trending most on X?
  - id: getXTrendingCountries
    intent: List countries with the most X/Twitter stock buzz
    question: Which countries are showing the most X/Twitter discussion about stocks?
  - id: getXStockSentiment
    intent: Get X/Twitter sentiment for one stock
    question: What are people saying about Tesla on X right now?
  - id: getXMarketSentiment
    intent: Get overall X/Twitter market sentiment
    question: What is the overall sentiment on X about the stock market?
  - id: getXStockExplanation
    intent: Explain why a stock is trending on X
    question: Why is a particular stock trending on X?
  - id: compareXStocks
    intent: Compare X/Twitter metrics for several stocks
    question: How do Tesla, Nvidia and AMD compare on X/Twitter?
  - id: searchXStocks
    intent: Search stocks by ticker or company name on X
    question: How do I find a stock's ticker or company name on X?
  phrasing_ops: 10
  slug: adanos-market-sentiment-api-x-twitter-stocks-api
- baseURL: https://api.adanos.com
  baseurl_source: declared
  description: Scores the sentiment of financial text you send, such as a headline or a sentence about a company. Uses Adanos News Sentiment 5.5. Professional plan.
  name: Adanos Market Sentiment API Finance Sentiment API
  phrasing_intents:
  - id: analyzeSentimentText
    intent: Analyze sentiment of a financial headline
    question: How do I score the sentiment of a news headline?
  - id: analyzeSentimentText
    intent: Score sentiment in financial headline text
    question: How do I get a sentiment score for a news headline?
  phrasing_ops: 2
  slug: adanos-market-sentiment-api-finance-sentiment-api
- baseURL: https://api.adanos.com
  baseurl_source: declared
  description: Editorial/news sentiment with source breadth. Use `source` on supported endpoints to isolate a publisher or canonical source id.
  name: Adanos Market Sentiment API News Stocks API
  phrasing_intents:
  - id: getNewsTrendingStocks
    intent: Find stocks with the most news coverage
    question: Which stocks are trending hardest in the news right now?
  - id: getNewsTrendingSectors
    intent: Find trending sectors
    question: Which sectors are getting the most news coverage?
  - id: getNewsTrendingCountries
    intent: Find trending countries
    question: Which countries are trending in the news coverage?
  - id: getNewsStockSentiment
    intent: Get news sentiment for one stock
    question: What is the news sentiment for a particular company?
  - id: getNewsMarketSentiment
    intent: Get overall market news sentiment
    question: What is the overall market sentiment across all tracked stocks?
  - id: getNewsStockExplanation
    intent: Explain why a stock is trending
    question: Why is a particular stock trending in the news?
  - id: compareNewsStocks
    intent: Compare several stocks side by side
    question: How do I compare news sentiment for a watchlist of stocks side by side?
  - id: searchNewsStocks
    intent: Search stocks by name or ticker
    question: Can I search for stocks by company name or ticker?
  phrasing_ops: 19
  slug: adanos-market-sentiment-api-news-stocks-api
- baseURL: https://api.adanos.com
  baseurl_source: declared
  description: Token discussion from posts and comments in crypto subreddits. It mirrors Reddit Stocks, with `/token/{symbol}` in place of `/stock/{ticker}` and without the sector, country and AI explanation endpoin
  name: Adanos Market Sentiment API Reddit Crypto API
  phrasing_intents:
  - id: getRedditCryptoTrending
    intent: List trending crypto tokens on Reddit
    question: Which crypto tokens are trending most on Reddit right now?
  - id: getRedditCryptoToken
    intent: Get Reddit sentiment for one crypto token
    question: What are the Reddit mentions and sentiment for Bitcoin?
  - id: getRedditCryptoMarketSentiment
    intent: Get overall Reddit crypto market sentiment
    question: Is Reddit crypto discussion more active than usual right now?
  - id: compareRedditCryptoTokens
    intent: Compare Reddit sentiment across crypto tokens
    question: How do Bitcoin, Ethereum and Solana compare on Reddit?
  - id: searchRedditCrypto
    intent: Search crypto assets by symbol or name
    question: How do I find a crypto token by its name or alias?
  - id: getRedditCryptoStats
    intent: Get Reddit crypto dataset statistics
    question: How many Reddit mentions and distinct crypto symbols does the dataset cover?
  - id: getRedditCryptoTokenMentions
    intent: Get raw Reddit mentions for a crypto token
    question: Can I get the raw Reddit post and comment snippets mentioning a token?
  - id: getRedditCryptoTrending
    intent: List trending crypto tokens (legacy path)
    question: Which crypto tokens are trending most on Reddit using the legacy /trending path?
  phrasing_ops: 13
  slug: adanos-market-sentiment-api-reddit-crypto-api
artifact_total: 55
common:
- group: agent
  href: https://artifacts.apis.io/adanos-market-sentiment-api/agentic-access/adanos-market-sentiment-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adanos-market-sentiment-api-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/adanos-market-sentiment-api/finops/adanos-market-sentiment-api-finops.yml
  title: ''
  type: FinOps
  url: finops/adanos-market-sentiment-api-finops.yml
- group: design
  href: https://artifacts.apis.io/adanos-market-sentiment-api/rules/adanos-market-sentiment-api-rules.yml
  title: ''
  type: Spectral
  url: rules/adanos-market-sentiment-api-rules.yml
- group: design
  href: https://artifacts.apis.io/adanos-market-sentiment-api/json-ld/adanos-market-sentiment-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/adanos-market-sentiment-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/adanos-market-sentiment-api/vocabulary/adanos-market-sentiment-api-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/adanos-market-sentiment-api-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/adanos-market-sentiment-api/scopes/adanos-market-sentiment-api-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/adanos-market-sentiment-api-scopes.yml
- group: agent
  href: https://artifacts.apis.io/adanos-market-sentiment-api/llms/adanos-market-sentiment-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adanos-market-sentiment-api-llms.txt
- group: other
  href: https://artifacts.apis.io/adanos-market-sentiment-api/hosts/adanos-market-sentiment-api-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adanos-market-sentiment-api-hosts.yml
- group: build
  href: https://artifacts.apis.io/adanos-market-sentiment-api/integrations/adanos-market-sentiment-api-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/adanos-market-sentiment-api-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/adanos-market-sentiment-api/vendors/adanos-market-sentiment-api-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adanos-market-sentiment-api-vendors.yml
- group: other
  href: https://artifacts.apis.io/adanos-market-sentiment-api/capabilities/adanos-market-sentiment-api-capability-edges.yml
  title: Adanos Market Sentiment API Business Capability Map
  type: CapabilityMap
  url: capabilities/adanos-market-sentiment-api-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://adanos.com
- group: auth
  href: https://artifacts.apis.io/adanos-market-sentiment-api/security/adanos-market-sentiment-api-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/adanos-market-sentiment-api-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/adanos-market-sentiment-api/security/adanos-market-sentiment-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adanos-market-sentiment-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/adanos-market-sentiment-api/authentication/adanos-market-sentiment-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adanos-market-sentiment-api-authentication.yml
- group: build
  href: https://artifacts.apis.io/adanos-market-sentiment-api/packages/adanos-market-sentiment-api-packages.yml
  title: ''
  type: Packages
  url: packages/adanos-market-sentiment-api-packages.yml
- group: build
  href: https://artifacts.apis.io/adanos-market-sentiment-api/packages/adanos-market-sentiment-api-packages.yml
  title: ''
  type: SDKs
  url: packages/adanos-market-sentiment-api-packages.yml
- group: build
  href: https://artifacts.apis.io/adanos-market-sentiment-api/cli/adanos-market-sentiment-api-cli.yml
  title: ''
  type: CLI
  url: cli/adanos-market-sentiment-api-cli.yml
- group: agent
  href: https://artifacts.apis.io/adanos-market-sentiment-api/well-known/adanos-market-sentiment-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adanos-market-sentiment-api-well-known.yml
- group: auth
  href: https://artifacts.apis.io/adanos-market-sentiment-api/well-known/adanos-market-sentiment-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/adanos-market-sentiment-api-security.txt
- group: auth
  href: https://artifacts.apis.io/adanos-market-sentiment-api/security/adanos-market-sentiment-api-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/adanos-market-sentiment-api-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/adanos-market-sentiment-api/conformance/adanos-market-sentiment-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adanos-market-sentiment-api-conformance.yml
- group: design
  href: https://artifacts.apis.io/adanos-market-sentiment-api/errors/adanos-market-sentiment-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adanos-market-sentiment-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/adanos-market-sentiment-api/lifecycle/adanos-market-sentiment-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/adanos-market-sentiment-api-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.adanos.com/
- group: operate
  href: https://artifacts.apis.io/adanos-market-sentiment-api/lifecycle/adanos-market-sentiment-api-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/adanos-market-sentiment-api-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/adanos-market-sentiment-api/conventions/adanos-market-sentiment-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adanos-market-sentiment-api-conventions.yml
- group: operate
  href: https://artifacts.apis.io/adanos-market-sentiment-api/changelog/adanos-market-sentiment-api-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/adanos-market-sentiment-api-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/adanos-market-sentiment-api/plans/adanos-market-sentiment-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adanos-market-sentiment-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/adanos-market-sentiment-api/rate-limits/adanos-market-sentiment-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adanos-market-sentiment-api-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/adanos-market-sentiment-api/data-model/adanos-market-sentiment-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adanos-market-sentiment-api-data-model.yml
- group: design
  href: https://artifacts.apis.io/adanos-market-sentiment-api/components/adanos-market-sentiment-api-components.yml
  title: ''
  type: Components
  url: components/adanos-market-sentiment-api-components.yml
- group: agent
  href: https://artifacts.apis.io/adanos-market-sentiment-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/adanos-market-sentiment-api/overlays/adanos-market-sentiment-api-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adanos-market-sentiment-api-openapi-overlay.yaml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adanos-software
- group: commercial
  title: ''
  type: Pricing
  url: https://adanos.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://adanos.com/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adanos.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adanos.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://adanos.com/contact
- group: company
  title: ''
  type: Blog
  url: https://adanos.com/insights/
- group: docs
  title: ''
  type: APIReference
  url: https://api.adanos.com/docs
- group: commercial
  href: https://artifacts.apis.io/adanos-market-sentiment-api/terms/adanos-market-sentiment-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adanos-market-sentiment-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adanos-market-sentiment-api/privacy/adanos-market-sentiment-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adanos-market-sentiment-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adanos-market-sentiment-api/eligibility/adanos-market-sentiment-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adanos-market-sentiment-api-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/adanos-market-sentiment-api/ai-preferences/adanos-market-sentiment-api-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/adanos-market-sentiment-api-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/adanos-market-sentiment-api/data-license/adanos-market-sentiment-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adanos-market-sentiment-api-data-license.yml
- group: agent
  title: Adanos MCP Server
  type: MCPServer
  url: https://adanos.com/mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/adanos-software/adanos-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/adanos-software/adanos-market-sentiment-skill
created: '2026-07-17'
description: Key-authenticated REST/JSON API for financial market sentiment analytics across Reddit, X.com, news, and Polymarket, plus stock news and crypto sentiment. Provides Buzz Score, Trend Detection, and directional Sentiment signals for traders, fintech, quant/research teams, and AI agents.
finops:
- has_sources: true
  method: derived
  name: Adanos Market Sentiment API Finops
  primary_unit: subscription
  service_category: ''
  slug: adanos-market-sentiment-api-finops
  template: false
json_schemas:
- name: CryptoCompareResponse
  property_count: 2
  slug: adanos-market-sentiment-api-crypto-compare-response
- name: CryptoHealthResponse
  property_count: 7
  slug: adanos-market-sentiment-api-crypto-health-response
- name: CryptoMarketSentimentResponse
  property_count: 15
  slug: adanos-market-sentiment-api-crypto-market-sentiment-response
- name: CryptoRawMentionsResponse
  property_count: 4
  slug: adanos-market-sentiment-api-crypto-raw-mentions-response
- name: CryptoSearchResponse
  property_count: 4
  slug: adanos-market-sentiment-api-crypto-search-response
- name: CryptoTokenSentiment
  property_count: 19
  slug: adanos-market-sentiment-api-crypto-token-sentiment
- name: CryptoTrendingToken
  property_count: 12
  slug: adanos-market-sentiment-api-crypto-trending-token
- name: HealthResponse
  property_count: 7
  slug: adanos-market-sentiment-api-health-response
- name: NewsMarketSentimentResponse
  property_count: 14
  slug: adanos-market-sentiment-api-news-market-sentiment-response
- name: NewsStockSentiment
  property_count: 17
  slug: adanos-market-sentiment-api-news-stock-sentiment
- name: NewsTrendingCountry
  property_count: 11
  slug: adanos-market-sentiment-api-news-trending-country
- name: NewsTrendingSector
  property_count: 11
  slug: adanos-market-sentiment-api-news-trending-sector
- name: NewsTrendingStock
  property_count: 10
  slug: adanos-market-sentiment-api-news-trending-stock
- name: PolymarketHealthResponse
  property_count: 7
  slug: adanos-market-sentiment-api-polymarket-health-response
- name: PolymarketMarketSentimentResponse
  property_count: 16
  slug: adanos-market-sentiment-api-polymarket-market-sentiment-response
- name: PolymarketStatsResponse
  property_count: 9
  slug: adanos-market-sentiment-api-polymarket-stats-response
- name: PolymarketStockDetailResponse
  property_count: 20
  slug: adanos-market-sentiment-api-polymarket-stock-detail-response
- name: PolymarketTrendingCountry
  property_count: 14
  slug: adanos-market-sentiment-api-polymarket-trending-country
- name: PolymarketTrendingSector
  property_count: 14
  slug: adanos-market-sentiment-api-polymarket-trending-sector
- name: PolymarketTrendingStock
  property_count: 13
  slug: adanos-market-sentiment-api-polymarket-trending-stock
- name: RedditMarketSentimentResponse
  property_count: 15
  slug: adanos-market-sentiment-api-reddit-market-sentiment-response
- name: RootHealthResponse
  property_count: 5
  slug: adanos-market-sentiment-api-root-health-response
- name: SentimentAnalyzeRequest
  property_count: 1
  slug: adanos-market-sentiment-api-sentiment-analyze-request
- name: SentimentAnalyzeResponse
  property_count: 4
  slug: adanos-market-sentiment-api-sentiment-analyze-response
- name: StockExplanationResponse
  property_count: 6
  slug: adanos-market-sentiment-api-stock-explanation-response
- name: StockSentiment
  property_count: 19
  slug: adanos-market-sentiment-api-stock-sentiment
- name: TrendingCountry
  property_count: 12
  slug: adanos-market-sentiment-api-trending-country
- name: TrendingSector
  property_count: 12
  slug: adanos-market-sentiment-api-trending-sector
- name: TrendingStock
  property_count: 12
  slug: adanos-market-sentiment-api-trending-stock
- name: XHealthResponse
  property_count: 7
  slug: adanos-market-sentiment-api-xhealth-response
- name: XMarketSentimentResponse
  property_count: 15
  slug: adanos-market-sentiment-api-xmarket-sentiment-response
- name: XStockDetailResponse
  property_count: 18
  slug: adanos-market-sentiment-api-xstock-detail-response
- name: XTrendingCountry
  property_count: 12
  slug: adanos-market-sentiment-api-xtrending-country
- name: XTrendingSector
  property_count: 12
  slug: adanos-market-sentiment-api-xtrending-sector
- name: XTrendingStock
  property_count: 11
  slug: adanos-market-sentiment-api-xtrending-stock
jsonld:
- class_count: 113
  name: Adanos Market Sentiment Api Context
  property_count: 175
  slug: adanos-market-sentiment-api-context
layout: provider
mcp_servers:
- description: Remote MCP server (announced 2026-11-17, https://adanos.com/insights/blog/adanos-mcp-server/); works with Claude, ChatGPT and Cursor; sign in with an Adanos account, Free plan included. Confirmed by A
  name: Adanos MCP Server
  slug: adanos-mcp-server
modified: '2026-11-25'
name: Adanos Market Sentiment API
nav: Providers
network: true
overview: 'Adanos Market Sentiment API publishes 7 API contracts indexed on the [APIs.io](https://apis.io/) network, including Health Check API, Polymarket Stocks API, Reddit Stocks API, and 4 more. Tagged areas include Markets, Sentiment, Stocks, Cryptocurrency, and Finance.


  The Adanos Market Sentiment API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Adanos Market Sentiment API''s developer surface includes authentication, CLI, changelog, pricing, signup flow, support, engineering blog, and 43 more developer resources.'
plans:
- name: Adanos Market Sentiment API Plans Pricing
  plan_count: 6
  slug: adanos-market-sentiment-api-plans-pricing
- name: Adanos Market Sentiment API Price Estimates
  plan_count: 0
  slug: adanos-market-sentiment-api-price-estimates
random_paper: 26
rate_limits:
- limit_count: 6
  name: Adanos Market Sentiment API Rate Limits
  slug: adanos-market-sentiment-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 125
  extends:
  - spectral:oas
  name: Adanos Market Sentiment API API Rules
  rule_count: 84
  severity_counts:
    error: 70
    hint: 0
    info: 1
    warn: 13
  slug: adanos-market-sentiment-api-rules
scopes:
- name: Adanos Market Sentiment API Scopes
  scope_count: 2
  slug: adanos-market-sentiment-api-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 69.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.25
      facet: regulatory
      mean: 20.6
      score: 42.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.09
  coverage:
    artifact_dirs: 46
    catalog_earned: 90.8
    catalog_earned_first_party: 24.0
    catalog_gap: 24.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 74.9
    developer_ergonomics: 58.1
    discoverability: 76.7
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 69.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 85.7
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 42.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/adanos-market-sentiment-api/adanos-market-sentiment-api-2026-07-25T181547.png
security:
- kind: authentication
  name: Adanos Market Sentiment API Authentication
  slug: adanos-market-sentiment-api-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Adanos Market Sentiment API Domain Security
  slug: adanos-market-sentiment-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Adanos Market Sentiment API Vulnerability Disclosure
  slug: adanos-market-sentiment-api-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: adanos-market-sentiment
  slug: adanos-market-sentiment
slug: adanos-market-sentiment-api
tags:
- Markets
- Sentiment
- Stocks
- Cryptocurrency
- Finance
- Trading
- Social Data
- News
- Prediction Markets
- Reddit
- X / Twitter
- Polymarket
- AI Agents
- REST API
- OpenAPI
- llms.txt
- Agent Skills
website: https://adanos.com
---
