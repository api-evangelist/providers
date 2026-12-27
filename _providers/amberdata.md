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
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 34.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Amberdata Agentic Access
  operation_count: 240
  slug: amberdata-agentic-access
  summary_line: 240 operations
api_count: 10
apis:
- baseURL: wss://ws.web3api.io
  baseurl_source: declared
  description: Low-latency real-time WebSocket streaming over a JSON-RPC 2.0 subscribe interface for spot trades and prices, DEX data, and on-chain events, authenticated with the x-api-key header.
  name: Amberdata WebSocket Streaming API
  slug: websocket-streaming
- baseURL: https://api.amberdata.com
  baseurl_source: contract
  description: Decentralized finance (DEX and lending) data.
  name: Amberdata DeFi API
  phrasing_intents:
  - id: getDefiDexTrades
    intent: Get DEX trade history for a pair
    question: How do I get Uniswap V3 trade history for ETH/USD?
  - id: getDefiLendingProtocols
    intent: Get lending protocol metrics
    question: What are the lending protocol metrics across DeFi markets?
  phrasing_ops: 2
  slug: amberdata-defi-api
- baseURL: https://api.amberdata.com/markets/derivatives
  baseurl_source: declared
  description: Futures and perpetuals market data and derivatives analytics (funding rates, open interest, liquidations, basis).
  name: Amberdata Futures API
  phrasing_intents:
  - id: getFuturesExchangesReference
    intent: List futures instruments across exchanges
    question: Which base and quote symbols trade futures contracts on a given exchange?
  - id: getFuturesTickers
    intent: Get the ticker for a futures contract
    question: What is the current price and volume of a futures contract?
  - id: getFuturesFundingRates
    intent: Get funding rates for a futures contract
    question: What is the funding rate for a futures contract?
  - id: getFuturesOpenInterest
    intent: Get open interest for a futures contract
    question: How much open interest does a futures contract have?
  - id: getFuturesLiquidations
    intent: Get liquidation events for a futures contract
    question: Which positions were liquidated on a futures contract?
  - id: futures-exchanges-pairs
    intent: Get trading activity timelines for futures instruments
    question: Can I get funding rates, liquidations and long/short ratios for a futures contract?
  - id: futures-exchanges-reference
    intent: Get reference data for futures instruments
    question: What are the base and quote symbols for a futures contract?
  - id: futures-funding-rates-information
    intent: Get funding rate period dates for futures
    question: When does funding data exist for a futures contract?
  phrasing_ops: 29
  slug: amberdata-futures-api
- baseURL: https://api.amberdata.com
  baseurl_source: contract
  description: On-chain blockchain data (blocks, transactions, addresses, tokens).
  name: Amberdata On-Chain API
  phrasing_intents:
  - id: getBlocks
    intent: Get block information for a blockchain
    question: What block number, hash and timestamp did a particular block on Ethereum have?
  - id: getTransactions
    intent: Get transaction data for a blockchain
    question: How do I see the sending and receiving addresses, fees and amounts of transactions on a blockchain?
  - id: getTransaction
    intent: Get one transaction by hash
    question: What happened in a specific transaction on a blockchain?
  - id: getAddressBalances
    intent: Get an address's balances on a blockchain
    question: What is the balance of an address on a blockchain?
  - id: getAddressTransactions
    intent: Get transactions for an address
    question: Which transactions has a particular address sent or received?
  - id: getTokenInformation
    intent: Get token information
    question: What is the name, symbol, decimals and supply of a token?
  - id: getTokenTransfers
    intent: Get token transfers for a token
    question: Who sent and received a token over a time range?
  - id: getTokenHolders
    intent: Get token holders
    question: How many holders does a token have and who are they?
  phrasing_ops: 8
  slug: amberdata-on-chain-api
