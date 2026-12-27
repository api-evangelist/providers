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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 37.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://bitculator.com/api/v1
  baseurl_source: declared
  description: Price-alarm CRUD — the same alarms the web app manages. Alarms consume the key owner's alarm inventory balance, are TARGET-type on coins only, and an above/below vs current-value guard blocks alarms t
  name: Bitculator Alarms API
  phrasing_intents:
  - id: listAlarms
    intent: List price alert alarms
    question: Which price alerts have triggered?
  - id: createAnAlarm
    intent: Set a price alarm
    question: How do I get an alert when a coin's price hits a target?
  - id: deleteAnAlarm
    intent: Delete a price alarm
    question: Can I remove an alarm I no longer need?
  phrasing_ops: 3
  slug: bitculator-alarms-api
- baseURL: https://bitculator.com/api/v1
  baseurl_source: declared
  description: 'Server-side financial calculators mirroring the web tools: DCA, profit/loss and loan (which read cached market data), plus stateless compound-interest and staking math.'
  name: Bitculator Calculators API
  phrasing_intents:
  - id: dCACalculator
    intent: Dollar-cost average a coin over time
    question: How much would I have made buying a coin every day over its history?
  - id: profitLossCalculator
    intent: Backtest a buy-then-sell over history
    question: What would a buy-and-sell of a coin between two dates have returned?
  - id: compoundInterestCalculator
    intent: Project a compound interest account
    question: How much will $10,000 grow at 7% compounded monthly over 20 years?
  - id: loanVsSellCalculator
    intent: Compare borrowing against selling crypto
    question: Is it better to borrow against my crypto or sell it to raise cash?
  - id: stakingRewardsCalculator
    intent: Project staking rewards math
    question: How much would I earn staking an asset at a given APY?
  phrasing_ops: 5
  slug: bitculator-calculators-api
- baseURL: https://bitculator.com/api/v1
  baseurl_source: declared
  description: 'Ranked coin and token market data: paginated listings, single-coin detail, movers (gainers/losers), recently-added, trending, and per-coin time series. Prices, marketcap and supply are decimal STRINGS'
  name: Bitculator Coins API
  phrasing_intents:
  - id: listCoins
    intent: List all coins ranked by price
    question: Which coins are ranked highest by price?
  - id: recentlyAddedCoins
    intent: List newly added coins
    question: Which coins were added most recently?
  - id: topGainers
    intent: List coins with the biggest price gains over a period
    question: Which coins gained the most over the last 24 hours?
  - id: topLosers
    intent: List coins with the biggest price losses over a period
    question: Which coins dropped the most in value over the past 7 days?
  - id: trendingCoins
    intent: List coins with the most views right now
    question: Which coins are trending most right now?
  - id: getCoinDetail
    intent: Get the full profile of one coin
    question: What is the full profile of a coin, including its supply and exchanges?
  - id: candleHistory
    intent: Get OHLC and volume history for a coin
    question: Can I get hourly candle history for a coin?
  - id: marketcapHistory
    intent: Get marketcap history for a coin
    question: Can I get a daily marketcap series for a coin?
  phrasing_ops: 9
  slug: bitculator-coins-api
- baseURL: https://bitculator.com/api/v1
  baseurl_source: declared
  description: Convert between any two active assets (crypto AND fiat), and list the currencies usable as conversion legs. Values are decimal strings. Fiat FX rates refresh ~twice daily; crypto rates ~every minute.
  name: Bitculator Conversion API
  phrasing_intents:
  - id: convertBetweenAssets
    intent: Convert between assets
    question: How do I convert Bitcoin into US dollars and Euros at the same time?
  - id: listFiatCurrencies
    intent: List active fiat currencies with USD rates
    question: Which fiat currencies are supported for conversion, and what is their USD rate?
  - id: listConversionRates
    intent: List conversion rates for active assets
    question: What are the normalized USD values for the top coins and tokens?
  phrasing_ops: 3
  slug: bitculator-conversion-api
