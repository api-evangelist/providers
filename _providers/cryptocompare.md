---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CryptoCompare Agentic Access
  operation_count: 54
  slug: cryptocompare-agentic-access
  summary_line: 54 operations
api_count: 2
apis:
- baseURL: wss://streamer.cryptocompare.com/v2
  baseurl_source: declared
  description: 'Single secure WebSocket endpoint multiplexing every subscription via tilde-delimited subscription strings (e.g. 5~CCCAGG~BTC~USD). Channel types: Trade (0), Ticker (2), Aggregate Index / CCCAGG (5), O'
  name: CryptoCompare Streaming WebSocket
  slug: streamer
- description: Quantitative ranking of integrated exchanges across Legal, KYC and Transaction Risk, Team, Data Provision, Asset Quality and Diversity, Market Quality, Security, and Negative Reports Penalty. Grade po
  name: CryptoCompare Exchange Benchmark
  slug: exchange-benchmark
- baseURL: https://data-api.cryptocompare.com
  baseurl_source: contract
  description: Asset metadata, overview, supply, and reference data.
  name: CryptoCompare Asset API
  phrasing_intents:
  - id: getAssetTopList
    intent: Rank assets by market cap or volume
    question: Which cryptocurrencies rank highest by market cap?
  - id: getAssetBySymbol
    intent: Get metadata for one asset
    question: What consensus mechanism and social links does Bitcoin have?
  - id: getAssetHistoricalSupplyDaily
    intent: Get daily circulating and total supply history
    question: How has Bitcoin's circulating supply changed over time?
  phrasing_ops: 3
  slug: cryptocompare-asset-api
- baseURL: https://min-api.cryptocompare.com/data
  baseurl_source: declared
  description: On-chain blockchain data including history and balance distribution.
  name: CryptoCompare Blockchain API
  phrasing_intents:
  - id: getBlockchainAvailableCoinList
    intent: List coins with on-chain data
    question: Which coins have transaction count, active addresses and average transaction value on-chain?
  - id: getBlockchainLatestDay
    intent: Get latest blockchain day for a coin
    question: What was the latest blockchain day for Bitcoin?
  - id: getBlockchainHistoricalDaily
    intent: Get daily blockchain history for a coin
    question: How has the transaction count and hashrate of Litecoin changed over time?
  - id: getBlockchainBalanceDistributionDaily
    intent: Get daily balance distribution for a coin
    question: What share of a coin's addresses hold tiny balances?
  phrasing_ops: 4
  slug: cryptocompare-blockchain-api
- baseURL: https://min-api.cryptocompare.com/data
  baseurl_source: declared
  description: General coin listing, mapping, and reference metadata.
  name: CryptoCompare Coins API
  phrasing_intents:
  - id: getAllCoinsList
    intent: List all supported coins
    question: Which coins does CryptoCompare support?
  phrasing_ops: 1
  slug: cryptocompare-coins-api
- baseURL: https://min-api.cryptocompare.com/data
  baseurl_source: declared
  description: Exchange metadata and exchange-pair listings.
  name: CryptoCompare Exchanges API
  phrasing_intents:
  - id: getTopExchangesByPairVolume
    intent: Rank exchanges by 24-hour volume for a pair
    question: Which exchanges trade the most volume for BTC/USD?
  - id: getTopExchangesFullByPairVolume
    intent: Get full ticker data for top exchanges by pair volume
    question: Can I see full ticker data for the exchanges with the most volume on a pair?
  - id: getAllExchanges
    intent: List all exchanges and their trading pairs
    question: Which exchanges and trading pairs does CryptoCompare integrate?
  - id: getExchangesGeneralInfo
    intent: Get metadata and rankings for all exchanges
    question: What is the ranking grade and country of each exchange?
  phrasing_ops: 4
  slug: cryptocompare-exchanges-api
- baseURL: https://data-api.cryptocompare.com
  baseurl_source: contract
  description: Futures market data across integrated derivatives venues.
  name: CryptoCompare Futures API
  phrasing_intents:
  - id: getFuturesLatestTick
    intent: Get the latest tick for futures
    question: What is the latest price and volume for BTC-USD futures?
  - id: getFuturesHistoricalDaily
    intent: Get daily OHLCV for futures
    question: What were the daily open, high, low and close for BTC-USD futures?
  phrasing_ops: 2
  slug: cryptocompare-futures-api