- baseURL: https://api.amberdata.com/markets/derivatives
  baseurl_source: declared
  description: Options market data and volatility analytics (implied volatility, Greeks, surfaces, term structures).
  name: Amberdata Options API
  phrasing_intents:
  - id: getOptionsExchangesReference
    intent: List options exchanges and instruments
    question: Which exchanges offer options contracts and what instruments are available?
  - id: getOptionsTrades
    intent: Get options trades for an instrument
    question: What trades happened on a specific options contract?
  - id: getOptionsOrderBookSnapshots
    intent: Get options order book snapshots
    question: What were the bid and ask levels on an options contract at a past moment?
  - id: options-exchanges-pairs
    intent: List options contract symbols and data types
    question: Which options contracts are available on an exchange and what data types cover them?
  - id: options-exchanges-reference
    intent: Get reference details for options contracts
    question: What strike, expiration and settlement type does an options contract have?
  - id: options-liquidations-information
    intent: Check options liquidation data availability
    question: Which exchanges have options liquidation data and when?
  - id: options-liquidations-historical
    intent: Get historical options liquidations
    question: Which options contracts were liquidated and at what price?
  - id: options-ohlcv-information
    intent: Check options OHLCV data availability
    question: Which exchanges have options OHLCV data and when?
  phrasing_ops: 21
  slug: amberdata-options-api
- baseURL: https://api.amberdata.com/markets
  baseurl_source: contract
  description: Spot market analytics across supported exchanges (order-book depth, trade analytics).
  name: Amberdata Spot API
  phrasing_intents:
  - id: getSpotExchangesReference
    intent: List spot exchanges and pairs
    question: Which spot exchanges and trading pairs does Amberdata support?
  - id: getSpotPriceLatest
    intent: Get the latest spot price for a pair
    question: What is the current spot price for BTC/USD?
  - id: getSpotOhlcvHistorical
    intent: Get historical spot OHLCV for a pair
    question: Can I pull candlestick history for a spot pair over a date range?
  - id: getSpotTickers
    intent: Get spot bid and ask for a pair
    question: What is the best bid and ask for BTC/USD right now?
  - id: getSpotTrades
    intent: Get historical spot trades for a pair
    question: Can I pull the trade history for a spot pair?
  - id: getSpotOrderBookSnapshots
    intent: Get spot order book snapshots for a pair
    question: Can I get order book snapshots for a spot pair over a date range?
  - id: spot-prices-assets-information
    intent: List spot price assets and time ranges
    question: Which spot price assets are available and when does each start?
  - id: spot-vwap-assets-historical
    intent: Get historical VWAP for an asset
    question: Can I get the volume-weighted average price for an asset over a date range?
  phrasing_ops: 18
  slug: amberdata-spot-api
- baseURL: https://api.amberdata.com/blockchains
  baseurl_source: declared
  description: The Addresses API from Amberdata — 10 operation(s) for addresses.
  name: Amberdata Addresses API
  phrasing_intents:
  - id: get-token-balances
    intent: Get historical token balances for an address
    question: How has a wallet's token balance changed over time?
  - id: get-address-tokens
    intent: Get an address's latest token holdings
    question: Which tokens does a wallet hold right now?
  - id: address-balances-batch
    intent: Get latest balances for many addresses
    question: How do I get the total ETH and token value of a whole portfolio in one call?
  - id: address-balances
    intent: Get an address's latest ETH and token balances
    question: What is the current ETH balance and token holdings of a wallet?
  - id: get-historical-account-balances
    intent: Get historical ETH balances for an address
    question: How has a wallet's ETH balance changed over time?
  - id: get-current-account-balance
    intent: Get an address's current ETH balance
    question: What is the current ETH balance of a wallet?
  - id: portfolio
    intent: Get an address's portfolio composition
    question: What does a wallet's portfolio look like, including native and token holdings?
  - id: get-address-transactions
    intent: Get transactions involving an address
    question: Which transactions involved a wallet as sender or recipient?
  phrasing_ops: 10
  slug: amberdata-addresses-api
- baseURL: https://api.amberdata.com/blockchains
  baseurl_source: declared
  description: The Blocks API from Amberdata — 1 operation(s) for blocks.
  name: Amberdata Blocks API
  phrasing_intents:
  - id: blocks-metrics-historical
    intent: Get historical block metrics for a blockchain
    question: How many blocks were mined on a blockchain over a date range?
  phrasing_ops: 1
  slug: amberdata-blocks-api
