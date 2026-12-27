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
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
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
  score: 33.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 55
  human_in_the_loop: 3
  name: Ondo Finance Agentic Access
  operation_count: 130
  slug: ondo-finance-agentic-access
  summary_line: 130 operations · 55 acting · 3 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.ondoperps.xyz
  baseurl_source: contract
  description: The Account API from Ondo Finance — 3 operation(s) for account.
  name: Ondo Finance Account API
  phrasing_intents:
  - id: getAccount
    intent: Get my account information
    question: What is my account balance and leverage?
  - id: getAccountNotifications
    intent: Get my notification preferences
    question: Which order events do I get notifications for?
  - id: setAccountNotifications
    intent: Change my notification preferences
    question: Can I stop getting notifications for order cancellations?
  - id: getOrderCounts
    intent: Count my open orders per market
    question: How many open orders do I have on each market?
  phrasing_ops: 4
  slug: ondo-finance-account-api
- baseURL: https://api.ondoperps.xyz
  baseurl_source: contract
  description: The API Keys API from Ondo Finance — 3 operation(s) for api keys.
  name: Ondo Finance API Keys API
  phrasing_intents:
  - id: listApiKeys
    intent: List my API keys
    question: Which API keys have I created for my account?
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key with limited scopes?
  - id: deleteApiKey
    intent: Delete an API key
    question: Can I revoke an API key I no longer use?
  - id: setApiKeyIpWhitelist
    intent: Whitelist an IP for an API key
    question: How do I restrict an API key to calls from a specific IP address?
  - id: deleteApiKeyIpWhitelist
    intent: Remove an IP from an API key's whitelist
    question: Can I remove an IP address from an API key's whitelist?
  phrasing_ops: 5
  slug: ondo-finance-api-keys-api
- baseURL: https://api.gm.ondo.finance
  baseurl_source: declared
  description: Get Asset Price Information
  name: Ondo Finance Assets API
  phrasing_intents:
  - id: getAllPrices
    intent: Get the latest price of every supported asset
    question: What is the latest price of every GM token we support?
  - id: getPrice
    intent: Get the latest price of one asset
    question: What is the latest price of a single GM token?
  - id: getAllAssetEnhancedPrices
    intent: Get asset prices with 24-hour change
    question: What is each supported asset's price change over the last 24 hours?
  - id: getOHLCPrices
    intent: Get historical OHLC candles for an asset
    question: What were the open, high, low and close prices for an asset over a period?
  - id: getAllMarkets
    intent: Get market data for all supported assets
    question: What is the current price, holders and market cap of every supported asset?
  - id: getMarket
    intent: Get market data for one asset
    question: What is the current price, holders and market cap of one GM token?
  - id: getLatestDividend
    intent: Get the latest dividend info for an asset
    question: What is the latest dividend payment and yield for a GM token?
  - id: getAllAssetAddresses
    intent: Get contract addresses for all assets
    question: What contract addresses exist for every supported asset across networks?
  phrasing_ops: 11
  slug: ondo-finance-assets-api
- baseURL: https://api.gm.ondo.finance
  baseurl_source: declared
  description: Get Mint and Redeem Attestations
  name: Ondo Finance Attestations API
  phrasing_intents:
  - id: createAttestation
    intent: Request a mint or redeem attestation
    question: How do I get a signed attestation to mint or redeem GM tokens?
  - id: createSoftAttestationQuote
    intent: Get pricing for a mint or redeem without an attestation
    question: Can I see mint or redeem pricing without creating an attestation?
  phrasing_ops: 2
  slug: ondo-finance-attestations-api
