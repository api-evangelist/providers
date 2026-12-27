---
access_model:
  confidence: medium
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
    agentic_commerce: self
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 72.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CoinGecko Agentic Access
  operation_count: 121
  slug: coingecko-agentic-access
  summary_line: 121 operations
api_count: 5
apis:
- baseURL: https://api.coingecko.com/api/v3
  baseurl_source: declared
  conformant_ops: 1
  description: List cryptocurrency categories and their market data.
  name: CoinGecko Categories API
  phrasing_intents:
  - id: getCoinsCategoriesList
    intent: List coin categories with IDs
    question: What category IDs can I use to filter coins?
  - id: getCoinsCategories
    intent: List coin categories with market data
    question: Which coin categories have the highest market cap?
  phrasing_ops: 2
  slug: coingecko-categories-api
- baseURL: https://api.coingecko.com/api/v3
  baseurl_source: declared
  description: Public company cryptocurrency holdings data.
  name: CoinGecko Companies API
  phrasing_intents:
  - id: getCompaniesPublicTreasury
    intent: List public companies holding a coin's treasury
    question: Which public companies hold bitcoin or ethereum in their treasury?
  phrasing_ops: 1
  slug: coingecko-companies-api
- baseURL: https://api.coingecko.com/api/v3
  baseurl_source: declared
  description: Query coin data by contract address on a specific asset platform.
  name: CoinGecko Contract API
  phrasing_intents:
  - id: getCoinByContractAddress
    intent: Get a coin's data from its contract address
    question: How do I look up a token's data when I only have its contract address on Ethereum?
  - id: getCoinContractMarketChart
    intent: Get a token's price history from its contract address
    question: Can I get a token's price chart by its contract address instead of its coin ID?
  - id: getCoinContractMarketChartRange
    intent: Get a token's price history for a custom date range
    question: How do I get a token's price history between two specific dates using its contract address?
  phrasing_ops: 3
  slug: coingecko-contract-api
- baseURL: https://api.coingecko.com/api/v3
  baseurl_source: declared
  description: List decentralized exchanges on specific networks.
  name: CoinGecko DEXes API
  phrasing_intents:
  - id: getOnchainNetworkDexes
    intent: List DEXes on a blockchain network
    question: Which decentralized exchanges operate on a given blockchain?
  phrasing_ops: 1
  slug: coingecko-dexes-api
- baseURL: https://api.coingecko.com/api/v3
  baseurl_source: declared
  description: List and query supported blockchain networks.
  name: CoinGecko Networks API
  phrasing_intents:
  - id: getOnchainNetworks
    intent: List supported blockchain networks
    question: Which blockchain network IDs can I use in the onchain endpoints?
  phrasing_ops: 1
  slug: coingecko-networks-api
- baseURL: https://api.coingecko.com/api/v3
  baseurl_source: declared
  description: Open, High, Low, Close, Volume candlestick chart data for liquidity pools.
  name: CoinGecko OHLCV API
  phrasing_intents:
  - id: getOnchainPoolOHLCV
    intent: Get OHLCV candles for a DEX pool
    question: Can I get hourly candles for a Uniswap pool on Ethereum?
  phrasing_ops: 1
  slug: coingecko-ohlcv-api
- baseURL: https://api.coingecko.com/api/v3
  baseurl_source: declared
  description: Query liquidity pool data including specific pools, top pools, new pools, and multi-pool lookups.
  name: CoinGecko Pools API
  phrasing_intents:
  - id: getOnchainPoolByAddress
    intent: Get one onchain liquidity pool by address
    question: What price, volume and liquidity does a specific pool contract have on a network?
  - id: getOnchainMultiplePools
    intent: Get several onchain pools by address
    question: Can I fetch data for up to 30 pools in one request?
  - id: getOnchainTopPoolsByNetwork
    intent: List the top pools on a network
    question: Which pools on a network have the highest trading volume?
  - id: getOnchainTopPoolsByDex
    intent: List the top pools on a DEX
    question: What are the top pools on a specific decentralized exchange?
  - id: getOnchainNewPoolsByNetwork
    intent: List new pools on a network
    question: What liquidity pools were created most recently on a network?
  - id: getOnchainNewPoolsAllNetworks
    intent: List new pools across all networks
    question: Which new pools were created across every supported network?
  phrasing_ops: 6
  slug: coingecko-pools-api
- baseURL: https://api.coingecko.com/api/v3
  baseurl_source: declared
  description: Token list endpoints for paid plan subscribers providing standardized token lists by asset platform.
  name: CoinGecko Token Lists API
  phrasing_intents:
  - id: token-lists
    intent: Get the token list for a blockchain
    question: Which tokens are listed for a given blockchain network?
  phrasing_ops: 1
  slug: coingecko-token-lists-api