- baseURL: https://api.amberdata.com/arc
  baseurl_source: declared
  description: The Classifications API from Amberdata — 1 operation(s) for classifications.
  name: Amberdata Classifications API
  phrasing_intents:
  - id: asset-reference-classification-list-classifications
    intent: List asset classifications
    question: What are the latest classifications for assets in ARC?
  phrasing_ops: 1
  slug: amberdata-classifications-api
- baseURL: https://api.amberdata.com/blockchains
  baseurl_source: declared
  description: The Contracts API from Amberdata — 1 operation(s) for contracts.
  name: Amberdata Contracts API
  phrasing_intents:
  - id: get-contract-details
    intent: Get a contract's ABI, bytecode and source
    question: What ABI and bytecode does a contract address have?
  phrasing_ops: 1
  slug: amberdata-contracts-api
- baseURL: https://api.amberdata.com/markets/spot/analytics
  baseurl_source: declared
  description: The Depth API from Amberdata — 7 operation(s) for depth.
  name: Amberdata Depth API
  phrasing_intents:
  - id: spot-analytics-information-order-book-depth
    intent: List spot order book depth instruments
    question: Which exchanges and currency pairs have spot order book depth data?
  - id: spot-analytics-order-book-depth-bid-ask-spread
    intent: Get the bid-ask spread for a pair
    question: What is the bid-ask spread for BTC/USD on Binance?
  - id: spot-analytics-order-book-depth-average
    intent: Average order book depth per level
    question: How deep is the order book on average per level?
  - id: spot-analytics-order-book-depth
    intent: Get percentage depth profiles
    question: What does the order book structure look like within a percentage range of the best bid and ask?
  - id: spot-analytics-order-book-depth-dashboard
    intent: Average depth across exchanges over time
    question: What is the average order book depth across exchanges over the last 24 hours?
  - id: spot-analytics-order-book-depth-lwap
    intent: Get the liquidity weighted average price
    question: What would my average execution price be if I swept the book to a given depth?
  - id: spot-analytics-order-book-depth-pressure
    intent: Measure order book pressure
    question: Is there more buy or sell pressure in the book?
  phrasing_ops: 7
  slug: amberdata-depth-api
- baseURL: https://api.amberdata.com/defi
  baseurl_source: declared
  description: The Lending API from Amberdata — 10 operation(s) for lending.
  name: Amberdata Lending API
  phrasing_intents:
  - id: defi-lending-protocol-lens
    intent: Get all actions on a lending protocol
    question: What happened on a DeFi lending protocol over a time range?
  - id: defi-lending-wallet-lens
    intent: Get a wallet's actions on a lending protocol
    question: What has a particular wallet done on a lending protocol?
  - id: defi-lending-asset-lens
    intent: Get actions for one asset on a lending protocol
    question: What has happened to a specific token on a lending protocol?
  - id: defi-lending-governance-lens
    intent: Get governance actions on a lending protocol
    question: What governance proposals have been voted on for a lending protocol?
  - id: defi-lending-information-protocols
    intent: List supported lending protocols
    question: Which DeFi lending protocols does the data support?
  - id: defi-lending-information-assets
    intent: List supported lending assets
    question: Which tokens can be lent or borrowed on supported lending protocols?
  - id: lending-protocol-metrics-summary
    intent: Get summary metrics for a lending protocol
    question: What are the total deposits and borrows on a lending protocol?
  - id: lending-asset-summary-metrics
    intent: Get summary metrics for an asset market
    question: What are the total deposits and borrows for a token on a lending protocol?
  phrasing_ops: 10
  slug: amberdata-lending-api
- baseURL: https://api.amberdata.com/market/defi
  baseurl_source: declared
  description: The Liquidity API from Amberdata — 1 operation(s) for liquidity.
  name: Amberdata Liquidity API
  phrasing_intents:
  - id: defi-liquidity-information
    intent: List supported liquidity exchange-pairs
    question: Which exchanges and pairs support liquidity provision?
  phrasing_ops: 1
  slug: amberdata-liquidity-api