- baseURL: https://min-api.cryptocompare.com/data
  baseurl_source: declared
  description: Historical OHLCV candle data by day, hour, and minute.
  name: CryptoCompare Historical API
  phrasing_intents:
  - id: getHistoricalDailyOHLCV
    intent: Get daily OHLCV candles for a pair
    question: Can I get daily candlesticks for BTC/USD?
  - id: getHistoricalHourlyOHLCV
    intent: Get hourly OHLCV candles for a pair
    question: Can I get hourly candles for BTC/USD?
  - id: getHistoricalMinuteOHLCV
    intent: Get minute OHLCV candles for a pair
    question: Can I get minute candles for BTC/USD?
  phrasing_ops: 3
  slug: cryptocompare-historical-api
- baseURL: https://data-api.cryptocompare.com
  baseurl_source: contract
  description: CoinDesk Indices (CADLI, CCIX, CCIXBE) latest tick, historical values, and composition.
  name: CryptoCompare Index API
  phrasing_intents:
  - id: getIndexLatestTick
    intent: Get the latest tick for CoinDesk indices
    question: What is the latest value of the CCIX index?
  - id: getIndexHistoricalDaily
    intent: Get daily index OHLC values
    question: What were the daily open, high, low and close values for an index?
  - id: getIndexHistoricalHourly
    intent: Get hourly index OHLC values
    question: Can I get hourly index bars for an instrument?
  - id: getIndexHistoricalMinute
    intent: Get minute index OHLC values
    question: Can I get minute-by-minute index bars for an instrument?
  - id: getIndexComposition
    intent: Get an index's constituent weights and prices
    question: What are the weights and prices of the assets in an index?
  phrasing_ops: 5
  slug: cryptocompare-index-api
- baseURL: https://data-api.cryptocompare.com
  baseurl_source: contract
  description: On-chain blockchain metrics aggregated across chains.
  name: CryptoCompare On-Chain API
  phrasing_intents:
  - id: getOnchainHistoricalSupplyDaily
    intent: Get daily on-chain supply history
    question: How many coins are active, circulating and in total on a chain each day?
  - id: getOnchainHistoricalActiveAddressesDaily
    intent: Get daily active address counts
    question: How many unique addresses used a chain each day?
  phrasing_ops: 2
  slug: cryptocompare-on-chain-api
- baseURL: https://data-api.cryptocompare.com
  baseurl_source: contract
  description: Options market data across integrated derivatives venues.
  name: CryptoCompare Options API
  phrasing_intents:
  - id: getOptionsLatestTick
    intent: Get the latest tick for options
    question: What is the latest bid, ask and volume for BTC-USD options?
  phrasing_ops: 1
  slug: cryptocompare-options-api
- baseURL: https://data-api.cryptocompare.com
  baseurl_source: contract
  description: Cross-cutting overview endpoints (market cap, dominance).
  name: CryptoCompare Overview API
  phrasing_intents:
  - id: getOverviewHistoricalMarketCapDaily
    intent: Get daily crypto market cap history
    question: What has been the total crypto market cap every day?
  phrasing_ops: 1
  slug: cryptocompare-overview-api
- baseURL: https://min-api.cryptocompare.com/data
  baseurl_source: declared
  description: Real-time and historical price endpoints for single and multi-symbol queries.
  name: CryptoCompare Price API
  phrasing_intents:
  - id: getSingleSymbolPrice
    intent: Get one coin's current price in target currencies
    question: What is Bitcoin worth in US dollars right now?
  - id: getMultipleSymbolsPrice
    intent: Get several coins' prices in target currencies
    question: Can I fetch the latest prices of Bitcoin and Ethereum in both USD and EUR in one call?
  - id: getMultipleSymbolsFullPrice
    intent: Get full ticker data for several coins
    question: Can I get price, volume, high, low and market cap for Bitcoin and Ethereum all at once?
  - id: getCustomAverage
    intent: Compute a custom exchange average for a pair
    question: Can I compute an average price for Bitcoin on only the exchanges I choose?
  - id: getPriceHistorical
    intent: Get a historical price for a coin
    question: What was Bitcoin worth at a specific moment in the past?
  phrasing_ops: 5
  slug: cryptocompare-price-api