- baseURL: https://api.coingecko.com/api/v3
  baseurl_source: declared
  description: Query token data by contract address including price, volume, top pools, and token information.
  name: CoinGecko Tokens API
  phrasing_intents:
  - id: getOnchainTokenByAddress
    intent: Get token data by contract address
    question: What is the price, volume and market cap of a token on a specific network?
  - id: getOnchainMultipleTokens
    intent: Get several tokens' market data at once
    question: Can I fetch price and market data for up to 30 tokens in one request?
  - id: getOnchainTokenTopPools
    intent: Find a token's top liquidity pools
    question: Which DEX pools hold the most liquidity for a token?
  - id: getOnchainTokenInfo
    intent: Get a token's metadata and description
    question: What is the name, symbol and website of a token?
  - id: getOnchainTokenPools
    intent: List all pools a token is in
    question: Which liquidity pools contain a specific token?
  phrasing_ops: 5
  slug: coingecko-tokens-api
- baseURL: https://api.coingecko.com/api/v3
  baseurl_source: declared
  description: Recent trade data for specific liquidity pools.
  name: CoinGecko Trades API
  phrasing_intents:
  - id: getOnchainPoolTrades
    intent: Get recent trades for a pool
    question: What trades happened in a DEX pool recently?
  phrasing_ops: 1
  slug: coingecko-trades-api
- baseURL: https://api.coingecko.com/api/v3
  baseurl_source: declared
  description: Trending coins, NFTs, and categories on CoinGecko.
  name: CoinGecko Trending API
  phrasing_intents:
  - id: getTrending
    intent: Get trending coins and categories
    question: Which coins are trending on CoinGecko right now?
  phrasing_ops: 1
  slug: coingecko-trending-api
- baseURL: https://api.coingecko.com/api/v3
  baseurl_source: declared
  description: Discover trending liquidity pools across networks based on web visits and onchain activity.
  name: CoinGecko Trending Pools API
  phrasing_intents:
  - id: getOnchainTrendingPools
    intent: List trending liquidity pools across all networks
    question: Which liquidity pools are trending the most across all blockchains right now?
  - id: getOnchainNetworkTrendingPools
    intent: List trending pools on one network
    question: What liquidity pools are trending on Ethereum right now?
  phrasing_ops: 2
  slug: coingecko-trending-pools-api
- baseURL: https://pro-api.coingecko.com/api/v3
  baseurl_source: declared
  description: The Entities API from CoinGecko — 1 operation(s) for entities.
  name: CoinGecko Entities API
  phrasing_intents:
  - id: entities-list
    intent: List supported entities
    question: Which entities does CoinGecko support, like coins and exchanges?
  phrasing_ops: 1
  slug: coingecko-entities-api
- baseURL: https://pro-api.coingecko.com/api/v3
  baseurl_source: declared
  description: The Insights API from CoinGecko — 1 operation(s) for insights.
  name: CoinGecko Insights API
  phrasing_intents:
  - id: insights
    intent: Get the latest coin insights
    question: What are the latest insights on Bitcoin and Ethereum?
  phrasing_ops: 1
  slug: coingecko-insights-api
- baseURL: https://pro-api.coingecko.com/api/v3
  baseurl_source: declared
  description: The Key API from CoinGecko — 1 operation(s) for key.
  name: CoinGecko Key API
  phrasing_intents:
  - id: api-usage
    intent: Check API usage and credits
    question: How many API credits have I used this month?
  phrasing_ops: 1
  slug: coingecko-key-api
- baseURL: https://pro-api.coingecko.com/api/v3
  baseurl_source: declared
  description: The News API from CoinGecko — 1 operation(s) for news.
  name: CoinGecko News API
  phrasing_intents:
  - id: news
    intent: Get crypto news and guides
    question: What are the latest crypto news headlines?
  phrasing_ops: 1
  slug: coingecko-news-api
- baseURL: https://pro-api.coingecko.com/api/v3
  baseurl_source: declared
  description: The Public Treasury API from CoinGecko — 4 operation(s) for public treasury.
  name: CoinGecko Public Treasury API
  phrasing_intents:
  - id: companies-public-treasury
    intent: Get a company's crypto holdings by coin
    question: How much Bitcoin does Tesla hold in its treasury?
  - id: public-treasury-entity
    intent: Get a company's crypto holdings by entity ID
    question: What are the crypto holdings of a public company when I know its entity ID?
  - id: public-treasury-entity-chart
    intent: Get a company's crypto holdings chart
    question: How has a public company's crypto holdings changed over time?
  - id: public-treasury-transaction-history
    intent: Get a company's crypto transaction history
    question: What crypto transactions has a public company made?
  phrasing_ops: 4
  slug: coingecko-public-treasury-api