- baseURL: https://api.amberdata.com/market/defi
  baseurl_source: declared
  description: The Ohlcv API from Amberdata — 2 operation(s) for ohlcv.
  name: Amberdata Ohlcv API
  phrasing_intents:
  - id: defi-ohlcv-latest
    intent: Get the latest OHLC for a pool
    question: What was the most recent open, high, low and close for a pool?
  - id: defi-ohlcv-historical
    intent: Get OHLC history for a pool
    question: Can I get a time series of open, high, low and close for a pool?
  phrasing_ops: 2
  slug: amberdata-ohlcv-api
- baseURL: https://api.amberdata.com/markets
  baseurl_source: declared
  description: The Prices API from Amberdata — 4 operation(s) for prices.
  name: Amberdata Prices API
  phrasing_intents:
  - id: instrument-pair-information
    intent: List exchange pairs available for price data
    question: Which exchange pairs can I get spot price data for?
  - id: asset-information
    intent: List exchanges that carry an asset
    question: Which exchanges carry a given cryptocurrency?
  - id: asset-price-new
    intent: Get a weighted price for an asset
    question: What is the weighted price of Bitcoin across exchanges?
  - id: pair-price-new
    intent: Get spot price for a crypto pair
    question: What is the current spot price of BTC/USDT?
  phrasing_ops: 4
  slug: amberdata-prices-api
- baseURL: https://api.amberdata.com/arc
  baseurl_source: declared
  description: The Search API from Amberdata — 1 operation(s) for search.
  name: Amberdata Search API
  phrasing_intents:
  - id: asset-reference-classification-search-assets
    intent: Search assets by reference or classification
    question: How do I find all assets tagged with a given classification?
  phrasing_ops: 1
  slug: amberdata-search-api
- baseURL: https://api.amberdata.com/defi
  baseurl_source: declared
  description: The Stablecoins API from Amberdata — 1 operation(s) for stablecoins.
  name: Amberdata Stablecoins API
  phrasing_intents:
  - id: stablecoins-in-defi-lending-aggregate-insights
    intent: Get a stablecoin's lending metrics across DeFi
    question: How much of a stablecoin is locked in DeFi lending across protocols?
  phrasing_ops: 1
  slug: amberdata-stablecoins-api
- baseURL: https://api.amberdata.com/market/metrics
  baseurl_source: declared
  description: The Supply API from Amberdata — 2 operation(s) for supply.
  name: Amberdata Supply API
  phrasing_intents:
  - id: market-metrics-asset-supply-latest
    intent: Get the latest supply of a token
    question: What is the latest circulating supply of Bitcoin?
  - id: market-metrics-asset-supply-historical
    intent: Get historical supply data for a token
    question: How has the supply of Ethereum changed since October 2019?
  phrasing_ops: 2
  slug: amberdata-supply-api
- baseURL: https://api.amberdata.com/blockchains
  baseurl_source: declared
  description: The Tokens API from Amberdata — 6 operation(s) for tokens.
  name: Amberdata Tokens API
  phrasing_intents:
  - id: get-historical-token-supply
    intent: Get a token address's supply history
    question: How has the supply of a token address changed over time?
  - id: token-metrics-historical
    intent: Get a token's historical metrics
    question: What have been a token's price and volume over time?
  - id: get-token-transfers
    intent: List token transfers for an address
    question: Who has sent or received a particular token?
  - id: get-token-holders
    intent: Get the current holders of a token
    question: Who holds a token right now?
  - id: token-metrics-latest
    intent: Get a token's latest metrics
    question: What is a token's latest price and volume?
  - id: get-token-supply-latest
    intent: Get a token address's latest supply
    question: What is the current supply of a token address?
  phrasing_ops: 6
  slug: amberdata-tokens-api