- baseURL: https://api.ondoperps.xyz
  baseurl_source: contract
  description: The Auth API from Ondo Finance — 12 operation(s) for auth.
  name: Ondo Finance Auth API
  phrasing_intents:
  - id: getSIWEChallenge
    intent: Get a Sign-In with Ethereum challenge
    question: How do I get a Sign-In with Ethereum challenge to log in?
  - id: completeSIWEChallenge
    intent: Complete a Sign-In with Ethereum login
    question: How do I finish a Sign-In with Ethereum login with my wallet signature?
  - id: getSIWEAddressBookChallenge
    intent: Get an Ethereum challenge to add a withdrawal address
    question: How do I get a Sign-In with Ethereum challenge to add a withdrawal address?
  - id: completeSIWEAddressBookChallenge
    intent: Add a withdrawal address to the address book
    question: How do I prove I own the wallet before adding a withdrawal address?
  - id: invalidateJWT
    intent: Invalidate all JWTs for my account
    question: How do I log myself out by invalidating all my JWTs?
  - id: web2LoginGoogle
    intent: Log in with Google
    question: How do I sign in to Ondo Perps with my Google account?
  - id: web2LoginEmail
    intent: Log in with email and password
    question: How do I sign in with my email and password?
  - id: web2LoginComplete
    intent: Complete the Web2 OAuth callback
    question: What happens after I finish the Google sign-in OAuth flow?
  phrasing_ops: 12
  slug: ondo-finance-auth-api
- baseURL: https://api.gm.ondo.finance
  baseurl_source: declared
  description: Get On Chain Data
  name: Ondo Finance Chains API
  phrasing_intents:
  - id: getBalances
    intent: Get token balances on a GM chain
    question: What balances does a user hold on a GM chain?
  - id: getTokenInfo
    intent: Get contract info for a token on a GM chain
    question: What contract details are stored for a token on a GM chain?
  phrasing_ops: 2
  slug: ondo-finance-chains-api
- baseURL: https://api.gm.ondo.finance
  baseurl_source: declared
  description: The Chat API from Ondo Finance — 1 operation(s) for chat.
  name: Ondo Finance Chat API
  phrasing_intents:
  - id: subscribe_chat
    intent: Send a chat message over WebSocket
    question: How do I send a message to the perps chat channel?
  phrasing_ops: 1
  slug: ondo-finance-chat-api
- baseURL: https://api.gm.ondo.finance
  baseurl_source: declared
  description: The Connection API from Ondo Finance — 2 operation(s) for connection.
  name: Ondo Finance Connection API
  phrasing_intents:
  - id: wsConnect
    intent: Connect to the WebSocket perps feed
    question: How do I open a WebSocket connection to Ondo Perps for live market data?
  - id: wsPing
    intent: Ping the perps WebSocket connection
    question: Can I send a ping to keep my perps WebSocket connection open?
  - id: wsLogin
    intent: Log in to the WebSocket connection
    question: How do I authenticate a WebSocket connection to Ondo Perps before subscribing to private channels?
  phrasing_ops: 3
  slug: ondo-finance-connection-api
- baseURL: https://api.ondoperps.xyz
  baseurl_source: contract
  description: The Fills API from Ondo Finance — 3 operation(s) for fills.
  name: Ondo Finance Fills API
  phrasing_intents:
  - id: getFills
    intent: List perps fills
    question: Which perps trades has my account filled?
  - id: getFillsByOrderID
    intent: List fills for an order
    question: What fills came from a specific perps order?
  - id: getFillsCSV
    intent: Export perps fills as CSV
    question: Can I download my perps fills as a CSV file?
  phrasing_ops: 3
  slug: ondo-finance-fills-api
- baseURL: https://api.ondoperps.xyz
  baseurl_source: contract
  conformant_ops: 2
  description: The Funding Rate API from Ondo Finance — 4 operation(s) for funding rate.
  name: Ondo Finance Funding Rate API
  phrasing_intents:
  - id: getFundingRates
    intent: Get the current funding rate for a perps market
    question: What is the funding rate on a perps market right now?
  - id: getFundingRateHistory
    intent: Get historical funding rates for a perps market
    question: What has the funding rate looked like for a perps market over time?
  - id: getFundingFees
    intent: Get funding fee payments for my perps account
    question: How much have I paid in perps funding fees?
  - id: getMarkPrices
    intent: Get current mark prices for perps markets
    question: What are the current mark prices across all perps markets?
  phrasing_ops: 4
  slug: ondo-finance-funding-rate-api
- baseURL: https://api.gm.ondo.finance
  baseurl_source: declared
  description: Get Trading Limits
  name: Ondo Finance Limits API
  phrasing_intents:
  - id: getTradingLimits
    intent: Get real-time trading limits
    question: What is my real-time notional and attestation limit for a GM token?
  - id: getSessionLimits
    intent: Get session-based trading limits
    question: What are the theoretical maximum limits for each trading session?
  phrasing_ops: 2
  slug: ondo-finance-limits-api