- baseURL: https://pro-api.coingecko.com/api/v3
  baseurl_source: declared
  description: The Rwas API from CoinGecko — 7 operation(s) for rwas.
  name: CoinGecko Rwas API
  phrasing_intents:
  - id: rwas-list
    intent: List supported tokenized real world assets
    question: Which tokenized real world assets are supported on CoinGecko?
  - id: rwas-markets
    intent: List RWAs with market data
    question: What is the price, market cap and volume of supported tokenized assets?
  - id: rwas-id
    intent: Get an RWA's metadata and market data
    question: What is the full metadata and market data for one tokenized asset?
  - id: rwas-id-tickers
    intent: Get RWA token tickers on CEX and DEX
    question: Where are the tokens of a tokenized asset traded on centralized and decentralized exchanges?
  - id: rwas-id-market-chart
    intent: Get an RWA's historical price chart
    question: How has a tokenized asset's price changed over time?
  - id: rwas-issuers-list
    intent: List RWA issuers
    question: Who issues tokenized real world assets on CoinGecko?
  - id: rwas-issuers-id
    intent: Get an RWA issuer's market data and tokens
    question: What is the market cap and volume for a tokenized asset issuer?
  phrasing_ops: 7
  slug: coingecko-rwas-api
- baseURL: https://pro-api.coingecko.com
  baseurl_source: declared
  description: The X402 API from CoinGecko, for x402.
  name: CoinGecko X402 API
  phrasing_intents:
  - id: onchain_simple_token_price
    intent: Get onchain DEX prices for tokens
    question: How do I get the price and market data for a token on a DEX like Uniswap or Raydium?
  - id: onchain_search_pools
    intent: Search onchain DEX pools by address or name
    question: How do I find the DEX pools a token trades on by its contract address?
  - id: onchain_network_trending_pools
    intent: Get trending onchain DEX pools
    question: Which DEX pools are trending on a network right now?
  - id: onchain_token_data_by_address
    intent: Get onchain price and liquidity for a token
    question: What is the latest price and liquidity of a token on a DEX?
  - id: simple_price_show
    intent: Get CoinGecko prices for coins
    question: How do I get the current price of Bitcoin and Ethereum in USD?
  phrasing_ops: 5
  slug: coingecko-x402-api
- baseURL: https://api.coingecko.com/api/v3
  baseurl_source: declared
  conformant_ops: 0
  description: List all asset platforms (blockchains) supported by CoinGecko.
  name: CoinGecko Asset Platforms API
  phrasing_intents:
  - id: getAssetPlatforms
    intent: List blockchains supported by CoinGecko
    question: Which blockchains and NFT platforms does CoinGecko support?
  phrasing_ops: 1
  slug: coingecko-asset-platforms-api
- baseURL: https://api.coingecko.com/api/v3
  baseurl_source: declared
  conformant_ops: 1
  description: Comprehensive coin data including current prices, market data, historical data, tickers, and OHLCV charts.
  name: CoinGecko Coins API
  phrasing_intents:
  - id: getCoinsList
    intent: List all supported coins
    question: Which coin IDs can I use in other endpoints?
  - id: getCoinsMarkets
    intent: List coins with market data
    question: What are the top coins by market cap in USD?
  - id: getCoinById
    intent: Get detailed data for one coin
    question: What is the current price and market cap of a specific coin?
  - id: getCoinTickers
    intent: Get trading pair tickers for a coin
    question: Which exchanges list a particular coin and at what price?
  - id: getCoinHistory
    intent: Get a coin's price and market data on a date
    question: What was Bitcoin's price and market cap on a given day?
  - id: getCoinMarketChart
    intent: Get a coin's price chart over a time range
    question: How has a coin's price changed over the last 30 days?
  - id: getCoinMarketChartRange
    intent: Get a coin's price chart within a date range
    question: Can I get a coin's price chart between two specific dates?
  - id: getCoinOHLC
    intent: Get OHLC candlestick data for a coin
    question: Can I get candlestick data for a coin over a time range?
  phrasing_ops: 21
  slug: coingecko-coins-api
- baseURL: https://api.coingecko.com/api/v3
  baseurl_source: declared
  description: Derivatives market data including tickers and exchange information.
  name: CoinGecko Derivatives API
  phrasing_intents:
  - id: getDerivatives
    intent: List derivative tickers across exchanges
    question: What is the open interest and basis for every futures and perpetual contract?
  - id: getDerivativesExchanges
    intent: List derivative exchanges
    question: Which derivative exchanges have the highest open interest?
  - id: getDerivativeExchangeById
    intent: Get data for one derivative exchange
    question: What is the trade volume and open interest for a specific exchange?
  - id: getDerivativeExchangesList
    intent: List derivative exchange IDs and names
    question: Which exchange IDs are supported for derivatives?
  phrasing_ops: 4
  slug: coingecko-derivatives-api
- baseURL: https://api.coingecko.com/api/v3
  baseurl_source: declared
  description: BTC exchange rates against other currencies.
  name: CoinGecko Exchange Rates API
  phrasing_intents:
  - id: getExchangeRates
    intent: Get current BTC exchange rates
    question: What is the current exchange rate of Bitcoin against all supported currencies?
  phrasing_ops: 1
  slug: coingecko-exchange-rates-api