- baseURL: https://min-api.cryptocompare.com/data
  baseurl_source: declared
  description: Social statistics for coins and assets.
  name: CryptoCompare Social API
  phrasing_intents:
  - id: getCoinSocialStatsLatest
    intent: Get a coin's latest social stats
    question: What is the latest Twitter, Reddit and GitHub activity for Bitcoin?
  - id: getCoinSocialStatsDaily
    intent: Get a coin's daily social stats
    question: How did a coin's social activity trend day by day?
  - id: getCoinSocialStatsHourly
    intent: Get a coin's hourly social stats
    question: What happened with a coin's social activity hour by hour?
  phrasing_ops: 3
  slug: cryptocompare-social-api
- baseURL: https://data-api.cryptocompare.com
  baseurl_source: contract
  description: Spot market data including latest tick, historical OHLCV, trades, order book L1, and instrument metadata.
  name: CryptoCompare Spot API
  phrasing_intents:
  - id: getSpotLatestTick
    intent: Get the latest spot tick for instruments
    question: What is the most recent trade or top-of-book price for BTC-USD on Coinbase?
  - id: getSpotMarketsList
    intent: List spot exchanges and their status
    question: Which integrated spot exchanges are online and what is their status?
  - id: getSpotInstrumentMetadata
    intent: Get spot instrument metadata
    question: What are the base and quote currencies of BTC-USD on a given market?
  - id: getSpotHistoricalDaily
    intent: Get daily OHLCV candles for spot
    question: What were the daily open, high, low and close for BTC-USD on Coinbase?
  - id: getSpotHistoricalHourly
    intent: Get hourly OHLCV candles for spot
    question: What were the hourly candles for ETH-USD on Binance?
  - id: getSpotHistoricalMinute
    intent: Get minute OHLCV candles for spot
    question: What were the minute candles for BTC-USD on Kraken?
  - id: getSpotHistoricalTrades
    intent: Get historical spot trade prints
    question: What trades happened for BTC-USD on Coinbase in the last day?
  - id: getSpotOrderbookL1Top
    intent: Get the top of the spot book
    question: What is the best bid and best ask for BTC-USD on Binance right now?
  phrasing_ops: 8
  slug: cryptocompare-spot-api
- baseURL: https://min-api.cryptocompare.com/data
  baseurl_source: declared
  description: Top list endpoints by 24h volume, market cap, exchange volume, and pair volume.
  name: CryptoCompare Top Lists API
  phrasing_intents:
  - id: getTopListByTotalVolumeFull
    intent: List top coins by 24-hour volume
    question: Which cryptocurrencies traded the most volume in the last day?
  - id: getTopListByMarketCapFull
    intent: List top coins by market cap
    question: What are the largest cryptocurrencies by market capitalization?
  - id: getTopExchangesByPairVolume
    intent: Rank exchanges by pair volume
    question: Which exchanges trade the most volume for BTC/USD?
  - id: getTopExchangesFullByPairVolume
    intent: List exchanges with full data by pair volume
    question: Can I get full ticker data for the exchanges with the most volume on a pair?
  - id: getTopVolumesByCurrency
    intent: List top coins by volume against a currency
    question: Which coins have the highest aggregate 24-hour volume against USD?
  - id: getTopPairsByVolume
    intent: List most active trading pairs for a coin
    question: What are the most active trading pairs for BTC across all exchanges?
  phrasing_ops: 6
  slug: cryptocompare-top-lists-api
- baseURL: https://data-api.cryptocompare.com
  baseurl_source: declared
  description: Crypto news articles, sources, categories, and search.
  name: CryptoCompare News API
  phrasing_intents:
  - id: getNewsArticleList
    intent: List aggregated news articles
    question: What's the latest cryptocurrency news across all sources?
  - id: getNewsSourceList
    intent: List integrated news sources
    question: Which RSS, Twitter and API news sources are integrated?
  - id: getNewsCategoryList
    intent: List news categories
    question: What categories are used to tag news articles?
  - id: getLatestNewsArticles
    intent: Get the latest news articles
    question: What's the most recent cryptocurrency news right now?
  - id: getNewsSources
    intent: List news source feeds
    question: Which source feeds can I filter the latest news by?
  - id: getNewsCategories
    intent: List news categories
    question: What categories are articles tagged with?
  - id: getNewsFeedsAndCategories
    intent: Get news feeds and categories in one call
    question: Can I get both source feeds and categories in a single response?
  phrasing_ops: 7
  slug: cryptocompare-news-api