- baseURL: https://api.ondoperps.xyz
  baseurl_source: contract
  description: The Margin Account API from Ondo Finance — 5 operation(s) for margin account.
  name: Ondo Finance Margin Account API
  phrasing_intents:
  - id: createMarginTransfer
    intent: Move margin between wallets
    question: How do I move funds from my main wallet into my margin wallet?
  - id: listMarginTransfers
    intent: List margin transfers
    question: How do I see the margin transfers between my main and margin wallets?
  - id: getPerpsBalance
    intent: Get my perps margin balance
    question: What is my current margin balance across all perps markets?
  - id: getPerpsOrdersSummaries
    intent: Summarize perps orders and margin requirements
    question: What are my resting orders, position and market order margin requirements?
  - id: getMaxOrderSize
    intent: Estimate the largest perps order I can place
    question: What is the biggest perps order I can place with my current margin?
  - id: getLiquidationHistory
    intent: List my perps liquidation history
    question: Which of my perps positions got liquidated and when?
  phrasing_ops: 6
  slug: ondo-finance-margin-account-api
- baseURL: https://api.ondoperps.xyz
  baseurl_source: contract
  conformant_ops: 5
  description: The Market Data API from Ondo Finance — 9 operation(s) for market data.
  name: Ondo Finance Market Data API
  phrasing_intents:
  - id: getTrades
    intent: List public perpetual trades
    question: What trades have happened on a perps market?
  - id: getDepth
    intent: Get the perps order book depth
    question: How many price levels are on each side of the perps book?
  - id: getPerpsCandles
    intent: Get perps candlestick data
    question: What were the OHLCV candles for a perps market?
  - id: getPerpsSymbolInfo
    intent: Get perps symbol metadata
    question: What is the tick size and multiplier for a perps contract?
  - id: getPerpsStreaming
    intent: Stream real-time perps trades
    question: Can I get live perps trades as a chunked stream?
  - id: getPerpsHistory
    intent: Get historical perps bars
    question: Can I pull historical perps bars for TradingView?
  - id: getOpenInterest
    intent: Get open interest across perps markets
    question: What is the total open interest on perps?
  - id: getVolume
    intent: Get 24-hour perps volume
    question: What is the 24-hour trading volume on perps?
  phrasing_ops: 9
  slug: ondo-finance-market-data-api
- baseURL: https://api.ondoperps.xyz
  baseurl_source: contract
  conformant_ops: 1
  description: The Markets API from Ondo Finance — 1 operation(s) for markets.
  name: Ondo Finance Markets API
  phrasing_intents:
  - id: getMarkets
    intent: List available perps markets
    question: Which perpetual futures markets are available to trade?
  phrasing_ops: 1
  slug: ondo-finance-markets-api
- baseURL: https://api.ondoperps.xyz
  baseurl_source: contract
  description: The Orders API from Ondo Finance — 6 operation(s) for orders.
  name: Ondo Finance Orders API
  phrasing_intents:
  - id: createOrder
    intent: Place a perps limit or market order
    question: How do I buy or sell perps at a limit price?
  - id: getOrders
    intent: List perps orders
    question: What perps orders have I placed?
  - id: cancelAllOrders
    intent: Cancel all perps orders
    question: How do I cancel every perps order I have open?
  - id: createOrderDelayed
    intent: Place a perps order after a speed bump
    question: What should I do if my perps order gets a speed bump redirect?
  - id: createBatchOrders
    intent: Place several perps orders in one call
    question: Can I submit many perps orders in a single request?
  - id: batchCancelOrders
    intent: Cancel several perps orders at once
    question: How do I cancel multiple perps orders in one call?
  - id: createBatchOrdersDelayed
    intent: Submit a batched perps order after a speed bump
    question: What do I do when a batch perps order gets a speed bump redirect?
  - id: getOrderByID
    intent: Get one perps order
    question: What is the status of a specific perps order?
  phrasing_ops: 10
  slug: ondo-finance-orders-api