- baseURL: https://api.coingecko.com/api/v3
  baseurl_source: declared
  description: Exchange data including volumes, tickers, and status updates.
  name: CoinGecko Exchanges API
  phrasing_intents:
  - id: getExchanges
    intent: List supported crypto exchanges
    question: Which exchanges support the most trading volume?
  - id: getExchangesList
    intent: Get exchange IDs and names
    question: What exchange IDs can I use to look up trading pairs?
  - id: getExchangeById
    intent: Get data for one exchange
    question: What volume and trust score does a specific exchange have?
  - id: getExchangeTickers
    intent: Get trading pair tickers for an exchange
    question: Which trading pairs are listed on a given exchange?
  - id: getExchangeVolumeChart
    intent: Get an exchange's volume chart
    question: How has a specific exchange's volume changed over time?
  - id: exchanges-id-volume-chart-range
    intent: Get an exchange's volume chart for a date range
    question: What was an exchange's volume between two dates?
  phrasing_ops: 6
  slug: coingecko-exchanges-api
- baseURL: https://api.coingecko.com/api/v3
  baseurl_source: declared
  description: Global cryptocurrency and DeFi market data.
  name: CoinGecko Global API
  phrasing_intents:
  - id: getGlobal
    intent: Get global crypto market data
    question: What is the total crypto market cap and volume right now?
  - id: getGlobalDeFi
    intent: Get global DeFi market data
    question: What is the total DeFi market cap and volume?
  - id: global-market-cap-chart
    intent: Get historical global market cap and volume
    question: How has the global crypto market cap changed over the last 30 days?
  phrasing_ops: 3
  slug: coingecko-global-api
- baseURL: https://api.coingecko.com/api/v3
  baseurl_source: declared
  description: NFT collection data including floor prices and market information.
  name: CoinGecko NFTs API
  phrasing_intents:
  - id: getNFTsList
    intent: List supported NFT collections
    question: Which NFT collections does CoinGecko support?
  - id: getNFTById
    intent: Get NFT collection data by ID
    question: What is the floor price and market cap of a specific NFT collection?
  - id: getNFTByContractAddress
    intent: Get NFT collection data by contract address
    question: Can I look up an NFT collection by its contract address on a blockchain?
  - id: nfts-markets
    intent: List NFTs with market data
    question: Which NFT collections have the highest market cap?
  - id: nfts-id-market-chart
    intent: Get an NFT collection's historical chart
    question: How has a collection's floor price changed over time?
  - id: nfts-contract-address-market-chart
    intent: Get an NFT contract's historical chart
    question: Can I get historical market data for an NFT contract address?
  - id: nfts-id-tickers
    intent: Get an NFT collection's latest ticker prices
    question: What is the latest floor price of an NFT collection on each marketplace?
  phrasing_ops: 7
  slug: coingecko-nfts-api
- baseURL: https://pro-api.coingecko.com/api/v3
  baseurl_source: declared
  description: The On Chain API from CoinGecko — 38 operation(s) for on chain.
  name: CoinGecko On Chain API
  phrasing_intents:
  - id: pool-address
    intent: Get a pool's data by address
    question: What are the base and quote tokens of a pool at a given address?
  - id: trending-pools-list
    intent: List trending pools across all networks
    question: Which pools are trending most right now across all networks?
  - id: trending-pools-network
    intent: List trending pools on one network
    question: What pools are trending on a single network?
  - id: top-pools-network
    intent: List top pools on a network
    question: Which pools rank highest on a network by volume?
  - id: top-pools-dex
    intent: List top pools of a DEX
    question: What are the largest liquidity pools on a decentralized exchange?
  - id: pools-megafilter
    intent: Filter pools across all networks
    question: Can I find pools with low buy tax and high holder count across all networks?
  - id: trending-search-pools
    intent: List trending pools from search
    question: Which pools are trending based on search terms?
  - id: top-pools-contract-address
    intent: List top pools of a token
    question: Which liquidity pools hold a particular token?
  phrasing_ops: 38
  slug: coingecko-on-chain-api
- baseURL: https://api.coingecko.com/api/v3
  baseurl_source: declared
  description: Check API server status
  name: CoinGecko Ping API
  phrasing_intents:
  - id: ping
    intent: Check the CoinGecko API server status
    question: Is the CoinGecko API up and responding right now?
  phrasing_ops: 1
  slug: coingecko-ping-api
- baseURL: https://api.coingecko.com/api/v3
  baseurl_source: declared
  description: Search for coins, exchanges, and categories.
  name: CoinGecko Search API
  phrasing_intents:
  - id: search
    intent: Search coins, exchanges and NFTs
    question: How do I find a cryptocurrency by name or ticker?
  - id: searchOnchainPools
    intent: Search on-chain liquidity pools
    question: Can I find a DeFi liquidity pool by its token contract address?
  - id: trending-search
    intent: List trending coins, NFTs and categories
    question: What coins and NFTs are trending right now?
  phrasing_ops: 3
  slug: coingecko-search-api