- baseURL: https://api.amberdata.com/markets/spot/analytics
  baseurl_source: declared
  description: The Trade API from Amberdata — 6 operation(s) for trade.
  name: Amberdata Trade API
  phrasing_intents:
  - id: spot-analytics-information-trade-analytics-pairs
    intent: List spot pairs available for Trade Analytics
    question: Which spot trading pairs does Trade Analytics support on Binance?
  - id: spot-analytics-information-trade-exchange-support-per-pair
    intent: Find exchanges that support a pair in Trade Analytics
    question: Which exchanges provide Trade Analytics data for BTC/USDT?
  - id: spot-analytics-trade-frequency
    intent: Get 1-minute trade frequency by size
    question: How many trades of each size happened on Binance in a minute?
  - id: spot-analytics-trade-pressure
    intent: Get net trade pressure by size
    question: Which side of the market is more aggressive for BTC/USDT?
  - id: get_tradevwapglobal
    intent: Get global VWAP for a pair
    question: What is the volume-weighted average price for BTC/USDT on Binance?
  - id: spot-analytics-vwap-twap
    intent: Get VWAP and TWAP for spot
    question: What was the volume-weighted average price of BTC/USDT on Binance?
  phrasing_ops: 6
  slug: amberdata-trade-api
- baseURL: https://api.amberdata.com/blockchains
  baseurl_source: declared
  description: The Transactions API from Amberdata — 1 operation(s) for transactions.
  name: Amberdata Transactions API
  phrasing_intents:
  - id: transactions-metrics-historical
    intent: Get historical transaction metrics
    question: How many confirmed transactions happened on a blockchain last month?
  phrasing_ops: 1
  slug: amberdata-transactions-api
- baseURL: https://api.amberdata.com/arc
  baseurl_source: declared
  description: The Updates API from Amberdata — 1 operation(s) for updates.
  name: Amberdata Updates API
  phrasing_intents:
  - id: asset-reference-classifications-list-updates
    intent: List asset and instrument updates
    question: What assets and instruments were added to ARC recently?
  phrasing_ops: 1
  slug: amberdata-updates-api
- baseURL: https://api.amberdata.com/markets/spot/analytics
  baseurl_source: declared
  description: The Volumes API from Amberdata — 2 operation(s) for volumes.
  name: Amberdata Volumes API
  phrasing_intents:
  - id: spot-analytics-volumes-exchange
    intent: Get an asset's USD volume across exchanges
    question: How much volume has BTC traded on exchanges, converted to USD?
  - id: getVolumesExchange
    intent: Get total USD volume per exchange
    question: Which exchanges have the most USD volume overall?
  phrasing_ops: 2
  slug: amberdata-volumes-api
- baseURL: https://api.amberdata.com/blockchains
  baseurl_source: declared
  description: The Analytics API from Amberdata, for analytics.
  name: Amberdata Analytics API
  phrasing_intents:
  - id: stablecoins-information-gold
    intent: List supported stablecoins and insights
    question: Which stablecoins are supported across the chains?
  - id: stablecoin-transfers-hourly-gold
    intent: Analyze stablecoin transfers across chains
    question: How much stablecoin value moved across chains hourly?
  - id: analytics-assets-information
    intent: List assets supported for on-chain analytics
    question: Which assets can I run on-chain analytics on?
  - id: analytics-asset-marketcap
    intent: Get an asset's market cap over time
    question: What has been the market cap of an asset over time?
  - id: derivatives-information-instruments
    intent: List options instruments on exchanges
    question: Which options instruments are listed on an exchange?
  - id: derivatives-futures-perpetuals-information
    intent: List perpetual and futures instruments per exchange
    question: Which perpetual and futures contracts exist per exchange?
  - id: getAnalyticsFuturesPerpetualsDepthInformation
    intent: Get order book depth for perpetuals
    question: What is the order book depth for a perpetual contract?
  - id: derivatives-futures-perpetuals-trade-aggregation
    intent: Summarize perpetual trading volume by currency
    question: How much trading volume do perpetuals have for a currency?
  phrasing_ops: 73
  slug: amberdata-analytics-api