- baseURL: https://api.ondoperps.xyz
  baseurl_source: contract
  description: The Portfolio API from Ondo Finance — 2 operation(s) for portfolio.
  name: Ondo Finance Portfolio API
  phrasing_intents:
  - id: getPortfolioSummary
    intent: Get my portfolio summary
    question: What is my current margin balance and net invested?
  - id: getPortfolioSummaryGraph
    intent: Get my portfolio value over time
    question: How has my portfolio value changed over time?
  phrasing_ops: 2
  slug: ondo-finance-portfolio-api
- baseURL: https://api.ondoperps.xyz
  baseurl_source: contract
  description: The Positions API from Ondo Finance — 2 operation(s) for positions.
  name: Ondo Finance Positions API
  phrasing_intents:
  - id: getPerpsPositions
    intent: List open perps positions
    question: What open perps positions does my account hold?
  - id: getPerpsLeverage
    intent: Get perps leverage settings
    question: What leverage am I using on perps?
  - id: setPerpsLeverage
    intent: Set perps leverage for a market
    question: How do I change my leverage on a perps market?
  phrasing_ops: 3
  slug: ondo-finance-positions-api
- baseURL: https://api.gm.ondo.finance
  baseurl_source: declared
  description: The Private Channels API from Ondo Finance — 11 operation(s) for private channels.
  name: Ondo Finance Private Channels API
  phrasing_intents:
  - id: subscribe_ordersPerps
    intent: Subscribe to perps order updates
    question: How do I get real-time updates on my perps orders?
  - id: subscribe_fillsPerps
    intent: Subscribe to perps fill updates
    question: How do I see every perps fill as it happens?
  - id: subscribe_positionsPerps
    intent: Subscribe to perps positions
    question: How do I get live perps position updates?
  - id: subscribe_balancePerps
    intent: Subscribe to perps balance
    question: How do I track my perps balance in real time?
  - id: subscribe_liquidationPerps
    intent: Subscribe to perps liquidation alerts
    question: How do I get notified when my perps position is liquidated?
  - id: subscribe_marginTransfersPerps
    intent: Subscribe to perps margin transfers
    question: How do I see margin transfers into and out of perps?
  - id: subscribe_ordersSummariesPerps
    intent: Subscribe to perps order summaries
    question: How do I get perps order summaries over WebSocket?
  - id: subscribe_fundingPaymentsPerps
    intent: Subscribe to perps funding payments
    question: How do I get perps funding payment updates?
  phrasing_ops: 11
  slug: ondo-finance-private-channels-api
- baseURL: https://api.gm.ondo.finance
  baseurl_source: declared
  description: The Public Channels API from Ondo Finance — 7 operation(s) for public channels.
  name: Ondo Finance Public Channels API
  phrasing_intents:
  - id: subscribe_topOfBooksPerps
    intent: Subscribe to perps top-of-book depth
    question: How do I get the best bid and ask for perps markets?
  - id: subscribe_depthBooksPerps
    intent: Subscribe to perps depth books
    question: Can I get the full depth book for perps markets?
  - id: subscribe_tradesPerps
    intent: Subscribe to perps trades
    question: How do I get perps trade history?
  - id: subscribe_fundingRatesPerps
    intent: Subscribe to perps funding rates
    question: How do I track perps funding rates?
  - id: subscribe_markPricesPerps
    intent: Subscribe to perps mark prices
    question: How do I get the mark price for perps?
  - id: subscribe_liquidationAnnouncementsPerps
    intent: Subscribe to perp liquidation announcements
    question: How do I get notified when a perp position is liquidated?
  - id: subscribe_kLinePerps
    intent: Subscribe to perps candlesticks
    question: How do I get perps candlestick data?
  phrasing_ops: 7
  slug: ondo-finance-public-channels-api
- baseURL: https://api.ondoperps.xyz
  baseurl_source: contract
  description: The Sandbox API from Ondo Finance — 2 operation(s) for sandbox.
  name: Ondo Finance Sandbox API
  slug: ondo-finance-sandbox-api
- baseURL: https://api.gm.ondo.finance
  baseurl_source: declared
  description: Get Market and Trading Statuses
  name: Ondo Finance Status API
  phrasing_intents:
  - id: getMarketStatus
    intent: Check whether the market is open or closed
    question: Is the market currently open for trading?
  - id: getAssetStatus
    intent: Check the trading status of individual assets
    question: Why is a particular asset currently not trading?
  phrasing_ops: 2
  slug: ondo-finance-status-api