- baseURL: https://api.coingecko.com/api/v3
  baseurl_source: declared
  description: Simple price and token price lookups without the overhead of full coin data responses.
  name: CoinGecko Simple API
  phrasing_intents:
  - id: getSimplePrice
    intent: Get coin prices by ID
    question: How much is Bitcoin worth in dollars right now?
  - id: getSimpleTokenPrice
    intent: Get token prices by contract address
    question: What is the price of a token on Ethereum when I only have its contract address?
  - id: getSimpleSupportedVsCurrencies
    intent: List currencies coins can be priced in
    question: Which fiat and crypto currencies can I use as the price base?
  - id: getOnchainSimpleTokenPrice
    intent: Get on-chain token prices by contract address
    question: Can I get USD prices for several tokens on a single blockchain by contract address?
  phrasing_ops: 4
  slug: coingecko-simple-api
artifact_total: 145
asyncapis:
- description: 'Real-time cryptocurrency price streaming via WebSocket. ## Authentication Required To use this WebSocket, you need a CoinGecko Pro API key.'
  name: CoinGecko WebSocket API
  slug: coingecko-asyncapi
- description: ''
  name: Coingecko Webhooks
  slug: coingecko-webhooks
collections:
- collection_type: postman
  name: CoinGecko Crypto Market Data Asset Platforms API
  slug: postman-coingecko-asset-platforms-api
- collection_type: postman
  name: CoinGecko Crypto Market Data Asset Platforms Categories API
  slug: postman-coingecko-categories-api
- collection_type: postman
  name: CoinGecko Crypto Market Data Asset Platforms Coins API
  slug: postman-coingecko-coins-api
- collection_type: postman
  name: CoinGecko Crypto Market Data Asset Platforms Companies API
  slug: postman-coingecko-companies-api
- collection_type: postman
  name: CoinGecko Crypto Market Data Asset Platforms Contract API
  slug: postman-coingecko-contract-api
- collection_type: postman
  name: CoinGecko Crypto Market Data Asset Platforms Derivatives API
  slug: postman-coingecko-derivatives-api
- collection_type: postman
  name: CoinGecko Crypto Market Data Asset Platforms DEXes API
  slug: postman-coingecko-dexes-api
- collection_type: postman
  name: CoinGecko Crypto Market Data Asset Platforms Exchange Rates API
  slug: postman-coingecko-exchange-rates-api
- collection_type: postman
  name: CoinGecko Crypto Market Data Asset Platforms Exchanges API
  slug: postman-coingecko-exchanges-api
- collection_type: postman
  name: CoinGecko Crypto Market Data Asset Platforms Global API
  slug: postman-coingecko-global-api
- collection_type: postman
  name: CoinGecko Crypto Market Data Asset Platforms Networks API
  slug: postman-coingecko-networks-api
- collection_type: postman
  name: CoinGecko Crypto Market Data Asset Platforms NFTs API
  slug: postman-coingecko-nfts-api
- collection_type: postman
  name: CoinGecko Crypto Market Data Asset Platforms OHLCV API
  slug: postman-coingecko-ohlcv-api
- collection_type: postman
  name: CoinGecko Crypto Market Data Asset Platforms Ping API
  slug: postman-coingecko-ping-api
- collection_type: postman
  name: CoinGecko Crypto Market Data Asset Platforms Pools API
  slug: postman-coingecko-pools-api
- collection_type: postman
  name: CoinGecko Crypto Market Data Asset Platforms Search API
  slug: postman-coingecko-search-api
- collection_type: postman
  name: CoinGecko Crypto Market Data Asset Platforms Simple API
  slug: postman-coingecko-simple-api
- collection_type: postman
  name: CoinGecko Crypto Market Data Asset Platforms Token Lists API
  slug: postman-coingecko-token-lists-api
- collection_type: postman
  name: CoinGecko Crypto Market Data Asset Platforms Tokens API
  slug: postman-coingecko-tokens-api
- collection_type: postman
  name: CoinGecko Crypto Market Data Asset Platforms Trades API
  slug: postman-coingecko-trades-api
- collection_type: postman
  name: CoinGecko Crypto Market Data Asset Platforms Trending API
  slug: postman-coingecko-trending-api
- collection_type: postman
  name: CoinGecko Crypto Market Data Asset Platforms Trending Pools API
  slug: postman-coingecko-trending-pools-api
- collection_type: open
  name: CoinGecko Crypto Market Data Asset Platforms API
  slug: open-coingecko-asset-platforms-api
- collection_type: open
  name: CoinGecko Crypto Market Data Asset Platforms Categories API
  slug: open-coingecko-categories-api
- collection_type: open
  name: CoinGecko Crypto Market Data Asset Platforms Coins API
  slug: open-coingecko-coins-api
- collection_type: open
  name: CoinGecko Crypto Market Data Asset Platforms Companies API
  slug: open-coingecko-companies-api
- collection_type: open
  name: CoinGecko Crypto Market Data Asset Platforms Contract API
  slug: open-coingecko-contract-api