- baseURL: https://api.amberdata.com/defi
  baseurl_source: declared
  description: The DEX API from Amberdata, for dex.
  name: Amberdata DEX API
  phrasing_intents:
  - id: uniswap-v3-liquidity-distribution
    intent: See how liquidity is distributed in a Uniswap v3 pool
    question: How is the liquidity in a Uniswap v3 pool spread across price ranges?
  - id: defi-ohlcv-information
    intent: List DEX pairs with OHLCV data
    question: Which DEX pairs can I get OHLCV data for?
  - id: dex-trades-all-blockchains
    intent: Get historical DEX trades across chains
    question: Can I pull historical trades from every DEX on a blockchain?
  - id: dex-all-blockchains-information
    intent: List supported DEX liquidity pools
    question: Which liquidity pools exist on a blockchain?
  - id: defi-information-dex-exchanges
    intent: List supported DEX protocols
    question: Which DEX protocols does AmberData support?
  - id: defi-information-dex-pairs
    intent: List DEX pairs for a protocol
    question: What token pairs are available on a DEX?
  phrasing_ops: 6
  slug: amberdata-dex-api
- baseURL: https://api.amberdata.com/arc
  baseurl_source: declared
  description: The Exchanges API from Amberdata, for exchanges.
  name: Amberdata Exchanges API
  phrasing_intents:
  - id: asset-reference-classification-exchange-statistics
    intent: Get exchange instrument statistics
    question: What is the latest known volume and open interest for each exchange instrument?
  - id: market-metrics-exchanges-assets-volumes-historical
    intent: Get historical daily asset volume per exchange
    question: How much daily volume has a given asset had on an exchange over the past month?
  - id: market-metrics-exchanges-pairs-volumes-historical
    intent: Get daily trading volume history for exchange pairs
    question: What was the daily volume of a trading pair on an exchange over a past date range?
  - id: market-metrics-exchanges-pairs-volumes-latest
    intent: Get the latest 24h rolling pair volume
    question: What is the most recent 24-hour rolling volume for BTC/USD on an exchange?
  - id: market-metrics-exchanges-assets-volumes-latest
    intent: Get latest rolling 24h asset volume on an exchange
    question: What is the current 24-hour rolling volume for each asset on an exchange?
  phrasing_ops: 5
  slug: amberdata-exchanges-api
- baseURL: https://api.amberdata.com/blockchains
  baseurl_source: declared
  description: The Market Cap API from Amberdata, for market cap.
  name: Amberdata Market Cap API
  phrasing_intents:
  - id: marketcap
    intent: Get market cap for tokens
    question: What is the market cap of Bitcoin and Ethereum?
  phrasing_ops: 1
  slug: amberdata-market-cap-api
- baseURL: https://api.amberdata.com/blockchains
  baseurl_source: declared
  description: The Metrics API from Amberdata, for metrics.
  name: Amberdata Metrics API
  phrasing_intents:
  - id: blockchains-metrics-latest
    intent: Get latest metrics for a blockchain
    question: Can I get the most recent metrics for Bitcoin or Ethereum?
  - id: defi-metrics-exchanges-latest
    intent: Get latest metrics for a DEX
    question: What are the latest daily metrics for a decentralized exchange?
  - id: defi-metrics-exchanges-historical
    intent: Get historical metrics for a DEX
    question: What were a decentralized exchange's daily metrics over a date range?
  - id: defi-metrics-assets-latest
    intent: Get the latest daily metrics for a token on a DEX
    question: What is the most recent daily price and volume for DAI on Uniswap?
  - id: defi-metrics-assets-historical
    intent: Get historical daily metrics for a token on a DEX
    question: Can I pull past daily metrics for DAI on a specific exchange over a date range?
  - id: defi-metrics-pairs-latest
    intent: Get minute-by-minute metrics for a DEX pair
    question: What are the minute-by-minute metrics for a DEX pair?
  - id: defi-metrics-pairs-historical
    intent: Get historical daily metrics for a trading pair
    question: Can I get daily metrics for the DAI/ETH pair?
  phrasing_ops: 7
  slug: amberdata-metrics-api
artifact_total: 64
asyncapis:
- description: AsyncAPI 2.6 description of Amberdata's **real-time WebSocket streaming** surface. Unlike the Groq reference (which exposes no WebSocket), Amberdata DOES publish a documented public WebSocket API. Cli
  name: Amberdata WebSocket Streaming API
  slug: amberdata-asyncapi
collections:
- collection_type: postman
  name: Asset Reference & Classification API
  slug: postman-amberdata-arc