- baseURL: https://api.ondoperps.xyz
  baseurl_source: contract
  description: The Stop Orders API from Ondo Finance — 1 operation(s) for stop orders.
  name: Ondo Finance Stop Orders API
  phrasing_intents:
  - id: getStopOrders
    intent: List all perps stop orders
    question: What stop orders do I have open across all perps markets?
  - id: setStopOrder
    intent: Set a stop order on a perps position
    question: How do I set a stop loss on a perps position?
  - id: removeStopOrder
    intent: Remove a stop order
    question: How do I cancel a stop loss or take profit on perps?
  phrasing_ops: 3
  slug: ondo-finance-stop-orders-api
- baseURL: https://api.gm.ondo.finance
  baseurl_source: declared
  description: Get Ticker Information
  name: Ondo Finance Tickers API
  phrasing_intents:
  - id: getAllTickers
    intent: Get price and volume for all tickers
    question: What is the latest price and volume for every supported ticker?
  phrasing_ops: 1
  slug: ondo-finance-tickers-api
- baseURL: https://api.ondoperps.xyz
  baseurl_source: contract
  description: The Tool API from Ondo Finance — 4 operation(s) for tool.
  name: Ondo Finance Tool API
  phrasing_intents:
  - id: getStatus
    intent: Check the public API and system status
    question: Is the Ondo Perps API up and responding right now?
  - id: hello
    intent: Run a simple health check
    question: Can I ping a static endpoint to confirm the API is reachable?
  - id: verifyEligibility
    intent: Check user eligibility by geography
    question: Am I eligible to use the Perps API from my country?
  - id: getPrice
    intent: Get the current price of a trading pair
    question: What is the current price of BTC/USD on Perps?
  phrasing_ops: 4
  slug: ondo-finance-tool-api
- baseURL: https://api.ondoperps.xyz
  baseurl_source: contract
  description: The TWAP Orders API from Ondo Finance — 5 operation(s) for twap orders.
  name: Ondo Finance TWAP Orders API
  phrasing_intents:
  - id: createTWAPOrder
    intent: Place a time-weighted average price order
    question: How do I split a large perps trade into smaller chunks over time?
  - id: getTWAPOrderByID
    intent: Get a TWAP order
    question: What is the status of one TWAP order?
  - id: cancelTWAPOrder
    intent: Cancel a running TWAP order
    question: How do I stop a TWAP order that's still running?
  - id: getTWAPOrderFills
    intent: List fills of a TWAP order
    question: How much of my TWAP order has been filled?
  - id: getTWAPRunningOrders
    intent: List running TWAP orders
    question: Which TWAP orders are still running on my account?
  - id: getTWAPOrderHistory
    intent: List completed and cancelled TWAP orders
    question: What TWAP orders have I completed or cancelled?
  phrasing_ops: 6
  slug: ondo-finance-twap-orders-api
- baseURL: https://api.ondoperps.xyz
  baseurl_source: contract
  description: The Wallet API from Ondo Finance — 12 operation(s) for wallet.
  name: Ondo Finance Wallet API
  phrasing_intents:
  - id: withdraw
    intent: Withdraw funds from my wallet
    question: How do I withdraw USDC from my Ondo wallet?
  - id: provisionAddress
    intent: Get a deposit address for a coin
    question: How do I get a deposit address for USDC on Ethereum?
  - id: getWithdrawalStatus
    intent: Check the status of a withdrawal
    question: Has my withdrawal been processed yet?
  - id: listDeposits
    intent: List deposit history
    question: How do I see the history of deposits made to my wallet?
  - id: getDepositById
    intent: Get one deposit by ID
    question: What is the status of a specific deposit?
  - id: listWithdrawals
    intent: List my withdrawal history
    question: What withdrawals have I made?
  - id: getWithdrawalLimits
    intent: Check my withdrawal limits
    question: What are my daily withdrawal limits?
  - id: getWithdrawalById
    intent: Get one withdrawal by ID
    question: What is the status of a specific withdrawal?
  phrasing_ops: 14
  slug: ondo-finance-wallet-api