- collection_type: open
  name: CoinGecko Crypto Market Data API
  slug: open-coingecko-crypto-market-data-api
- collection_type: open
  name: CoinGecko Crypto Market Data Asset Platforms Derivatives API
  slug: open-coingecko-derivatives-api
- collection_type: open
  name: CoinGecko Crypto Market Data Asset Platforms DEXes API
  slug: open-coingecko-dexes-api
- collection_type: open
  name: CoinGecko Crypto Market Data Asset Platforms Exchange Rates API
  slug: open-coingecko-exchange-rates-api
- collection_type: open
  name: CoinGecko Crypto Market Data Asset Platforms Exchanges API
  slug: open-coingecko-exchanges-api
- collection_type: open
  name: CoinGecko Crypto Market Data Asset Platforms Global API
  slug: open-coingecko-global-api
- collection_type: open
  name: CoinGecko Crypto Market Data Asset Platforms Networks API
  slug: open-coingecko-networks-api
- collection_type: open
  name: CoinGecko Crypto Market Data Asset Platforms NFTs API
  slug: open-coingecko-nfts-api
- collection_type: open
  name: CoinGecko Crypto Market Data Asset Platforms OHLCV API
  slug: open-coingecko-ohlcv-api
- collection_type: open
  name: CoinGecko Onchain DEX API
  slug: open-coingecko-onchain-dex-api
- collection_type: open
  name: CoinGecko Crypto Market Data Asset Platforms Ping API
  slug: open-coingecko-ping-api
- collection_type: open
  name: CoinGecko Crypto Market Data Asset Platforms Pools API
  slug: open-coingecko-pools-api
- collection_type: open
  name: CoinGecko Pro API
  slug: open-coingecko-pro-api
- collection_type: open
  name: CoinGecko Crypto Market Data Asset Platforms Search API
  slug: open-coingecko-search-api
- collection_type: open
  name: CoinGecko Crypto Market Data Asset Platforms Simple API
  slug: open-coingecko-simple-api
- collection_type: open
  name: CoinGecko Crypto Market Data Asset Platforms Token Lists API
  slug: open-coingecko-token-lists-api
- collection_type: open
  name: CoinGecko Crypto Market Data Asset Platforms Tokens API
  slug: open-coingecko-tokens-api
- collection_type: open
  name: CoinGecko Crypto Market Data Asset Platforms Trades API
  slug: open-coingecko-trades-api
- collection_type: open
  name: CoinGecko Crypto Market Data Asset Platforms Trending API
  slug: open-coingecko-trending-api
- collection_type: open
  name: CoinGecko Crypto Market Data Asset Platforms Trending Pools API
  slug: open-coingecko-trending-pools-api
common:
- group: design
  href: https://artifacts.apis.io/coingecko/asyncapi/coingecko-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/coingecko-webhooks.yml
- group: design
  href: https://artifacts.apis.io/coingecko/rules/coingecko-rules.yml
  title: ''
  type: Spectral
  url: rules/coingecko-rules.yml
- group: design
  href: https://artifacts.apis.io/coingecko/rules/coingecko-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/coingecko-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/coingecko/rules/coingecko-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/coingecko-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/coingecko/vocabulary/coingecko-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coingecko-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/coingecko/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/coingecko/data-model/coingecko-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coingecko-data-model.yml
- group: build
  href: https://artifacts.apis.io/coingecko/cli/coingecko-cli.yml
  title: ''
  type: CLI
  url: cli/coingecko-cli.yml
- group: operate
  href: https://artifacts.apis.io/coingecko/changelog/coingecko-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/coingecko-changelog.yml
- group: design
  href: https://artifacts.apis.io/coingecko/errors/coingecko-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coingecko-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coingecko/conformance/coingecko-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coingecko-conformance.yml
- group: other
  href: https://artifacts.apis.io/coingecko/overlays/coingecko-asset-platforms-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coingecko-asset-platforms-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/coingecko/llms/coingecko-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coingecko-llms.txt
- group: other
  href: https://artifacts.apis.io/coingecko/a2a/coingecko-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/coingecko-a2a.yml
- group: agent
  href: https://artifacts.apis.io/coingecko/mcp/coingecko-coingecko-typescript-api-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coingecko-coingecko-typescript-api-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coingecko/well-known/coingecko-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coingecko-well-known.yml
- group: other
  href: https://artifacts.apis.io/coingecko/hosts/coingecko-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coingecko-hosts.yml
- group: build
  href: https://artifacts.apis.io/coingecko/integrations/coingecko-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/coingecko-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/coingecko/vendors/coingecko-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coingecko-vendors.yml
- group: build
  href: https://artifacts.apis.io/coingecko/packages/coingecko-packages.yml
  title: ''
  type: SDKs
  url: packages/coingecko-packages.yml
- group: build
  href: https://artifacts.apis.io/coingecko/packages/coingecko-packages.yml
  title: ''
  type: Packages
  url: packages/coingecko-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.coingecko.com/en/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.coingecko.com/changelog