- baseURL: https://bitculator.com/api/v1
  baseurl_source: declared
  description: 'Editorial articles — published (ACTIVE) only. `locale` picks the content language with per-field English fallback (the payload reports which `locale` actually won). Articles can be filtered by tag or '
  name: Bitculator Editorial API
  phrasing_intents:
  - id: coinVideos
    intent: List a coin's curated videos
    question: What videos are curated for a coin on its page?
  - id: coinInsightTimeline
    intent: Get a coin's insight timeline
    question: What insights has a coin had over time?
  - id: listArticles
    intent: List published articles
    question: What articles are published on Bitculator?
  - id: getAnArticle
    intent: Get a published article
    question: What does a published article say?
  - id: submitArticleFeedback
    intent: Rate an article helpful
    question: Can I tell Bitculator whether an article was helpful?
  - id: getAVideo
    intent: Get a curated video
    question: What are the details of one curated video?
  - id: listInsights
    intent: List AI-generated market insights
    question: What AI-generated market insights are available?
  - id: getAnInsight
    intent: Get an AI-generated insight
    question: What does one AI insight say?
  phrasing_ops: 8
  slug: bitculator-editorial-api
- baseURL: https://bitculator.com/api/v1
  baseurl_source: declared
  description: Exchange rankings, detail, trust scores, time series and per-exchange market/coin listings. Volumes are USD. There is no CEX/DEX column — `type` is derived from the exchange taxonomy, so it can be "ce
  name: Bitculator Exchanges API
  phrasing_intents:
  - id: listExchanges
    intent: List ranked exchanges
    question: Which exchanges rank highest by 24h volume?
  - id: getExchangeDetail
    intent: Get an exchange's profile
    question: When was a given exchange established and where is it based?
  - id: getExchangeTrustScore
    intent: Get an exchange's trust score
    question: How trustworthy is a particular exchange according to its trust score?
  - id: exchangeHistory
    intent: Get an exchange's volume history
    question: How has an exchange's volume changed over time?
  - id: exchangeSparkline
    intent: Get an exchange's volume sparkline
    question: What has an exchange's volume looked like over the last 7 days?
  - id: exchangeMarkets
    intent: List an exchange's markets
    question: Which spot, futures and options markets does an exchange list?
  - id: exchangeCoins
    intent: List coins listed on an exchange
    question: Which coins are listed on a given exchange?
  phrasing_ops: 7
  slug: bitculator-exchanges-api
- baseURL: https://bitculator.com/api/v1
  baseurl_source: declared
  description: Market-wide aggregates — total marketcap and volume, asset/exchange/pair/market counts, BTC/ETH dominance with a rank-based top-3, the market Fear & Greed reading, plus a top-100 heatmap and marketcap
  name: Bitculator Global Market API
  phrasing_intents:
  - id: globalMarketSnapshot
    intent: Get a global market overview
    question: What is the total crypto market cap and 24-hour volume right now?
  - id: marketHeatmap
    intent: View the top-100 crypto heatmap
    question: Which crypto assets rank top 100 by market cap?
  - id: globalMarketcapVolumeHistory
    intent: Get global market cap or volume history
    question: How has the total crypto market cap changed over time?
  phrasing_ops: 3
  slug: bitculator-global-market-api
