---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 3
  name: Bullish Agentic Access
  operation_count: 94
  slug: bullish-agentic-access
  summary_line: 94 operations · 29 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.exchange.bullish.com/trading-api
  baseurl_source: declared
  description: A separately published OpenAPI document carrying the 15 operations Bullish has deprecated or decommissioned — the v1 order create/cancel/get surface, v1 AMM instructions, v1 spot account reads and the
  name: Bullish Deprecated Features and APIs
  phrasing_intents:
  - id: user-get-spot-accounts
    intent: List spot accounts (deprecated)
    question: How do I list my spot accounts with the deprecated endpoint?
  - id: user-get-spot-account-by-symbol
    intent: Get a spot account by symbol (deprecated)
    question: Can I still look up one spot account by currency with the deprecated call?
  - id: submitAssetTransferCommand
    intent: Transfer an asset between accounts (deprecated)
    question: How do I transfer an asset between two of my trading accounts with the deprecated command?
  phrasing_ops: 3
  slug: deprecated-api
- baseURL: wss://api.exchange.bullish.com
  baseurl_source: declared
  description: AsyncAPI 3.0.0 document for simultaneous subscriptions to multiple L1 and L2 order books across different Bullish markets over WebSocket.
  name: Bullish WebSocket Multi-Order Book API
  slug: ws-orderbook
- baseURL: wss://api.exchange.bullish.com
  baseurl_source: declared
  description: AsyncAPI 3.0.0 document for batched anonymous trade subscriptions across multiple Bullish markets over WebSocket.
  name: Bullish WebSocket Anonymous Trades API
  slug: ws-trades
- baseURL: wss://api.exchange.bullish.com
  baseurl_source: declared
  description: AsyncAPI 3.0.0 document for simultaneous tick subscriptions across multiple Bullish markets over WebSocket.
  name: Bullish WebSocket Anonymous Ticks API
  slug: ws-ticks
- baseURL: wss://api.exchange.bullish.com
  baseurl_source: declared
  description: AsyncAPI 3.0.0 document for the real-time auction feed, delivering phase and order-imbalance data for Bullish markets with auctions enabled.
  name: Bullish WebSocket Auction Feed API
  slug: ws-auction
- baseURL: wss://api.exchange.bullish.com
  baseurl_source: declared
  description: AsyncAPI 3.0.0 document for streaming Bullish index prices, with the subscribed asset set controlled by subscription-message parameters.
  name: Bullish WebSocket Index Data API
  slug: ws-index-data
- baseURL: wss://api.exchange.bullish.com
  baseurl_source: declared
  description: AsyncAPI 3.0.0 document for the authenticated private stream — real-time orders, trades, asset accounts, trading accounts, derivatives positions, AMM instructions and market-maker-protection triggers.
  name: Bullish WebSocket Private Data API
  slug: ws-private-data
- description: The Bullish FIX order-entry, drop-copy, reference-data and trading-status surface for institutional and high-frequency clients, with session management and component definitions documented. Rejections
  name: Bullish FIX API
  slug: fix-api
- description: A small non-authenticated REST surface publishing aggregated public market data — tickers with 24-hour rolling statistics, order books, and the last 100 trades, each optionally filtered by market type
  name: Bullish Aggregator API
  slug: aggregator-api
- baseURL: https://api.exchange.bullish.com/trading-api
  baseurl_source: declared
  description: Authenticated APIs for reading account data
  name: Bullish Account Assets API
  phrasing_intents:
  - id: getAssetAccounts
    intent: List asset accounts on a trading account
    question: Which asset accounts does a given trading account hold?
  - id: getAssetAccountBySymbol
    intent: Get one asset account by symbol
    question: What is the balance of a specific asset on my trading account?
  phrasing_ops: 2
  slug: bullish-account-assets-api