- group: other
  href: https://artifacts.apis.io/coingecko/capabilities/coingecko-capability-edges.yml
  title: CoinGecko Business Capability Map
  type: CapabilityMap
  url: capabilities/coingecko-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/coingecko/plans/coingecko-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coingecko-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/coingecko/rate-limits/coingecko-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coingecko-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coingecko/finops/coingecko-finops.yml
  title: ''
  type: FinOps
  url: finops/coingecko-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/coingecko/overview
- group: agent
  href: https://artifacts.apis.io/coingecko/agentic-access/coingecko-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coingecko-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/coingecko/security/coingecko-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coingecko-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/coingecko/authentication/coingecko-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coingecko-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coingecko
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coingecko
- group: start
  title: ''
  type: Portal
  url: https://www.coingecko.com/en/api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coingecko.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.coingecko.com/en/api/pricing
- group: company
  title: ''
  type: Website
  url: https://www.coingecko.com
- group: company
  title: ''
  type: Blog
  url: https://blog.coingecko.com
- group: operate
  title: ''
  type: Support
  url: https://support.coingecko.com
- group: start
  title: ''
  type: Login
  url: https://www.coingecko.com/en/developers/dashboard
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coingecko.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coingecko.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coingecko.com/en/privacy
- group: docs
  href: https://artifacts.apis.io/coingecko/json-schema/coingecko-coin-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/coingecko-coin-schema.json
- group: docs
  href: https://artifacts.apis.io/coingecko/json-schema/coingecko-pool-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/coingecko-pool-schema.json
- group: design
  href: https://artifacts.apis.io/coingecko/json-ld/coingecko-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coingecko-context.jsonld
- group: design
  href: https://artifacts.apis.io/coingecko/rules/coingecko-rules.yml
  title: ''
  type: Spectral Ruleset
  url: rules/coingecko-rules.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.coingecko.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/coingecko/terms/coingecko-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coingecko-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coingecko/privacy/coingecko-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coingecko-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coingecko/eligibility/coingecko-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coingecko-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/coingecko/skills
created: '2026-03-20'
description: 'CoinGecko is a cryptocurrency data aggregator providing market data, analytics, and information on thousands of crypto assets, exchanges, derivatives, NFTs, and on-chain decentralized markets worldwide. The CoinGecko Developer Platform exposes three primary APIs: the public Crypto Market Data API (Demo plan and free tier), the commercial Pro API for higher rate limits and exclusive endpoints, and the Onchain DEX API powered by GeckoTerminal for decentralized exchange data across 250+ networks. Authentication uses x-cg-demo-api-key (Demo) or x-cg-pro-api-key (Pro) headers, with rate limits ranging from 30 calls per minute on Demo to 1,000 calls per minute on top Pro tiers.'
finops:
- has_sources: true
  method: derived
  name: CoinGecko Finops
  primary_unit: subscription
  service_category: ''
  slug: coingecko-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coingecko.png
json_schemas:
- name: ApiUsage
  property_count: 8
  slug: coingecko-api-usage
- name: AssetPlatform
  property_count: 5
  slug: coingecko-asset-platform
- name: CategoriesPools
  property_count: 2
  slug: coingecko-categories-pools
- name: Categories
  property_count: 0
  slug: coingecko-categories
- name: Category
  property_count: 8
  slug: coingecko-category
- name: CoinData
  property_count: 15
  slug: coingecko-coin-data
- name: CoinMarket
  property_count: 25
  slug: coingecko-coin-market
- name: CoinGecko Coin
  property_count: 17
  slug: coingecko-coin
- name: CoinSupplyBreakdown
  property_count: 5
  slug: coingecko-coin-supply-breakdown
- name: CoinsContractAddress
  property_count: 30
  slug: coingecko-coins-contract-address
- name: CompanyHolding
  property_count: 7
  slug: coingecko-company-holding
- name: DerivativeExchange
  property_count: 11
  slug: coingecko-derivative-exchange
- name: DerivativeTicker
  property_count: 14
  slug: coingecko-derivative-ticker
- name: DEX
  property_count: 3
  slug: coingecko-dex
- name: EntitiesList
  property_count: 0
  slug: coingecko-entities-list
- name: ExchangeData
  property_count: 22
  slug: coingecko-exchange-data
- name: ExchangeRate
  property_count: 4
  slug: coingecko-exchange-rate
- name: Exchange
  property_count: 12
  slug: coingecko-exchange
- name: ExchangeVolumeChart
  property_count: 0
  slug: coingecko-exchange-volume-chart
- name: GlobalData
  property_count: 10
  slug: coingecko-global-data
- name: GlobalDeFiData
  property_count: 7
  slug: coingecko-global-de-fi-data
- name: GlobalMarketCapChart
  property_count: 1
  slug: coingecko-global-market-cap-chart
- name: Insights
  property_count: 0
  slug: coingecko-insights