- collection_type: postman
  name: blockchain-api
  slug: postman-amberdata-blockchain
- collection_type: postman
  name: Amberdata DeFi API
  slug: postman-amberdata-defi-api
- collection_type: postman
  name: Defi Market API
  slug: postman-amberdata-defi-market
- collection_type: postman
  name: Defi API
  slug: postman-amberdata-defi
- collection_type: postman
  name: derivatives-api
  slug: postman-amberdata-derivatives
- collection_type: postman
  name: Amberdata DeFi Futures API
  slug: postman-amberdata-futures-api
- collection_type: postman
  name: market-api
  slug: postman-amberdata-market
- collection_type: postman
  name: Market Metrics
  slug: postman-amberdata-metrics
- collection_type: postman
  name: Amberdata DeFi On-Chain API
  slug: postman-amberdata-on-chain-api
- collection_type: postman
  name: Amberdata DeFi Options API
  slug: postman-amberdata-options-api
- collection_type: postman
  name: Pricing
  slug: postman-amberdata-price
- collection_type: postman
  name: Amberdata DeFi Spot API
  slug: postman-amberdata-spot-api
- collection_type: postman
  name: spot-analytics
  slug: postman-amberdata-spot
- collection_type: open
  name: Amberdata DeFi API
  slug: open-amberdata-defi-api
- collection_type: open
  name: Amberdata DeFi Futures API
  slug: open-amberdata-futures-api
- collection_type: open
  name: Amberdata DeFi On-Chain API
  slug: open-amberdata-on-chain-api
- collection_type: open
  name: Amberdata DeFi Options API
  slug: open-amberdata-options-api
- collection_type: open
  name: Amberdata DeFi Spot API
  slug: open-amberdata-spot-api
- collection_type: open
  name: Amberdata API
  slug: open-amberdata
common:
- group: agent
  href: https://artifacts.apis.io/amberdata/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amberdata/rules/amberdata-rules.yml
  title: ''
  type: Spectral
  url: rules/amberdata-rules.yml
- group: design
  href: https://artifacts.apis.io/amberdata/rules/amberdata-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amberdata-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amberdata/json-ld/amberdata-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amberdata-context.jsonld
- group: design
  href: https://artifacts.apis.io/amberdata/vocabulary/amberdata-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amberdata-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/amberdata/a2a/amberdata-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/amberdata-a2a.yml
- group: other
  href: https://artifacts.apis.io/amberdata/hosts/amberdata-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amberdata-hosts.yml
- group: other
  href: https://artifacts.apis.io/amberdata/vendors/amberdata-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amberdata-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.kaiko.com/news
- group: start
  title: ''
  type: Login
  url: https://app.kaiko.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.amberdata.com/markets/spot/trades/eth_usd
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amberdata/overview
- group: agent
  href: https://artifacts.apis.io/amberdata/agentic-access/amberdata-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amberdata-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amberdata/security/amberdata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amberdata-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amberdata/authentication/amberdata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amberdata-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.amberdata.io/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/amberdata
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/amberdata
- group: company
  title: ''
  type: Website
  url: https://www.kaiko.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.amberdata.io
- group: commercial
  href: https://artifacts.apis.io/amberdata/plans/amberdata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amberdata-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amberdata/rate-limits/amberdata-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amberdata-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amberdata/finops/amberdata-finops.yml
  title: ''
  type: FinOps
  url: finops/amberdata-finops.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.amberdata.io/data-dictionary/api-specs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.amberdata.io/real-time/websocket-getting-started
- group: operate
  title: ''
  type: Support
  url: mailto:support@amberdata.io
- group: commercial
  title: ''
  type: Pricing
  url: https://www.amberdata.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.amberdata.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.amberdata.io/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.amberdata.io
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.amberdata.io/changelog/api-changes
- group: operate
  href: https://artifacts.apis.io/amberdata/changelog/amberdata-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amberdata-changelog.yml
- group: build
  href: https://artifacts.apis.io/amberdata/collections/amberdata.postman_collection.json
  title: ''
  type: Postman
  url: collections/amberdata.postman_collection.json
- group: agent
  href: https://artifacts.apis.io/amberdata/llms/amberdata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amberdata-llms.txt