artifact_total: 60
collections:
- collection_type: open
  name: GM Backend Account API
  slug: open-ondo-finance-account-api
- collection_type: open
  name: GM Backend Account API Keys API
  slug: open-ondo-finance-api-keys-api
- collection_type: open
  name: GM Backend Account Assets API
  slug: open-ondo-finance-assets-api
- collection_type: open
  name: GM Backend Account Attestations API
  slug: open-ondo-finance-attestations-api
- collection_type: open
  name: GM Backend Account Auth API
  slug: open-ondo-finance-auth-api
- collection_type: open
  name: GM Backend Account Chains API
  slug: open-ondo-finance-chains-api
- collection_type: open
  name: GM Backend Account Chat API
  slug: open-ondo-finance-chat-api
- collection_type: open
  name: GM Backend Account Connection API
  slug: open-ondo-finance-connection-api
- collection_type: open
  name: GM Backend Account Fills API
  slug: open-ondo-finance-fills-api
- collection_type: open
  name: GM Backend Account Funding Rate API
  slug: open-ondo-finance-funding-rate-api
- collection_type: open
  name: GM Backend Account Limits API
  slug: open-ondo-finance-limits-api
- collection_type: open
  name: GM Backend Account Margin Account API
  slug: open-ondo-finance-margin-account-api
- collection_type: open
  name: GM Backend Account Market Data API
  slug: open-ondo-finance-market-data-api
- collection_type: open
  name: GM Backend Account Markets API
  slug: open-ondo-finance-markets-api
- collection_type: open
  name: GM Backend Account Orders API
  slug: open-ondo-finance-orders-api
- collection_type: open
  name: GM Backend Account Portfolio API
  slug: open-ondo-finance-portfolio-api
- collection_type: open
  name: GM Backend Account Positions API
  slug: open-ondo-finance-positions-api
- collection_type: open
  name: GM Backend Account Private Channels API
  slug: open-ondo-finance-private-channels-api
- collection_type: open
  name: GM Backend Account Public Channels API
  slug: open-ondo-finance-public-channels-api
- collection_type: open
  name: GM Backend Account Sandbox API
  slug: open-ondo-finance-sandbox-api
- collection_type: open
  name: GM Backend Account Status API
  slug: open-ondo-finance-status-api
- collection_type: open
  name: GM Backend Account Stop Orders API
  slug: open-ondo-finance-stop-orders-api
- collection_type: open
  name: GM Backend Account Tickers API
  slug: open-ondo-finance-tickers-api
- collection_type: open
  name: GM Backend Account Tool API
  slug: open-ondo-finance-tool-api
- collection_type: open
  name: GM Backend Account TWAP Orders API
  slug: open-ondo-finance-twap-orders-api
- collection_type: open
  name: GM Backend Account Wallet API
  slug: open-ondo-finance-wallet-api
common:
- group: other
  href: https://artifacts.apis.io/ondo-finance/capabilities/ondo-finance-capability-edges.yml
  title: Ondo Finance Business Capability Map
  type: CapabilityMap
  url: capabilities/ondo-finance-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://ondo.finance/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ondo.finance
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ondo.finance/api-reference/overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ondo.finance/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ondo.finance/api-reference/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ondoprotocol
- group: company
  title: ''
  type: Blog
  url: https://www.ondo.finance/insights
- group: operate
  title: ''
  type: Support
  url: https://ondo.finance/contact
- group: start
  title: ''
  type: SignUp
  url: https://app.ondo.finance
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.ondo.finance/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.ondo.finance/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/ondo-finance/authentication/ondo-finance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ondo-finance-authentication.yml
- group: agent
  href: https://artifacts.apis.io/ondo-finance/agentic-access/ondo-finance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ondo-finance-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ondo-finance/security/ondo-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ondo-finance-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ondo-finance/security/ondo-finance-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ondo-finance-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://immunefi.com/bug-bounty/ondofinance/
- group: agent
  href: https://artifacts.apis.io/ondo-finance/llms/ondo-finance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ondo-finance-llms.txt
- group: design
  href: https://artifacts.apis.io/ondo-finance/errors/ondo-finance-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ondo-finance-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ondo-finance/conventions/ondo-finance-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ondo-finance-conventions.yml