- baseURL: https://min-api.cryptocompare.com/data
  baseurl_source: declared
  description: Top-of-book order book data across integrated exchanges.
  name: CryptoCompare Orderbook API
  phrasing_intents:
  - id: getOrderBookTopOfBook
    intent: Get the best bid and ask for pairs
    question: What is the best bid and ask price for BTC/USD?
  phrasing_ops: 1
  slug: cryptocompare-orderbook-api
arazzos:
- description: Rank assets, read one asset's detail and supply history, then search news.
  name: CryptoCompare Asset Research
  slug: cryptocompare-asset-research-workflow
- description: Resolve a coin, read its live price, full ticker, and daily OHLCV history.
  name: CryptoCompare Coin Price Snapshot
  slug: cryptocompare-coin-price-snapshot-workflow
- description: Read latest and historical social stats for a coin alongside its live price.
  name: CryptoCompare Coin Social Pulse
  slug: cryptocompare-coin-social-pulse-workflow
- description: List exchanges, read general info, then rank top exchanges for a pair.
  name: CryptoCompare Exchange Discovery
  slug: cryptocompare-exchange-discovery-workflow
- description: Rank coins by market cap, read full multi-symbol prices, then daily history.
  name: CryptoCompare Market Cap Leaders
  slug: cryptocompare-market-cap-leaders-workflow
- description: Resolve news categories and sources, then pull a filtered latest-news feed.
  name: CryptoCompare News Feed Filter
  slug: cryptocompare-news-feed-filter-workflow
- description: Confirm a market, read instrument metadata, latest tick, then daily OHLCV.
  name: CryptoCompare Spot Instrument Analysis
  slug: cryptocompare-spot-instrument-analysis-workflow
- description: Rank coins by 24h volume, pull full data, then branch into the news feed.
  name: CryptoCompare Top Volume Deep Dive
  slug: cryptocompare-top-volume-deep-dive-workflow
artifact_total: 110
asyncapis:
- description: AsyncAPI 2.6 description of the CryptoCompare (now CoinDesk) WebSocket streaming API. Clients open a single secure WebSocket to `wss://streamer.cryptocompare.com/v2` and multiplex any number of subscr
  name: CryptoCompare Streaming API
  slug: cryptocompare-asyncapi
collections:
- collection_type: postman
  name: CoinDesk Data API (CCData)
  slug: postman-cryptocompare-data-api
- collection_type: postman
  name: CryptoCompare min-api (Legacy)
  slug: postman-cryptocompare-min-api
- collection_type: open
  name: CoinDesk Data API (CCData) Asset API
  slug: open-cryptocompare-asset-api
- collection_type: open
  name: CoinDesk Data API (CCData) Asset Blockchain API
  slug: open-cryptocompare-blockchain-api
- collection_type: open
  name: CoinDesk Data API (CCData) Asset Coins API
  slug: open-cryptocompare-coins-api
- collection_type: open
  name: CoinDesk Data API (CCData)
  slug: open-cryptocompare-data-api
- collection_type: open
  name: CoinDesk Data API (CCData) Asset Exchanges API
  slug: open-cryptocompare-exchanges-api
- collection_type: open
  name: CoinDesk Data API (CCData) Asset Futures API
  slug: open-cryptocompare-futures-api
- collection_type: open
  name: CoinDesk Data API (CCData) Asset Historical API
  slug: open-cryptocompare-historical-api
- collection_type: open
  name: CoinDesk Data API (CCData) Asset Index API
  slug: open-cryptocompare-index-api
- collection_type: open
  name: CryptoCompare min-api (Legacy)
  slug: open-cryptocompare-min-api
- collection_type: open
  name: CoinDesk Data API (CCData) Asset News API
  slug: open-cryptocompare-news-api
- collection_type: open
  name: CoinDesk Data API (CCData) Asset On-Chain API
  slug: open-cryptocompare-on-chain-api
- collection_type: open
  name: CoinDesk Data API (CCData) Asset Options API
  slug: open-cryptocompare-options-api
- collection_type: open
  name: CoinDesk Data API (CCData) Asset Order Book API
  slug: open-cryptocompare-order-book-api
- collection_type: open
  name: CoinDesk Data API (CCData) Asset Overview API
  slug: open-cryptocompare-overview-api