- baseURL: https://bitculator.com/api/v1
  baseurl_source: declared
  description: Per-coin technical indicators. Each indicator is its own dedicated endpoint — momentum oscillators (RSI, Stoch-RSI, CCI, MFI, Williams %R), trend and price baselines (SMA, MACD, VWAP), volume flow (OB
  name: Bitculator Indicators API
  phrasing_intents:
  - id: indicatorSnapshot
    intent: Get the latest indicator state for a coin
    question: What is the current state of every indicator category for a coin?
  - id: rSIRelativeStrengthIndex
    intent: Get the RSI for a coin
    question: Is the price moving fast enough to be overbought on RSI?
  - id: stochasticRSI
    intent: Get the Stochastic RSI for a coin
    question: How sensitive is the Stochastic RSI to price turns?
  - id: sMASimpleMovingAverage
    intent: Get the Simple Moving Average for a coin
    question: Where is the price relative to the 50-day SMA?
  - id: cCICommodityChannelIndex
    intent: Get the Commodity Channel Index for a coin
    question: Is the price far from its statistical mean on CCI?
  - id: mFIMoneyFlowIndex
    intent: Get the Money Flow Index for a coin
    question: Is volume confirming the price momentum on Money Flow Index?
  - id: williamsR
    intent: Get the Williams %R for a coin
    question: Is the price near the top of its recent range on Williams %R?
  - id: priceVolatility
    intent: Get the price volatility index for a coin
    question: How choppy has price action been for a coin recently?
  phrasing_ops: 14
  slug: bitculator-indicators-api
- baseURL: https://bitculator.com/api/v1
  baseurl_source: declared
  description: 'Derivatives liquidations. Source coverage is currently OKX swap markets only (stated in every `meta.note`). The RAW feed (the `/liquidations` list and the hourly breakdown) is pruned after ~48 hours; '
  name: Bitculator Liquidations API
  phrasing_intents:
  - id: liquidationFeed
    intent: Read the raw liquidation feed
    question: Which futures and swaps were liquidated in the last 48 hours?
  - id: hourlyLiquidations
    intent: Get hourly liquidation totals
    question: How much long and short USD was liquidated each hour?
  - id: dailyLiquidations
    intent: Get daily liquidation aggregates
    question: What were the daily long and short liquidation totals?
  - id: todaysLiquidationSummary
    intent: Get today's liquidation summary
    question: How much long and short USD has been liquidated today?
  - id: liquidationNetflow
    intent: Get the long-short liquidation netflow
    question: Is the market leaning long or short on liquidations?
  - id: topLiquidatedCoins
    intent: List top liquidated coins
    question: Which coins had the most liquidation volume recently?
  phrasing_ops: 6
  slug: bitculator-liquidations-api
- baseURL: https://bitculator.com/api/v1
  baseurl_source: declared
  description: Tickers (per-exchange markets) and pairs (venue-aggregated markets), plus a coin's markets and raw per-exchange trading symbols. All of it is snapshot data — no per-ticker/pair history exists. USD vol
  name: Bitculator Markets API
  phrasing_intents:
  - id: coinMarkets
    intent: List markets for a coin
    question: Which exchanges list a given coin as base or quote?
  - id: coinTradingSymbols
    intent: Get a coin's raw trading symbols
    question: What raw trading symbols does a coin use on each exchange?
  - id: listTickers
    intent: List individual exchange markets
    question: Which exchange markets trade a given pair?
  - id: listPairs
    intent: List trading pairs ranked by volume
    question: Which trading pairs have the highest 24h volume?
  - id: getPairDetail
    intent: Get one pair with its tickers
    question: Which exchanges list a particular pair, and in what order by volume?
  phrasing_ops: 5
  slug: bitculator-markets-api
- baseURL: https://bitculator.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: 'API meta and introspection: an authenticated ping to verify a key and the middleware stack, current-key usage/quota, and the machine-readable OpenAPI spec.'
  name: Bitculator Meta API
  phrasing_intents:
  - id: openAPISpec
    intent: Get the API OpenAPI spec
    question: Where is the machine-readable OpenAPI 3 document for the Data API?
  - id: ping
    intent: Check that my API key works
    question: Is my Data API key actually working end to end?
  - id: keyUsageQuota
    intent: Check my Data API key usage and quota
    question: How much of my Data API quota have I used this month?
  phrasing_ops: 3
  slug: bitculator-meta-api
- baseURL: https://bitculator.com/api/v1
  baseurl_source: declared
  description: The lightweight price hot path — current price, marketcap, 24h volume and recent changes for a requested set of coins. `/prices` requires a selector (ids, slugs or symbols); `/prices/{slug}` targets o
  name: Bitculator Prices API
  phrasing_intents:
  - id: getPrices
    intent: Get prices for several coins
    question: What is the price of Bitcoin and Ethereum right now?
  - id: getACoinPrice
    intent: Get the price of one coin
    question: What is the current price of Dogecoin?
  - id: historicalPrice
    intent: Get a coin's price on a past day
    question: What was Bitcoin's price on a specific date?
  phrasing_ops: 3
  slug: bitculator-prices-api
- baseURL: https://bitculator.com/api/v1
  baseurl_source: declared
  description: Market and per-coin sentiment indices. Fear & Greed and Bull/Bear are 15-minute-refresh SNAPSHOTS — only the current reading exists, there is no time series for them. Altseason carries full daily hist
  name: Bitculator Sentiment API
  phrasing_intents:
  - id: communityVoteTallies
    intent: Get a coin's 24h bullish and bearish votes
    question: How many people are bullish versus bearish on Bitcoin right now?
  - id: castASentimentVote
    intent: Cast a bullish or bearish vote on a coin
    question: How do I vote bullish or bearish on a coin?
  - id: fearGreedIndex
    intent: Get the Fear & Greed index for the market or a coin
    question: What is the current Fear & Greed index for Bitcoin?
  - id: bullBearIndex
    intent: Get the Bull/Bear index for the market or a coin
    question: What is the current Bull/Bear index for Ethereum?
  - id: altseasonIndex
    intent: Get the Altseason index and its history
    question: How many altcoins are beating Bitcoin right now?
  - id: marketIndicatorTally
    intent: Get the market-wide technical indicator tally
    question: What are the current technical indicator readings across the market?
  phrasing_ops: 6
  slug: bitculator-sentiment-api
- baseURL: https://bitculator.com/api/v1
  baseurl_source: declared
  description: 'Crypto wallet reviews — review `score`, supported-asset count, pros/cons counts, price model and release date, plus a grouped tag taxonomy on detail/compare responses. `meta.top_score` is the highest '
  name: Bitculator Wallets API
  phrasing_intents:
  - id: listWallets
    intent: List reviewed wallets
    question: Which crypto wallets have the highest review scores?
  - id: walletReleaseTimeline
    intent: Show wallets ordered by release date
    question: Which crypto wallets were released most recently?
  - id: compareWallets
    intent: Compare wallets side by side
    question: How do I compare two wallets side by side?
  - id: getWalletDetail
    intent: Get a wallet's full profile
    question: What does the full profile of a wallet include?
  - id: walletSupportedCoins
    intent: List coins a wallet supports
    question: Which coins does a particular wallet support?
  phrasing_ops: 5
  slug: bitculator-wallets-api
- baseURL: https://bitculator.com/api/v1
  baseurl_source: declared
  description: 'Bitculator POSTs each event as JSON with an HMAC signature header: X-Bitculator-Signature: t=<unix-ts>,v1=<hex hmac_sha256("<ts>.<raw-body>", secret)> X-Bitculator-Event: alarm.triggered Verify it by '
  name: Bitculator Webhooks API
  phrasing_intents:
  - id: listWebhookEndpoints
    intent: List my webhook endpoints
    question: Which webhook endpoints have I registered for event deliveries?
  - id: createAWebhookEndpoint
    intent: Register a webhook endpoint
    question: How do I start receiving alarm events at my own HTTPS endpoint?
  - id: deleteAWebhookEndpoint
    intent: Delete a webhook endpoint
    question: What happens to deliveries waiting for a webhook I delete?
  - id: sendATestEvent
    intent: Send a test event to a webhook
    question: How can I verify my webhook receiver is working end to end?
  - id: webhookDeliveryLog
    intent: Check a webhook's delivery attempts
    question: Did my webhook endpoint receive the event I sent?
  phrasing_ops: 5
  slug: bitculator-webhooks-api
artifact_total: 28
asyncapis:
- description: ''
  name: Bitculator Webhooks
  slug: bitculator-webhooks
common:
- group: other
  href: https://artifacts.apis.io/bitculator/capabilities/bitculator-capability-edges.yml
  title: Bitculator Business Capability Map
  type: CapabilityMap
  url: capabilities/bitculator-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/bitculator/overlays/bitculator-data-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bitculator-data-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.bitculator.com/
- group: auth
  href: https://artifacts.apis.io/bitculator/authentication/bitculator-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitculator-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bitculator/security/bitculator-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitculator-domain-security.yml
- group: build
  href: https://artifacts.apis.io/bitculator/packages/bitculator-packages.yml
  title: ''
  type: Packages
  url: packages/bitculator-packages.yml
- group: build
  href: https://artifacts.apis.io/bitculator/packages/bitculator-packages.yml
  title: ''
  type: SDKs
  url: packages/bitculator-packages.yml
- group: agent
  href: https://artifacts.apis.io/bitculator/mcp/bitculator-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bitculator-mcp.yml
- group: build
  href: https://artifacts.apis.io/bitculator/mcp/bitculator-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/bitculator-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/bitculator/llms/bitculator-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitculator-llms.txt
- group: design
  href: https://artifacts.apis.io/bitculator/conformance/bitculator-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bitculator-conformance.yml
- group: design
  href: https://artifacts.apis.io/bitculator/errors/bitculator-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bitculator-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bitculator/lifecycle/bitculator-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bitculator-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bitculator/conventions/bitculator-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bitculator-conventions.yml
- group: design
  href: https://artifacts.apis.io/bitculator/components/bitculator-components.yml
  title: ''
  type: Components
  url: components/bitculator-components.yml
- group: design
  href: https://artifacts.apis.io/bitculator/data-model/bitculator-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bitculator-data-model.yml
- group: design
  href: https://artifacts.apis.io/bitculator/asyncapi/bitculator-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bitculator-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/bitculator/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/bitculator/plans/bitculator-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bitculator-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bitculator/rate-limits/bitculator-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bitculator-rate-limits.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Bitculator
- group: commercial
  title: ''
  type: Pricing
  url: https://bitculator.com/en/crypto-api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bitculator.com/en/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bitculator.com/en/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://bitculator.com/en/contact
- group: start
  title: ''
  type: SignUp
  url: https://bitculator.com/en/register
- group: commercial
  href: https://artifacts.apis.io/bitculator/terms/bitculator-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bitculator-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bitculator/privacy/bitculator-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bitculator-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bitculator/eligibility/bitculator-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bitculator-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bitculator/ai-preferences/bitculator-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bitculator-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bitculator/data-license/bitculator-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bitculator-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bitculator/bitculator-mcp
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.bitculator.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://bitculator.com/.well-known/agent-skills/index.json
created: '2026-07-05'
description: Modern cryptocurrency REST API providing programmatic read access to crypto market data including coins, prices, markets, exchanges, wallets, global market data, sentiment, indicators, liquidations, conversions, calculators, editorial content, alarms, and webhooks. Version 1.0.0 with 70+ endpoints across 15 groups.
finops:
- has_sources: true
  method: derived
  name: Bitculator Finops
  primary_unit: subscription
  service_category: ''
  slug: bitculator-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bitculator.png
layout: provider
mcp_servers:
- description: 'Official hosted MCP server exposing the Bitculator Data API as 19 curated, read-only tools over Streamable HTTP. One key, one quota: every tool call counts as one Data API request against the plan''s m'
  name: Bitculator MCP Server
  slug: bitculator-mcp-server
modified: '2026-09-03'
name: Bitculator
nav: Providers
network: true
overview: 'Bitculator publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Alarms API, Calculators API, Coins API, and 12 more. Tagged areas include Cryptocurrency, Crypto Market Data, Blockchain, Finance, and Fintech.


  The Bitculator catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Bitculator''s developer surface includes authentication, pricing, support, signup flow, and 30 more developer resources.'
plans:
- name: Bitculator Plans Pricing
  plan_count: 3
  slug: bitculator-plans-pricing
- name: Bitculator Price Estimates
  plan_count: 0
  slug: bitculator-price-estimates
random_paper: 1
rate_limits:
- limit_count: 6
  name: Bitculator Rate Limits
  slug: bitculator-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Bitculator API Rules
  rule_count: 53
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 5
  slug: bitculator-rules
score:
  band: strong
  composite: 55.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.1
      facet: regulatory
      mean: 19.5
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.37
  coverage:
    artifact_dirs: 37
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 58.3
    developer_ergonomics: 45.9
    discoverability: 81.7
    operational_transparency: 40.5
  previous_composite: 55.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bitculator/bitculator-2026-07-25T203141.png
security:
- kind: authentication
  name: Bitculator Authentication
  slug: bitculator-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Bitculator Domain Security
  slug: bitculator-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: bitculator-alarm-webhooks
  slug: bitculator-alarm-webhooks
  url: https://artifacts.apis.io/bitculator/skills/bitculator-alarm-webhooks.md
- name: bitculator-market-history
  slug: bitculator-market-history
  url: https://artifacts.apis.io/bitculator/skills/bitculator-market-history.md
- name: bitculator-price-lookup
  slug: bitculator-price-lookup
  url: https://artifacts.apis.io/bitculator/skills/bitculator-price-lookup.md
- name: bitculator-sentiment-briefing
  slug: bitculator-sentiment-briefing
  url: https://artifacts.apis.io/bitculator/skills/bitculator-sentiment-briefing.md
slug: bitculator
tags:
- Cryptocurrency
- Crypto Market Data
- Blockchain
- Finance
- Fintech
- Web3
- Trading
- Exchange Data
- Wallets
- Sentiment
- Indicators
website: https://www.bitculator.com/
---