- name: MarketChart
  property_count: 3
  slug: coingecko-market-chart
- name: MultiNetworkTokenData
  property_count: 2
  slug: coingecko-multi-network-token-data
- name: MultiTokenData
  property_count: 2
  slug: coingecko-multi-token-data
- name: Network
  property_count: 3
  slug: coingecko-network
- name: News
  property_count: 0
  slug: coingecko-news
- name: NFTData
  property_count: 16
  slug: coingecko-nftdata
- name: NFTListItem
  property_count: 5
  slug: coingecko-nftlist-item
- name: NFTMarketChart
  property_count: 6
  slug: coingecko-nftmarket-chart
- name: NFTsMarkets
  property_count: 0
  slug: coingecko-nfts-markets
- name: NFTTickers
  property_count: 1
  slug: coingecko-nfttickers
- name: CoinGecko Onchain Liquidity Pool
  property_count: 4
  slug: coingecko-pool
- name: PoolSearch
  property_count: 2
  slug: coingecko-pool-search
- name: PublicTreasuryEntityChart
  property_count: 2
  slug: coingecko-public-treasury-entity-chart
- name: PublicTreasuryEntity
  property_count: 12
  slug: coingecko-public-treasury-entity
- name: PublicTreasury
  property_count: 0
  slug: coingecko-public-treasury
- name: PublicTreasuryTransactionHistory
  property_count: 1
  slug: coingecko-public-treasury-transaction-history
- name: RwasIdMarketChart
  property_count: 3
  slug: coingecko-rwas-id-market-chart
- name: RwasID
  property_count: 10
  slug: coingecko-rwas-id
- name: RwasIdTickers
  property_count: 2
  slug: coingecko-rwas-id-tickers
- name: RwasIssuersID
  property_count: 8
  slug: coingecko-rwas-issuers-id
- name: RwasList
  property_count: 0
  slug: coingecko-rwas-list
- name: RwasMarkets
  property_count: 0
  slug: coingecko-rwas-markets
- name: Ticker
  property_count: 17
  slug: coingecko-ticker
- name: TokenData
  property_count: 2
  slug: coingecko-token-data
- name: TokenInfo
  property_count: 3
  slug: coingecko-token-info
- name: TokenLists
  property_count: 6
  slug: coingecko-token-lists
- name: Token
  property_count: 3
  slug: coingecko-token
- name: Trade
  property_count: 3
  slug: coingecko-trade
- name: TrendingSearch
  property_count: 3
  slug: coingecko-trending-search
jsonld:
- class_count: 0
  name: Coingecko Context
  property_count: 7
  slug: coingecko-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.api.coingecko.com over HTTP.
  name: CoinGecko MCP Server
  slug: coingecko
- description: Remote MCP server at mcp.coingecko.com over HTTP.
  name: CoinGecko MCP Server
  slug: coingecko-2
- description: Remote MCP server at mcp.pro-api.coingecko.com over HTTP.
  name: CoinGecko MCP Server
  slug: coingecko-3
modified: '2026-05-29'
name: CoinGecko
nav: Providers
network: true
overview: 'CoinGecko publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Categories API, Companies API, Contract API, and 27 more. Tagged areas include CoinGecko, Aggregator, Blockchain, Cryptocurrency, and Decentralized Exchanges.


  The CoinGecko catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  CoinGecko''s developer surface includes CLI, changelog, authentication, developer portal, documentation, pricing, engineering blog, and 45 more developer resources.'
plans:
- name: CoinGecko Plans Pricing
  plan_count: 10
  slug: coingecko-plans-pricing
- name: CoinGecko Price Estimates
  plan_count: 0
  slug: coingecko-price-estimates
random_paper: 26
rate_limits:
- limit_count: 9
  name: CoinGecko Rate Limits
  slug: coingecko-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: CoinGecko — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 8
  slug: coingecko-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: CoinGecko — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: coingecko-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: CoinGecko API Rules
  rule_count: 10
  severity_counts:
    error: 3
    hint: 0
    info: 2
    warn: 5
  slug: coingecko-rules
score:
  band: strong
  composite: 64.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 20.6
      score: 26.1
      weight: 0.15
    base: 63.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.21
  coverage:
    artifact_dirs: 45
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 71.7
    developer_ergonomics: 58.6
    discoverability: 91.7
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 93.3
      total: 30
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/coingecko/coingecko-2026-06-20T174737.png
security:
- kind: authentication
  name: CoinGecko Authentication
  slug: coingecko-authentication
  summary_line: apiKey · 4 schemes
- kind: domain-security
  name: CoinGecko Domain Security
  slug: coingecko-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: coingecko
tags:
- CoinGecko
- Aggregator
- Blockchain
- Cryptocurrency
- Decentralized Exchanges
- DeFi
- Decentralized Exchange
- Liquidity Pools
- Market Data
- NFT
- On-Chain Data
- Prices
- Real-Time
website: https://www.coingecko.com
---