- collection_type: open
  name: CoinDesk Data API (CCData) Asset Price API
  slug: open-cryptocompare-price-api
- collection_type: open
  name: CoinDesk Data API (CCData) Asset Social API
  slug: open-cryptocompare-social-api
- collection_type: open
  name: CoinDesk Data API (CCData) Asset Spot API
  slug: open-cryptocompare-spot-api
- collection_type: open
  name: CoinDesk Data API (CCData) Asset Top Lists API
  slug: open-cryptocompare-top-lists-api
common:
- group: other
  href: https://artifacts.apis.io/cryptocompare/overlays/cryptocompare-news-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cryptocompare-news-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/cryptocompare/rules/cryptocompare-rules.yml
  title: ''
  type: Spectral
  url: rules/cryptocompare-rules.yml
- group: design
  href: https://artifacts.apis.io/cryptocompare/rules/cryptocompare-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cryptocompare-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cryptocompare/rules/cryptocompare-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cryptocompare-asyncapi-spectral-rules.yml
- group: other
  href: https://artifacts.apis.io/cryptocompare/hosts/cryptocompare-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cryptocompare-hosts.yml
- group: other
  href: https://artifacts.apis.io/cryptocompare/vendors/cryptocompare-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cryptocompare-vendors.yml
- group: other
  href: https://artifacts.apis.io/cryptocompare/capabilities/cryptocompare-capability-edges.yml
  title: CryptoCompare Business Capability Map
  type: CapabilityMap
  url: capabilities/cryptocompare-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/cryptocompare/overlays/cryptocompare-order-book-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cryptocompare-order-book-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cryptocompare/agentic-access/cryptocompare-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cryptocompare-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cryptocompare/security/cryptocompare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cryptocompare-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cryptocompare/authentication/cryptocompare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cryptocompare-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/cryptocompare/overview
- group: design
  href: https://artifacts.apis.io/cryptocompare/arazzo/cryptocompare-asset-research-workflow.yml
  title: CryptoCompare Asset Research
  type: Arazzo
  url: arazzo/cryptocompare-asset-research-workflow.yml
- group: design
  href: https://artifacts.apis.io/cryptocompare/arazzo/cryptocompare-coin-price-snapshot-workflow.yml
  title: CryptoCompare Coin Price Snapshot
  type: Arazzo
  url: arazzo/cryptocompare-coin-price-snapshot-workflow.yml
- group: design
  href: https://artifacts.apis.io/cryptocompare/arazzo/cryptocompare-coin-social-pulse-workflow.yml
  title: CryptoCompare Coin Social Pulse
  type: Arazzo
  url: arazzo/cryptocompare-coin-social-pulse-workflow.yml
- group: design
  href: https://artifacts.apis.io/cryptocompare/arazzo/cryptocompare-exchange-discovery-workflow.yml
  title: CryptoCompare Exchange Discovery
  type: Arazzo
  url: arazzo/cryptocompare-exchange-discovery-workflow.yml
- group: design
  href: https://artifacts.apis.io/cryptocompare/arazzo/cryptocompare-market-cap-leaders-workflow.yml
  title: CryptoCompare Market Cap Leaders
  type: Arazzo
  url: arazzo/cryptocompare-market-cap-leaders-workflow.yml
- group: design
  href: https://artifacts.apis.io/cryptocompare/arazzo/cryptocompare-news-feed-filter-workflow.yml
  title: CryptoCompare News Feed Filter
  type: Arazzo
  url: arazzo/cryptocompare-news-feed-filter-workflow.yml
- group: design
  href: https://artifacts.apis.io/cryptocompare/arazzo/cryptocompare-spot-instrument-analysis-workflow.yml
  title: CryptoCompare Spot Instrument Analysis
  type: Arazzo
  url: arazzo/cryptocompare-spot-instrument-analysis-workflow.yml
- group: design
  href: https://artifacts.apis.io/cryptocompare/arazzo/cryptocompare-top-volume-deep-dive-workflow.yml
  title: CryptoCompare Top Volume Deep Dive
  type: Arazzo
  url: arazzo/cryptocompare-top-volume-deep-dive-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://data.coindesk.com/
- group: start
  title: ''
  type: Portal
  url: https://developers.coindesk.com/
- group: start
  title: ''
  type: Signup
  url: https://www.cryptocompare.com/cryptopian/api-keys