- group: agent
  href: https://artifacts.apis.io/amberdata/well-known/amberdata-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amberdata-well-known.yml
- group: agent
  href: https://artifacts.apis.io/amberdata/mcp/amberdata-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amberdata-mcp.yml
- group: design
  href: https://artifacts.apis.io/amberdata/conformance/amberdata-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amberdata-conformance.yml
- group: design
  href: https://artifacts.apis.io/amberdata/errors/amberdata-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amberdata-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amberdata/lifecycle/amberdata-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amberdata-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amberdata/conventions/amberdata-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amberdata-conventions.yml
- group: design
  href: https://artifacts.apis.io/amberdata/data-model/amberdata-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amberdata-data-model.yml
created: '2026-06-21'
description: Amberdata delivers institutional-grade digital asset and blockchain data through its REST API at https://api.amberdata.com. Coverage spans spot market data (prices, OHLCV, tickers, trades, order books), derivatives across futures and options (funding rates, open interest, liquidations, implied volatility, Greeks), DeFi (DEX trades and lending), and on-chain blockchain data (blocks, transactions, addresses, tokens, transfers), plus low-latency WebSocket streaming.
finops:
- has_sources: true
  method: generated
  name: Amberdata Finops
  primary_unit: ''
  service_category: Analytics and Data
  slug: amberdata-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amberdata.png
json_schemas:
- name: ApiResponse
  property_count: 4
  slug: amberdata-api-response
jsonld:
- class_count: 1
  name: Amberdata Context
  property_count: 4
  slug: amberdata-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.amberdata.io over HTTP; 3 tools listed.
  name: Amberdata MCP Server
  slug: amberdata-docs
modified: '2026-07-22'
name: Amberdata
nav: Providers
network: true
overview: 'Amberdata publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including WebSocket Streaming API, DeFi API, Futures API, and 25 more. Tagged areas include Cryptocurrency, Blockchain, Market Data, Digital Assets, and Derivatives.


  The Amberdata catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Amberdata''s developer surface includes authentication, engineering blog, documentation, API reference, getting-started guide, support, pricing, and 34 more developer resources.'
plans:
- name: Amberdata Plans Pricing
  plan_count: 2
  slug: amberdata-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 3
  name: Amberdata Rate Limits
  slug: amberdata-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: Amberdata — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 8
  slug: amberdata-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Amberdata API Rules
  rule_count: 59
  severity_counts:
    error: 39
    hint: 0
    info: 4
    warn: 16
  slug: amberdata-rules
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 20.6
      score: 17.0
      weight: 0.15
    base: 48.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.98
  coverage:
    artifact_dirs: 41
    catalog_earned: 61.2
    catalog_earned_first_party: 0.0
    catalog_gap: 53.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 66.7
    developer_ergonomics: 60.9
    discoverability: 81.7
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 66.7
      total: 27
    mcp: first-party
    skills: unknown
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
screenshot: https://apis.io/screenshots/amberdata/amberdata-2026-07-22T202146.png
security:
- kind: authentication
  name: Amberdata Authentication
  slug: amberdata-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amberdata Domain Security
  slug: amberdata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: get-asset-prices-and-vwap
  slug: amberdata-asset-prices-vwap
  url: https://artifacts.apis.io/amberdata/skills/amberdata-asset-prices-vwap.md
- name: profile-an-on-chain-address
  slug: amberdata-onchain-address-portfolio
  url: https://artifacts.apis.io/amberdata/skills/amberdata-onchain-address-portfolio.md
- name: analyze-options-volatility
  slug: amberdata-options-volatility-surface
  url: https://artifacts.apis.io/amberdata/skills/amberdata-options-volatility-surface.md
- name: get-a-spot-market-snapshot
  slug: amberdata-spot-market-snapshot
  url: https://artifacts.apis.io/amberdata/skills/amberdata-spot-market-snapshot.md
slug: amberdata
tags:
- Cryptocurrency
- Blockchain
- Market Data
- Digital Assets
- Derivatives
- DeFi
- Onchain
- Real-Time
website: https://www.kaiko.com
---