- group: start
  href: https://artifacts.apis.io/ondo-finance/sandbox/ondo-finance-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ondo-finance-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/ondo-finance/rate-limits/ondo-finance-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ondo-finance-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/ondo-finance/lifecycle/ondo-finance-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ondo-finance-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.ondo.finance/api-reference/upcoming-changes
- group: operate
  href: https://artifacts.apis.io/ondo-finance/changelog/ondo-finance-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ondo-finance-changelog.yml
- group: design
  href: https://artifacts.apis.io/ondo-finance/conformance/ondo-finance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ondo-finance-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ondo-finance/mcp/ondo-finance-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ondo-finance-mcp.yml
- group: design
  href: https://artifacts.apis.io/ondo-finance/data-model/ondo-finance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ondo-finance-data-model.yml
- group: agent
  href: https://artifacts.apis.io/ondo-finance/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/ondo-finance/grpc/ondo-finance-gm-backend.proto
  title: ''
  type: Protobuf
  url: grpc/ondo-finance-gm-backend.proto
- group: other
  href: https://artifacts.apis.io/ondo-finance/overlays/ondo-finance-gm-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ondo-finance-gm-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ondo-finance/overlays/ondo-finance-perps-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ondo-finance-perps-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ondo-finance/overlays/ondo-finance-perps-ws-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ondo-finance-perps-ws-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/ondo-finance/terms/ondo-finance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ondo-finance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ondo-finance/privacy/ondo-finance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ondo-finance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ondo-finance/eligibility/ondo-finance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ondo-finance-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ondo-finance/ai-preferences/ondo-finance-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ondo-finance-ai-preferences.yml
created: '2026-07-17'
description: 'Ondo Finance builds institutional-grade platforms and infrastructure to bring financial markets onchain, tokenizing real-world assets and equities. Its developer surface spans three APIs: the GM Backend API (Ondo Stocks / Global Markets) for tokenized-stock prices, market data, dividends, trading limits and mint/redeem attestations, exposed over REST plus a gRPC real-time streaming service; and the Ondo Perps REST and WebSocket APIs for perpetual-futures trading with SIWE (EIP-4361) and Web2 authentication, order management, positions, funding and live market data. Products include Ondo Stocks, USDY (yieldcoin) and OUSG (tokenized US Treasuries).'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ondo-finance.png
layout: provider
modified: '2026-07-20'
name: Ondo Finance
nav: Providers
network: true
overview: 'Ondo Finance publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Account API, API Keys API, Assets API, and 23 more. Tagged areas include Company, Cryptocurrency, Tokenization, Real World Assets, and DeFi.


  The Ondo Finance catalog on APIs.io includes 1 Spectral governance ruleset.


  Ondo Finance''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 30 more developer resources.'
random_paper: 1
rate_limits:
- limit_count: 2
  name: Ondo Finance Rate Limits
  slug: ondo-finance-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Ondo Finance API Rules
  rule_count: 57
  severity_counts:
    error: 36
    hint: 0
    info: 7
    warn: 14
  slug: ondo-finance-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 20.6
      score: 31.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.66
  coverage:
    artifact_dirs: 33
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 50.7
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 23.1
      total: 26
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ondo-finance/ondo-finance-2026-08-07T190231.png
security:
- kind: authentication
  name: Ondo Finance Authentication
  slug: ondo-finance-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Ondo Finance Domain Security
  slug: ondo-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Ondo Finance Vulnerability Disclosure
  slug: ondo-finance-vulnerability-disclosure
  summary_line: contact published
skill_count: 2
skills:
- name: Place an Ondo Perps order
  slug: ondo-finance-place-perps-order
  url: https://artifacts.apis.io/ondo-finance/skills/ondo-finance-place-perps-order.md
- name: Quote and mint an Ondo Stock (Global Markets)
  slug: ondo-finance-quote-and-mint-stock
  url: https://artifacts.apis.io/ondo-finance/skills/ondo-finance-quote-and-mint-stock.md
slug: ondo-finance
tags:
- Company
- Cryptocurrency
- Tokenization
- Real World Assets
- DeFi
- Stocks
- Trading
- Perpetual Futures
- Market Data
- Blockchain
- Financial Services
website: https://ondo.finance/
---