- group: commercial
  title: ''
  type: Pricing
  url: https://developers.coindesk.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://developers.coindesk.com/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CryptoCompare
- group: build
  title: ''
  type: SDKs
  url: https://github.com/CryptoCompare/API
- group: build
  title: ''
  type: SDKs
  url: https://github.com/CryptoCompare/CryptoCompareIOS
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: design
  href: https://artifacts.apis.io/cryptocompare/rules/cryptocompare-rules.yml
  title: ''
  type: SpectralRules
  url: rules/cryptocompare-rules.yml
- group: design
  href: https://artifacts.apis.io/cryptocompare/vocabulary/cryptocompare-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cryptocompare-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cryptocompare/json-ld/cryptocompare-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cryptocompare-context.jsonld
- group: design
  href: https://artifacts.apis.io/cryptocompare/json-structure/cryptocompare-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/cryptocompare-structure.json
- group: commercial
  href: https://artifacts.apis.io/cryptocompare/plans/cryptocompare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cryptocompare-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cryptocompare/rate-limits/cryptocompare-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cryptocompare-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cryptocompare/finops/cryptocompare-finops.yml
  title: ''
  type: FinOps
  url: finops/cryptocompare-finops.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developers.coindesk.com/documentation/data-api/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developers.coindesk.com/documentation/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.coindesk.com/documentation/data-api/introduction
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coindesk.com
- group: operate
  title: ''
  type: Deprecation
  url: https://downloads.coindesk.com/cd3/CDI/IA/CoinDesk%20Indices_CCData_API_Migration_Guide.pdf
- group: design
  href: https://artifacts.apis.io/cryptocompare/lifecycle/cryptocompare-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cryptocompare-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/cryptocompare/mcp/cryptocompare-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cryptocompare-mcp.yml
- group: build
  href: https://artifacts.apis.io/cryptocompare/mcp/cryptocompare-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cryptocompare-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cryptocompare/well-known/cryptocompare-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cryptocompare-well-known.yml
- group: build
  href: https://artifacts.apis.io/cryptocompare/packages/cryptocompare-packages.yml
  title: ''
  type: Packages
  url: packages/cryptocompare-packages.yml
- group: design
  href: https://artifacts.apis.io/cryptocompare/conformance/cryptocompare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cryptocompare-conformance.yml
- group: design
  href: https://artifacts.apis.io/cryptocompare/errors/cryptocompare-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cryptocompare-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cryptocompare/conventions/cryptocompare-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cryptocompare-conventions.yml
- group: design
  href: https://artifacts.apis.io/cryptocompare/components/cryptocompare-components.yml
  title: ''
  type: Components
  url: components/cryptocompare-components.yml
- group: design
  href: https://artifacts.apis.io/cryptocompare/data-model/cryptocompare-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cryptocompare-data-model.yml
- group: agent
  href: https://artifacts.apis.io/cryptocompare/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-05-28'
description: 'CryptoCompare (now CoinDesk Data / CCData, acquired by CoinDesk in late 2024) is a long-standing crypto market data aggregator covering 300+ exchanges, 10,000+ assets, and 300,000+ trading pairs. The platform exposes two REST API surfaces — the legacy min-api.cryptocompare.com (Price, Historical OHLCV, Top Lists, News, Social, Order Book, Exchanges, Blockchain) and the modern data-api.cryptocompare.com / CoinDesk Data API (Spot, Index / Reference Rates including CADLI and CCIX, Asset, News, On-Chain, Futures, Options, Overview) — plus a unified WebSocket streamer at wss://streamer.cryptocompare.com/v2 that multiplexes Trade, Ticker, CCCAGG aggregate index, Order Book L2 updates and snapshots, Full Volume, Top Tier Full Volume, OHLC Candles, and Top of Book channels. Authentication uses an API key supplied as the api_key query parameter or as an `Authorization: Apikey {key}` header. Access is metered by monthly call credits with per-second / per-minute / per-hour / per-day ceilings;
  the Free tier issues 100,000 monthly credits and commercial Starter / Professional / Enterprise tiers escalate credit budgets, history depth, and surface coverage (news, social, on-chain, derivatives, full streamer, on-demand bulk exports, reference-rate licensing).'
examples:
- key_count: 2
  name: CryptoCompare Gethistoricaldailyohlcv Example
  slug: cryptocompare-getHistoricalDailyOHLCV-example