- baseURL: https://api.exchange.bullish.com/trading-api
  baseurl_source: declared
  description: Authenticated APIs that allow users to Create, View and Terminate AMM instructions. Please refer to the [AMM instruction Overview Doc](https://github.com/bullish-exchange/api-docs/wiki/Automated-Marke
  name: Bullish Amm Instructions API
  phrasing_intents:
  - id: getAmmInstructions
    intent: List AMM instructions
    question: What AMM instructions are open on my account?
  - id: createAmmInstruction
    intent: Create an AMM instruction
    question: How do I create an AMM instruction to add liquidity?
  - id: getAmmInstructionByIdV2
    intent: Get an AMM instruction
    question: Can I fetch one AMM instruction by its ID?
  - id: submitTerminateAMMInstructionCommand
    intent: Terminate an AMM instruction
    question: How do I remove an AMM instruction?
  phrasing_ops: 4
  slug: bullish-amm-instructions-api
- baseURL: https://api.exchange.bullish.com/trading-api
  baseurl_source: declared
  conformant_ops: 1
  description: Non-authenticated APIs for accessing general asset data information
  name: Bullish Asset Data API
  phrasing_intents:
  - id: getAssets
    intent: List supported assets
    question: Which assets can I trade on Bullish?
  - id: getAssetBySymbol
    intent: Get an asset by symbol
    question: What is the base and quote currency for BTC?
  - id: getVolGrids
    intent: List options vol grids for all underlyings
    question: Which underlyings have options volatility grids?
  - id: getVolGridByAsset
    intent: Get the options vol grid for an underlying
    question: What is the current options volatility grid for BTC?
  phrasing_ops: 4
  slug: bullish-asset-data-api
- baseURL: https://api.exchange.bullish.com/trading-api
  baseurl_source: declared
  description: The auction-public API from Bullish — 2 operation(s) for auction-public.
  name: Bullish Auction Public API
  phrasing_intents:
  - id: getAuctionBySymbol
    intent: Get a market's auction phase
    question: What phase is the auction on for BTCUSDC?
  - id: getAuctionNoii
    intent: Get a market's net order imbalance indicator
    question: What is the net order imbalance indicator for BTCUSDC?
  phrasing_ops: 2
  slug: bullish-auction-public-api
- baseURL: https://api.exchange.bullish.com/trading-api
  baseurl_source: declared
  description: Authenticated API for submitting commands into the exchange.
  name: Bullish command entry API
  phrasing_intents:
  - id: submitCommand
    intent: Submit a trading command to the engine
    question: How do I send a buy or sell order to the trading engine?
  phrasing_ops: 1
  slug: bullish-command-entry-api
- baseURL: https://api.exchange.bullish.com/trading-api
  baseurl_source: declared
  description: Authenticated APIs for custody, [Custody Basic Examples](https://github.com/bullish-exchange/api-examples/blob/master/bullish/rest/custody_basics.py) Custody APIs have a limit of 40 requests per IP, p
  name: Bullish Custody API
  phrasing_intents:
  - id: getCustodyTransactionHistory
    intent: Get custody transaction history
    question: How do I pull my custodial transaction history?
  - id: getCustodyWithdrawalLimits
    intent: Get withdrawal limits for a crypto asset
    question: What is the maximum amount I can withdraw for a given token?
  - id: getCryptoDepositInstructions
    intent: Get crypto deposit instructions
    question: Where should I send crypto deposits to my custody wallet?
  - id: getCryptoWithdrawalInstructions
    intent: Get crypto withdrawal instructions
    question: What address and memo do I need to withdraw crypto?
  - id: getFiatDepositInstructions
    intent: Get fiat deposit bank instructions
    question: What bank details do I need to deposit fiat into custody?
  - id: getFiatWithdrawalInstructions
    intent: Get saved fiat withdrawal bank instructions
    question: Which bank accounts have I saved for fiat withdrawals from custody?
  - id: custody-initiate-self-hosted-verification
    intent: Verify a self-hosted wallet deposit
    question: How do I prove I own a self-hosted wallet by depositing into it?
  - id: custody-get-self-hosted-verifications
    intent: List self-hosted wallet verification attempts
    question: Which self-hosted wallet verification attempts have I made?
  phrasing_ops: 10
  slug: bullish-custody-api
- baseURL: https://api.exchange.bullish.com/trading-api
  baseurl_source: declared
  description: List of deprecated APIs that will be removed towards the end of Q3 2024.
  name: Bullish deprecated - q3 2024 API
  phrasing_intents:
  - id: trade-get-orders
    intent: List my open and closed orders
    question: Which orders have I placed on a particular account?
  - id: trade-create-order
    intent: Place a spot or limit order
    question: How do I submit a spot or limit order on Bullish Trading?
  - id: trade-cancel-order
    intent: Cancel an order by handle or ID
    question: Can I cancel an order using its handle instead of its ID?
  - id: trade-get-order-by-id
    intent: Get an order by its ID
    question: What are the details of one order I placed?
  - id: trade-cancel-all-open-limit-orders
    intent: Cancel every open limit order
    question: How do I cancel all my open limit orders at once?
  - id: trade-cancel-all-open-limit-orders-by-market
    intent: Cancel all open limit orders on a market
    question: Can I cancel all open limit orders on one market only?
  - id: trade-delayed-cancel-all-open-limit-orders
    intent: Cancel all open limit orders after a delay
    question: How can I set a dead man's switch that cancels all my limit orders if the connection drops?
  - id: trade-unset-delayed-cancel-all-open-limit-orders
    intent: Cancel the delayed cancel all limit orders command
    question: How do I turn off the delayed cancel-all limit orders timer?
  phrasing_ops: 12
  slug: bullish-deprecated-q3-2024-api
- baseURL: https://api.exchange.bullish.com/trading-api
  baseurl_source: declared
  description: The derivatives API from Bullish — 1 operation(s) for derivatives.
  name: Bullish Derivatives API
  phrasing_intents:
  - id: getDerivativesPositions
    intent: Get derivatives positions
    question: What derivatives positions do I hold?
  phrasing_ops: 1
  slug: bullish-derivatives-api
- baseURL: https://api.exchange.bullish.com/trading-api
  baseurl_source: declared
  description: The derivatives-public API from Bullish — 3 operation(s) for derivatives-public.
  name: Bullish Derivatives Public API
  phrasing_intents:
  - id: getOptionLadder
    intent: Get the options chain for a base symbol
    question: What options contracts are available for a given base symbol?
  - id: getOptionLadderBySymbol
    intent: Get an options ladder for a symbol
    question: What bids and offers exist at each strike and expiry for an option?
  - id: get-expiry-prices--symbol
    intent: Get expiry prices for an option or futures contract
    question: What is the expiry price and notional for an options or dated futures contract?
  phrasing_ops: 3
  slug: bullish-derivatives-public-api
- baseURL: https://api.exchange.bullish.com/trading-api
  baseurl_source: declared
  conformant_ops: 1
  description: The general API from Bullish — 2 operation(s) for general.
  name: Bullish General API
  phrasing_intents:
  - id: getNonce
    intent: Get the exchange's current nonce range
    question: What is the current nonce range for signing requests?
  - id: getExchangeTime
    intent: Get the exchange's current time
    question: What time is it on the exchange right now?
  phrasing_ops: 2
  slug: bullish-general-api
- baseURL: https://api.exchange.bullish.com/trading-api
  baseurl_source: declared
  description: The history API from Bullish — 5 operation(s) for history.
  name: Bullish History API
  phrasing_intents:
  - id: getOrdersHistoryV2
    intent: List historical orders
    question: What orders has my account placed recently?
  - id: getTradesHistory
    intent: List historical trades
    question: Which trades executed on my account?
  - id: getDerivativesSettlementHistory
    intent: Get hourly derivatives settlement history
    question: What has been the hourly settlement history for my derivatives positions?
  - id: getTransferHistory
    intent: List historical transfers
    question: What funds transfers have happened on my account?
  - id: getBorrowInterestHistory
    intent: Get hourly borrow interest history for an asset
    question: How much interest was I charged each hour on a borrowed asset?
  phrasing_ops: 5
  slug: bullish-history-api
- baseURL: https://api.exchange.bullish.com/trading-api
  baseurl_source: declared
  description: The Inter-dealer Broker (IDB) API is available to authorized inter-dealer brokers to book OTC trades on Bullish on behalf of their respective end customers.
  name: Bullish Idb API
  phrasing_intents:
  - id: idb-otc-get-delegated-accounts
    intent: List delegated trading accounts
    question: Which trading accounts have been delegated to my broker?
  - id: idb-otc-create-trade
    intent: Book an OTC trade between two clients
    question: How do I book a dual-sided OTC trade on behalf of two clients?
  - id: idb-otc-get-trades
    intent: List brokered OTC trades
    question: What OTC trades has the broker booked?
  - id: idb-otc-command-cancel
    intent: Cancel a pending OTC trade
    question: How do I cancel an OTC trade that is still pending?
  - id: idb-otc-command-update-remarks
    intent: Update remarks on an OTC trade
    question: Can I change the IDB remarks on an OTC trade after it was booked?
  phrasing_ops: 5
  slug: bullish-idb-api
- baseURL: https://api.exchange.bullish.com/trading-api
  baseurl_source: declared
  conformant_ops: 1
  description: The index-price-data API from Bullish — 2 operation(s) for index-price-data.
  name: Bullish Index Price Data API
  phrasing_intents:
  - id: getIndexPrices
    intent: Get index prices for all assets
    question: What is the current index price for every asset?
  - id: getIndexPriceBySymbol
    intent: Get an asset's index price
    question: What is the index price of Bitcoin right now?
  phrasing_ops: 2
  slug: bullish-index-price-data-api
- baseURL: https://api.exchange.bullish.com/trading-api
  baseurl_source: declared
  conformant_ops: 3
  description: Non-authenticated APIs for accessing general market data information
  name: Bullish Market Data API
  phrasing_intents:
  - id: getMarkets
    intent: List active markets
    question: What active markets are available for trading?
  - id: getMarketBySymbol
    intent: Get an active market by symbol
    question: What are the details of a single active market?
  - id: getHistoricalMarkets
    intent: List expired and historical markets
    question: Which markets have expired?
  - id: getHistoricalMarketBySymbol
    intent: Get a historical market by symbol
    question: Can I still look up a market that expired?
  - id: getMarketOrderBook
    intent: Get the order book for a market
    question: What are the buy and sell orders for a market?
  - id: getLatestMarketTrades
    intent: Get recent trades for a market
    question: What have the most recent trades been for a market?
  - id: getMarketTick
    intent: Get the current tick for a market
    question: What is the current best bid and ask for a market?
  - id: getMarketCandles
    intent: Get OHLCV candles for a market
    question: What were the price candles for a market over a time window?
  phrasing_ops: 8
  slug: bullish-market-data-api
- baseURL: https://api.exchange.bullish.com/trading-api
  baseurl_source: declared
  conformant_ops: 2
  description: The market-history-data API from Bullish — 4 operation(s) for market-history-data.
  name: Bullish Market History Data API
  phrasing_intents:
  - id: getHistoricalMarketTrades
    intent: Get historical trades for a market
    question: How do I pull past trades for a spot or perp market?
  - id: getHistoricalOptionTrades
    intent: Get historical options trades
    question: Can I get only call or put options trades?
  - id: getFundingRateHistory
    intent: Get historical funding rates for a market
    question: How do I get the hourly funding rate history for a perp market?
  - id: getHistoricalAuctionResults
    intent: Get historical auction results for a market
    question: How do I get past auction results for a market?
  phrasing_ops: 4
  slug: bullish-market-history-data-api
- baseURL: https://api.exchange.bullish.com/trading-api
  baseurl_source: declared
  description: The market-maker-protection API from Bullish — 1 operation(s) for market-maker-protection.
  name: Bullish Market Maker Protection API
  phrasing_intents:
  - id: setMmpConfiguration
    intent: Set up market maker protection
    question: How do I set up market maker protection for an asset?
  - id: getMmpConfiguration
    intent: Get a market maker protection configuration
    question: What are the MMP settings for a particular trading account?
  phrasing_ops: 2
  slug: bullish-market-maker-protection-api
- baseURL: https://api.exchange.bullish.com/trading-api
  baseurl_source: declared
  description: Authenticated APIs for interacting with orders
  name: Bullish Orders API
  phrasing_intents:
  - id: getOrdersV2
    intent: List an account's orders
    question: What orders has my account placed in the last 24 hours?
  - id: createOrderV2
    intent: Place an order
    question: How do I buy or sell a symbol at a limit price?
  - id: getOrderByIdV2
    intent: Get an order by ID
    question: What is the status of a specific order?
  - id: trade-get-order-by-client-order-id-v2
    intent: Get an order by client order ID
    question: Can I find an order using the client-generated order ID?
  - id: submitCancellationCommands
    intent: Cancel orders by sending a cancellation command
    question: How do I cancel an order through the trading engine?
  - id: submitAmendmentCommand
    intent: Amend the price or quantity of an open order
    question: Can I change the price of a GTC limit order that hasn't filled?
  phrasing_ops: 6
  slug: bullish-orders-api
- baseURL: https://api.exchange.bullish.com/trading-api
  baseurl_source: declared
  description: The OTC Clearing Facility API (OTC API) is available to customers to book trades negotiated outside of the Bullish Exchange order book to Bullish's clearing and settlement platform. Customers may agre
  name: Bullish Otc API
  phrasing_intents:
  - id: createOtcTrade
    intent: Submit an OTC trade
    question: How do I submit an OTC trade?
  - id: getOtcTrades
    intent: List OTC trades
    question: Which OTC trades have I submitted?
  - id: getOtcTradeById
    intent: Get an OTC trade
    question: What are the details of one OTC trade?
  - id: getUnconfirmedOtcTrade
    intent: Get an unconfirmed OTC trade
    question: How do I see an OTC trade my counterparty submitted?
  - id: otc-command-approve
    intent: Approve an OTC trade
    question: Can I approve an OTC trade that an inter-dealer broker submitted for me?
  - id: otc-command-cancel
    intent: Cancel or reject an OTC trade
    question: Can I cancel a pending OTC trade?
  - id: otc-get-delegated-accounts
    intent: List delegated OTC accounts
    question: Which trading accounts am I delegated to brokers?
  phrasing_ops: 7
  slug: bullish-otc-api
- baseURL: https://api.exchange.bullish.com/trading-api
  baseurl_source: declared
  description: The portfolio-margin-simulator API from Bullish — 2 operation(s) for portfolio-margin-simulator.
  name: Bullish Portfolio Margin Simulator API
  phrasing_intents:
  - id: simulatePortfolioMargin
    intent: Simulate margin requirements for a portfolio
    question: How much margin would I need for my current portfolio?
  - id: bulkSimulatePortfolioMargin
    intent: Run several margin simulations at once
    question: Can I run many portfolio margin simulations in one request?
  phrasing_ops: 2
  slug: bullish-portfolio-margin-simulator-api
- baseURL: https://api.exchange.bullish.com/trading-api
  baseurl_source: declared
  description: The session-management API from Bullish — 3 operation(s) for session-management.
  name: Bullish Session Management API
  phrasing_intents:
  - id: logoutUser
    intent: End the current session
    question: How do I sign out of my trading session?
  - id: loginUserV2
    intent: Log in with a login payload
    question: How do I log in to my trading account with a login payload?
  - id: loginUserHmac
    intent: Log in with HMAC authentication
    question: Can I log in using HMAC signatures instead of a payload?
  phrasing_ops: 3
  slug: bullish-session-management-api
- baseURL: https://api.exchange.bullish.com/trading-api
  baseurl_source: declared
  description: Authenticated APIs for reading trade data
  name: Bullish Trades API
  phrasing_intents:
  - id: getTrades
    intent: List trades on an account
    question: Which trades did I make on my account in the last 24 hours?
  - id: getTradeById
    intent: Get a trade by ID
    question: What details are in a specific trade?
  - id: trade-get-trade-by-client-order-id
    intent: Get trades by client order ID
    question: Which trade was my client order ID matched to?
  phrasing_ops: 3
  slug: bullish-trades-api
- baseURL: https://api.exchange.bullish.com/trading-api
  baseurl_source: declared
  description: The trading-accounts API from Bullish — 2 operation(s) for trading-accounts.
  name: Bullish Trading Accounts API
  phrasing_intents:
  - id: getTradingAccounts
    intent: List all trading accounts
    question: Which trading accounts can my API key access?
  - id: getTradingAccountById
    intent: Get a trading account by ID
    question: How do I look up one trading account by its ID?
  phrasing_ops: 2
  slug: bullish-trading-accounts-api
- baseURL: https://api.exchange.bullish.com/trading-api
  baseurl_source: declared
  description: Authenticated API for initiating asset transfers between trading accounts.
  name: Bullish Transfer API
  phrasing_intents:
  - id: submitTransferAssetCommand
    intent: Transfer an asset between trading accounts
    question: How do I move crypto from one of my trading accounts to another?
  phrasing_ops: 1
  slug: bullish-transfer-api
artifact_total: 74
asyncapis:
- description: 'The Auction Feed provides real-time auction data for markets with auctions enabled. Two topics are available: - `noii` - Net Order Imbalance Indicator (NOII) updates. Available during the Lockdown pha'
  name: Auction Feed
  slug: bullish-ws-auction-asyncapi
- description: The index price of different assets to be subscribed are controlled by the parameters in the subscription message listed below. ``` /trading-api/v1/index-data ```
  name: Index Data
  slug: bullish-ws-index-data-asyncapi
- description: This allows simultaneous subscriptions to multiple L1 and L2 order books of different markets. The order books of different markets to be subscribed are controlled by the parameters in the subscriptio
  name: Multi-Order Book
  slug: bullish-ws-orderbook-asyncapi
- description: All private data updates are realtime. Multiple topics and multiple accounts can be subscribed to within a single connection. A default subscribed trading account can be pre-specified by using this en
  name: Private Data
  slug: bullish-ws-private-data-asyncapi
- description: 'This allows simultaneous tick subscriptions to multiple markets. Upon subscribing to a market, the client will first receive a snapshot of latest ticker, followed by updates. See the data model: [Get '
  name: Anonymous Ticks
  slug: bullish-ws-ticks-asyncapi
- description: This allows simultaneous trade subscriptions to multiple markets. Additionally, instead of sending trades one by one, trades are sent in batches. Upon subscribing to a market, the client will first re
  name: Anonymous Trades
  slug: bullish-ws-trades-asyncapi
collections:
- collection_type: open
  name: Bullish Trading Account Assets API
  slug: open-bullish-account-assets-api
- collection_type: open
  name: Bullish Trading Amm Instructions API
  slug: open-bullish-amm-instructions-api
- collection_type: open
  name: Bullish Trading Asset Data API
  slug: open-bullish-asset-data-api
- collection_type: open
  name: Bullish Trading Auction Public API
  slug: open-bullish-auction-public-api
- collection_type: open
  name: Bullish Trading command entry API
  slug: open-bullish-command-entry-api
- collection_type: open
  name: Bullish Trading Custody API
  slug: open-bullish-custody-api
- collection_type: open
  name: Bullish Features Deprecated API
  slug: open-bullish-deprecated-api
- collection_type: open
  name: Bullish Deprecated Features deprecated - q3 2024 API
  slug: open-bullish-deprecated-q3-2024-api
- collection_type: open
  name: Bullish Trading Derivatives API
  slug: open-bullish-derivatives-api
- collection_type: open
  name: Bullish Trading Derivatives Public API
  slug: open-bullish-derivatives-public-api
- collection_type: open
  name: Bullish Trading General API
  slug: open-bullish-general-api
- collection_type: open
  name: Bullish Trading History API
  slug: open-bullish-history-api
- collection_type: open
  name: Bullish Trading Idb API
  slug: open-bullish-idb-api
- collection_type: open
  name: Bullish Trading Index Price Data API
  slug: open-bullish-index-price-data-api
- collection_type: open
  name: Bullish Trading Market Data API
  slug: open-bullish-market-data-api
- collection_type: open
  name: Bullish Trading Market History Data API
  slug: open-bullish-market-history-data-api
- collection_type: open
  name: Bullish Trading Market Maker Protection API
  slug: open-bullish-market-maker-protection-api
- collection_type: open
  name: Bullish Trading Orders API
  slug: open-bullish-orders-api
- collection_type: open
  name: Bullish Trading Otc API
  slug: open-bullish-otc-api
- collection_type: open
  name: Bullish Trading Portfolio Margin Simulator API
  slug: open-bullish-portfolio-margin-simulator-api
- collection_type: open
  name: Bullish Trading Session Management API
  slug: open-bullish-session-management-api
- collection_type: open
  name: Bullish Trading Trades API
  slug: open-bullish-trades-api
- collection_type: open
  name: Bullish Trading Trading Accounts API
  slug: open-bullish-trading-accounts-api
- collection_type: open
  name: Bullish Trading Transfer API
  slug: open-bullish-transfer-api
common:
- group: other
  href: https://artifacts.apis.io/bullish/capabilities/bullish-capability-edges.yml
  title: Bullish Business Capability Map
  type: CapabilityMap
  url: capabilities/bullish-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bullish/mcp/bullish-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bullish-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bullish/agentic-access/bullish-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bullish-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bullish/security/bullish-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bullish-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bullish.com/us/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.exchange.bullish.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.exchange.bullish.com/rest/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.exchange.bullish.com/rest/api/get-markets
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.exchange.bullish.com/rest/introduction
- group: auth
  href: https://artifacts.apis.io/bullish/authentication/bullish-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bullish-authentication.yml
- group: docs
  href: https://artifacts.apis.io/bullish/openapi/_original/bullish-trading-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/bullish-trading-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/bullish/asyncapi/bullish-ws-private-data-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/bullish-ws-private-data-asyncapi.yml
- group: operate
  href: https://artifacts.apis.io/bullish/changelog/bullish-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bullish-changelog.yml
- group: design
  href: https://artifacts.apis.io/bullish/lifecycle/bullish-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bullish-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bullish.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.exchange.bullish.com/rest/deprecated/bullish-deprecated-features-apis
- group: design
  href: https://artifacts.apis.io/bullish/errors/bullish-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/bullish-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/bullish/rate-limits/bullish-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bullish-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/bullish/conventions/bullish-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bullish-conventions.yml
- group: build
  href: https://artifacts.apis.io/bullish/packages/bullish-packages.yml
  title: ''
  type: Packages
  url: packages/bullish-packages.yml
- group: build
  href: https://artifacts.apis.io/bullish/packages/bullish-packages.yml
  title: ''
  type: SDKs
  url: packages/bullish-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bullish-exchange
- group: operate
  title: ''
  type: Support
  url: https://support.exchange.bullish.com/servicedesk/customer/portals
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.bullish.com
- group: commercial
  title: ''
  type: Pricing
  url: https://support.exchange.bullish.com/servicedesk/customer/portal/1/article/9373547
- group: start
  title: ''
  type: SignUp
  url: https://exchange.bullish.com/register/sign-up
- group: start
  title: ''
  type: Login
  url: https://exchange.bullish.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bullish.com/us/site-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bullish.com/us/legal-us
- group: company
  title: ''
  type: Blog
  url: https://www.bullish.com/us/news-insights
- group: auth
  title: ''
  type: Security
  url: https://www.bullish.com/us/bug-bounty-program
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.bullish.com/us/trust
- group: auth
  title: ''
  type: Compliance
  url: https://www.bullish.com/us/trust
- group: auth
  href: https://artifacts.apis.io/bullish/security/bullish-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bullish-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/bullish/conformance/bullish-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bullish-conformance.yml
- group: start
  href: https://artifacts.apis.io/bullish/sandbox/bullish-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bullish-sandbox.yml
- group: design
  href: https://artifacts.apis.io/bullish/data-model/bullish-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bullish-data-model.yml
- group: agent
  href: https://artifacts.apis.io/bullish/llms/bullish-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bullish-llms.txt
- group: other
  href: https://artifacts.apis.io/bullish/overlays/bullish-trading-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bullish-trading-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bullish/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/bullish/terms/bullish-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bullish-terms-of-service.yml
- group: operate
  href: https://artifacts.apis.io/bullish/deprecation/bullish-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/bullish-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/bullish/compliance/bullish-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bullish-compliance.yml
- group: other
  href: https://artifacts.apis.io/bullish/eligibility/bullish-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bullish-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bullish/data-license/bullish-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bullish-data-license.yml
created: '2026-08-08'
description: 'Bullish is an institutional digital-asset exchange and custodian operating a regulated spot, perpetual, dated-futures and options venue with an integrated automated market maker, deterministic central limit order book matching, and qualified custody. It publishes a genuinely machine-readable API estate: a 79-operation OpenAPI 3.0.3 Trading API covering markets, orders, trades, AMM instructions, derivatives positions, portfolio-margin simulation, OTC and inter-dealer-broker booking, custody deposits and withdrawals, and history; six AsyncAPI 3.0.0 WebSocket documents for order book, trades, ticks, auction, index and private account data; and a FIX 4.2/5.0 order-entry and drop-copy surface. Authentication is JWT bearer minted from a client-signed ECDSA R1 or HMAC login rather than OAuth. Bullish is licensed or registered with the Gibraltar Financial Services Commission, BaFin (MiCA CASP and qualified crypto custodian), the Hong Kong SFC, FinCEN and NYDFS, and lists on the NYSE
  as BLSH.'
image: https://kinlane-productions2.s3.amazonaws.com/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-08-08'
name: Bullish
nav: Providers
network: true
overview: 'Bullish publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Deprecated Features and APIs, WebSocket Multi-Order Book API, WebSocket Anonymous Trades API, and 29 more. Tagged areas include Digital Assets, Cryptocurrency, Exchange, Trading, and Derivatives.


  The Bullish catalog on APIs.io includes 6 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Bullish''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, support, pricing, and 38 more developer resources.'
random_paper: 35
rate_limits:
- limit_count: 5
  name: Bullish Rate Limits
  slug: bullish-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Bullish API Rules
  rule_count: 63
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 15
  slug: bullish-rules
score:
  band: strong
  composite: 63.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.96
      facet: regulatory
      mean: 20.6
      score: 47.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.48
  coverage:
    artifact_dirs: 37
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 61.5
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 83.3
  previous_composite: 63.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 47.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bullish/bullish-2026-08-17T080736.png
security:
- kind: authentication
  name: Bullish Authentication
  slug: bullish-authentication
  summary_line: http/custom-signed-login · 1 scheme
- kind: domain-security
  name: Bullish Domain Security
  slug: bullish-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Bullish Vulnerability Disclosure
  slug: bullish-vulnerability-disclosure
  summary_line: Bugcrowd
- kind: trust-center
  name: Bullish Trust Center
  slug: bullish-trust-center
  summary_line: SOC 1 Type 1, SOC 2 Type 1
skill_count: 5
skills:
- name: Authenticate to the Bullish Trading API and hold a session
  slug: bullish-authenticate-and-session
  url: https://artifacts.apis.io/bullish/skills/bullish-authenticate-and-session.md
- name: Book and settle a Bullish OTC trade
  slug: bullish-book-otc-trade
  url: https://artifacts.apis.io/bullish/skills/bullish-book-otc-trade.md
- name: Deposit to and withdraw from Bullish custody
  slug: bullish-custody-deposit-and-withdraw
  url: https://artifacts.apis.io/bullish/skills/bullish-custody-deposit-and-withdraw.md
- name: Pull Bullish market data and subscribe to the live streams
  slug: bullish-market-data-and-streams
  url: https://artifacts.apis.io/bullish/skills/bullish-market-data-and-streams.md
- name: Place, amend, cancel and reconcile a Bullish order
  slug: bullish-place-and-reconcile-order
  url: https://artifacts.apis.io/bullish/skills/bullish-place-and-reconcile-order.md
slug: bullish
tags:
- Digital Assets
- Cryptocurrency
- Exchange
- Trading
- Derivatives
- Custody
- Market Data
- Financial Services
- Institutional
- FIX
- Real-Time
website: https://www.bullish.com/us/
---