- key_count: 2
  name: CryptoCompare Getindexlatesttick Example
  slug: cryptocompare-getIndexLatestTick-example
- key_count: 2
  name: CryptoCompare Getlatestnewsarticles Example
  slug: cryptocompare-getLatestNewsArticles-example
- key_count: 2
  name: CryptoCompare Getsinglesymbolprice Example
  slug: cryptocompare-getSingleSymbolPrice-example
- key_count: 2
  name: CryptoCompare Gettoplistbytotalvolumefull Example
  slug: cryptocompare-getTopListByTotalVolumeFull-example
features:
- description: Default price source aggregating across 300+ integrated exchanges with outlier filtering.
  name: Cross-exchange aggregate index (CCCAGG)
- description: Regulated index methodology suitable for derivatives settlement and institutional mark-to-market.
  name: Institutional reference rates (CADLI, CCIX)
- description: Single secure socket multiplexes Trade, Ticker, CCCAGG, Order Book L2, OHLC, and Top of Book channels.
  name: Real-time WebSocket streamer
- description: Crypto-native news across hundreds of sources with category tagging and POSITIVE / NEUTRAL / NEGATIVE sentiment.
  name: News aggregation with sentiment
- description: Aggregated Twitter, Reddit, Facebook, and source-repo engagement metrics.
  name: Per-coin social statistics
- description: Transaction count, active addresses, hashrate, difficulty, and balance distribution across 30+ chains.
  name: On-chain blockchain data
- description: Quantitative exchange ranking (AA / A / B / C / D / E / F) across Legal, KYC, Security, and Market Quality dimensions.
  name: Exchange Benchmark grading
finops:
- has_sources: true
  method: derived
  name: CryptoCompare Finops
  primary_unit: ''
  service_category: ''
  slug: cryptocompare-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cryptocompare.png
integrations:
- description: Pull CryptoCompare data into spreadsheets via the Apipheny add-on.
  name: Apipheny / Google Sheets
- description: Community Chainlink adapter wraps CryptoCompare endpoints for oracle consumption.
  name: Chainlink External Adapters
- description: Charting libraries and React TradingView integrations consume the CryptoCompare WebSocket for live charts.
  name: TradingView
- description: Community Node-RED nodes wrap CryptoCompare endpoints for low-code automation.
  name: Node-RED
- description: WebSocket streamer is commonly fanned out into Kafka topics for analytics.
  name: Apache Kafka / streaming pipelines
json_schemas:
- name: CCData Asset
  property_count: 24
  slug: cryptocompare-asset
- name: CryptoCompare Blockchain Data Point
  property_count: 17
  slug: cryptocompare-blockchaindatapoint
- name: CryptoCompare Coin List Entry
  property_count: 17
  slug: cryptocompare-coinlistentry
- name: CryptoCompare Exchange
  property_count: 15
  slug: cryptocompare-exchange
- name: CryptoCompare Full Ticker
  property_count: 42
  slug: cryptocompare-fullticker
- name: CoinDesk Index Tick (CADLI / CCIX / CCIXBE)
  property_count: 30
  slug: cryptocompare-indextick
- name: NewsCategoriesResponse
  property_count: 3
  slug: cryptocompare-news-categories-response
- name: NewsCategoryListResponse
  property_count: 1
  slug: cryptocompare-news-category-list-response
- name: NewsFeedsAndCategoriesResponse
  property_count: 3
  slug: cryptocompare-news-feeds-and-categories-response
- name: NewsListResponse
  property_count: 4
  slug: cryptocompare-news-list-response
- name: NewsSourceListResponse
  property_count: 1
  slug: cryptocompare-news-source-list-response
- name: NewsSourcesResponse
  property_count: 3
  slug: cryptocompare-news-sources-response
- name: CryptoCompare News Article
  property_count: 23
  slug: cryptocompare-newsarticle
- name: CryptoCompare OHLCV Candle
  property_count: 9
  slug: cryptocompare-ohlcvcandle
- name: OrderBookTopResponse
  property_count: 3
  slug: cryptocompare-order-book-top-response
- name: CryptoCompare Order Book Top
  property_count: 12
  slug: cryptocompare-orderbookl1
- name: CryptoCompare Social Stats
  property_count: 6
  slug: cryptocompare-socialstats
json_structures:
- name: CryptoCompare Structure
  property_count: 0
  slug: cryptocompare-structure
jsonld:
- class_count: 0
  name: Cryptocompare Context
  property_count: 7
  slug: cryptocompare-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.coindesk.com over HTTP; 39 tools listed.
  name: CryptoCompare MCP Server
  slug: coindesk
modified: '2026-07-22'
name: CryptoCompare
nav: Providers
network: true
overview: 'CryptoCompare publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Streaming WebSocket, Asset API, Blockchain API, and 15 more. Tagged areas include Cryptocurrency, Market Data, Reference Rates, News, and Blockchain.


  The CryptoCompare catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  CryptoCompare''s developer surface includes authentication, developer portal, signup flow, pricing, support, documentation, API reference, and 45 more developer resources.'
plans:
- name: CryptoCompare Plans Pricing
  plan_count: 3
  slug: cryptocompare-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 11
  name: CryptoCompare Rate Limits
  slug: cryptocompare-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: CryptoCompare — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: cryptocompare-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: CryptoCompare — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: cryptocompare-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: CryptoCompare API Rules
  rule_count: 16
  severity_counts:
    error: 7
    hint: 0
    info: 3
    warn: 6
  slug: cryptocompare-rules
score:
  band: developing
  composite: 46.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 20.6
      score: 17.0
      weight: 0.15
    base: 47.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.47
  coverage:
    artifact_dirs: 45
    catalog_earned: 75.0
    catalog_earned_first_party: 12.0
    catalog_gap: 40.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 31.8
    contract_quality: 70.9
    developer_ergonomics: 25.0
    discoverability: 75.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/cryptocompare/cryptocompare-2026-06-20T175310.png
security:
- kind: authentication
  name: CryptoCompare Authentication
  slug: cryptocompare-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: CryptoCompare Domain Security
  slug: cryptocompare-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 5
skills:
- name: fetch-spot-instruments
  slug: cryptocompare-fetch-spot-instruments
  url: https://artifacts.apis.io/cryptocompare/skills/cryptocompare-fetch-spot-instruments.md
- name: coindesk-index-reference-rates
  slug: cryptocompare-index-reference-rates
  url: https://artifacts.apis.io/cryptocompare/skills/cryptocompare-index-reference-rates.md
- name: crypto-news-monitoring
  slug: cryptocompare-news-monitoring
  url: https://artifacts.apis.io/cryptocompare/skills/cryptocompare-news-monitoring.md
- name: legacy-price-snapshot
  slug: cryptocompare-price-snapshot
  url: https://artifacts.apis.io/cryptocompare/skills/cryptocompare-price-snapshot.md
- name: cryptocompare-spot-market-analysis
  slug: cryptocompare-spot-market-analysis
  url: https://artifacts.apis.io/cryptocompare/skills/cryptocompare-spot-market-analysis.md
slug: cryptocompare
solutions:
- description: Price, Ticker, Order Book, and OHLC streaming for live trading interfaces.
  name: Real-time market data
- description: Minute / hour / day OHLCV history plus tick-level history for institutional tiers.
  name: Historical and reference data
- description: CADLI / CCIX / CCIXBE for regulated mark-to-market and settlement.
  name: Indices and reference rates
- description: Aggregated crypto news with sentiment, source feeds, and category taxonomy.
  name: News and research
- description: Chain-level supply, address, and transaction metrics for analytics platforms.
  name: On-chain and analytics
tags:
- Cryptocurrency
- Market Data
- Reference Rates
- News
- Blockchain
- Onchain
- Order Book
- Streaming
- Index
- Real-Time
use_cases:
- description: Aggregate CCCAGG prices into consumer apps and dashboards.
  name: Retail price ticker and portfolio dashboard
- description: Pull minute / hour / day OHLCV history for systematic strategy research.
  name: Trading strategy backtest
- description: Value digital-asset books against CADLI reference rates.
  name: Institutional mark-to-market
- description: Settle futures and options against CCIX index family.
  name: Derivatives settlement
- description: Build sentiment-tagged news products and research dashboards.
  name: Crypto news aggregator
- description: Drive treasury, supply, and address dashboards across major chains.
  name: On-chain analytics
- description: Use the Exchange Benchmark to qualify integrated venues.
  name: Exchange selection and risk monitoring
website: https://data.coindesk.com/
---
