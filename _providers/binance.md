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
  dimensions:
    agent_card: false
    agent_skills: verified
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 63
  human_in_the_loop: 0
  name: Binance Agentic Access
  operation_count: 180
  slug: binance-agentic-access
  summary_line: 180 operations · 63 acting
api_count: 20
apis:
- baseURL: wss://ws-api.binance.com
  baseurl_source: declared
  description: The Binance Spot WebSocket API provides an alternative way to access spot trading functionality through persistent WebSocket connections. It is functionally equivalent to the REST API, accepting the s
  name: Binance Spot WebSocket API
  slug: spot-websocket-api
- baseURL: wss://stream.binance.com
  baseurl_source: declared
  description: 'Binance Spot WebSocket Streams deliver real-time market data updates via persistent WebSocket connections. Developers can subscribe to individual symbol ticker streams, aggregate trade streams, kline '
  name: Binance Spot WebSocket Streams
  slug: spot-websocket-streams
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Asset balance and information endpoints.
  name: Binance Assets API
  phrasing_intents:
  - id: getAllCoinsInfo
    intent: List all coins with network and fee details
    question: Which coins can I deposit to and withdraw from Binance Wallet?
  - id: dustTransfer
    intent: Convert small asset balances to BNB
    question: Can I turn my leftover small balances into BNB?
  - id: getAssetDividend
    intent: Get asset dividend history
    question: How much dividend have I received on a given asset?
  - id: userUniversalTransfer
    intent: Transfer assets between Binance accounts
    question: Can I move funds from spot to margin or futures?
  - id: getUserUniversalTransferHistory
    intent: List universal transfer history
    question: What has been transferred between my spot, margin and futures wallets?
  phrasing_ops: 5
  slug: binance-assets-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Auto-invest plan management and query endpoints.
  name: Binance Auto-Invest API
  phrasing_intents:
  - id: getTargetAssetList
    intent: List target assets for auto-invest
    question: Which cryptocurrencies can I auto-invest into?
  - id: getSourceAssetList
    intent: List source assets for auto-invest
    question: Which wallet balances can fund an auto-invest plan?
  - id: createPlan
    intent: Create an auto-invest plan
    question: How do I set up recurring buys of a cryptocurrency?
  - id: editPlan
    intent: Edit an auto-invest plan
    question: Can I change the amount or cycle of an existing auto-invest plan?
  - id: listPlans
    intent: List my auto-invest plans
    question: What auto-invest plans have I set up?
  - id: getSubscriptionHistory
    intent: Get auto-invest transaction history
    question: Did my auto-invest plan actually buy the cryptocurrency?
  phrasing_ops: 6
  slug: binance-auto-invest-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Endpoints for borrowing and repaying margin assets.
  name: Binance Borrow/Repay API
  phrasing_intents:
  - id: getBorrowRepayRecords
    intent: List margin borrow and repay history
    question: How do I see my margin borrow and repay history?
  phrasing_ops: 1
  slug: binance-borrow-repay-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Cryptocurrency conversion quote and trade endpoints.
  name: Binance Convert API
  phrasing_intents:
  - id: getExchangeInfo
    intent: List convertible token pairs
    question: Which tokens can I convert between on Binance Convert?
  - id: sendQuoteRequest
    intent: Request a quote to convert
    question: How much will I get if I convert a certain amount of crypto?
  - id: acceptQuote
    intent: Accept a conversion quote
    question: How do I turn a quote into an actual conversion?
  - id: getOrderStatus
    intent: Check a conversion order's status
    question: Has my conversion order gone through?
  - id: getTradeFlow
    intent: Get conversion trade history
    question: What conversions have I done recently?
  phrasing_ops: 5
  slug: binance-convert-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Copy trading position and portfolio management endpoints.
  name: Binance Copy Trading API
  phrasing_intents:
  - id: getUserStatus
    intent: Get my copy trading status
    question: Am I currently in copy trading mode?
  - id: getLeadSymbols
    intent: Get symbols available for lead trading
    question: Which futures symbols can I copy-trade?
  phrasing_ops: 2
  slug: binance-copy-trading-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Loan borrowing, repayment, and query endpoints.
  name: Binance Crypto Loan API
  phrasing_intents:
  - id: flexibleBorrow
    intent: Borrow assets with a flexible crypto loan
    question: How do I borrow USDT by pledging BTC as collateral?
  - id: flexibleRepay
    intent: Repay a flexible crypto loan
    question: How do I repay a flexible loan I took out?
  - id: flexibleAdjustLtv
    intent: Add or remove collateral to change LTV
    question: How do I lower my loan-to-value ratio by adding collateral?
  - id: getFlexibleLoanOrders
    intent: List ongoing flexible crypto loans
    question: Which flexible crypto loans am I currently holding?
  - id: getLoanableAssets
    intent: List assets I can borrow with a flexible loan
    question: What assets are available to borrow on a flexible crypto loan?
  - id: getCollateralAssets
    intent: List collateral assets for flexible loans
    question: Which cryptocurrencies can I use as collateral for a flexible loan?
  phrasing_ops: 6
  slug: binance-crypto-loan-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Deposit-related endpoints for addresses and history.
  name: Binance Deposits API
  phrasing_intents:
  - id: getDepositHistory
    intent: List deposit history
    question: How do I see all deposits made to my wallet?
  - id: getDepositAddress
    intent: Get a deposit address
    question: How do I get a deposit address for a coin?
  phrasing_ops: 2
  slug: binance-deposits-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Fiat deposit, withdrawal, and payment history endpoints.
  name: Binance Fiat API
  phrasing_intents:
  - id: getFiatDepositWithdrawHistory
    intent: List fiat deposit and withdrawal history
    question: How do I see my fiat deposits and withdrawals?
  - id: getFiatPaymentsHistory
    intent: List fiat-to-crypto and crypto-to-fiat payments
    question: What fiat payments have I made to buy or sell crypto?
  phrasing_ops: 2
  slug: binance-fiat-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Flexible savings products that allow instant redemption.
  name: Binance Flexible Products API
  phrasing_intents:
  - id: listFlexibleProducts
    intent: List Simple Earn flexible products
    question: Which flexible savings products are available to earn interest on?
  - id: subscribeFlexibleProduct
    intent: Subscribe to a flexible earn product
    question: How do I start earning interest on a flexible product?
  - id: redeemFlexibleProduct
    intent: Redeem from a flexible earn product
    question: How do I withdraw my funds from a flexible product?
  - id: getFlexiblePosition
    intent: Get my flexible earn position
    question: How much of a flexible product do I hold?
  phrasing_ops: 4
  slug: binance-flexible-products-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Futures algorithmic trading endpoints.
  name: Binance Futures Algo API
  phrasing_intents:
  - id: createFuturesVpOrder
    intent: Place a futures volume participation order
    question: How do I buy a large futures position without moving the market?
  - id: createFuturesTwapOrder
    intent: Place a futures TWAP order
    question: Can I spread a large futures order over time to reduce slippage?
  phrasing_ops: 2
  slug: binance-futures-algo-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: General endpoints for connectivity testing and exchange information.
  name: Binance General API
  phrasing_intents:
  - id: testConnectivity
    intent: Test API connectivity
    question: Is the Binance API up and reachable right now?
  - id: getServerTime
    intent: Get the exchange server time
    question: What is the current server time on Binance?
  - id: getExchangeInfo
    intent: Get exchange trading rules and symbols
    question: Which trading pairs are available and what are their price and lot size limits?
  phrasing_ops: 3
  slug: binance-general-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Gift card creation, redemption, and verification endpoints.
  name: Binance Gift Card API
  phrasing_intents:
  - id: createGiftCard
    intent: Create a Binance gift card
    question: How do I create a Binance gift card with a specific amount?
  - id: redeemGiftCard
    intent: Redeem a Binance gift card
    question: How do I redeem a Binance gift card by its code?
  - id: verifyGiftCard
    intent: Verify a Binance gift card
    question: Is a Binance gift card still valid?
  - id: buyGiftCard
    intent: Buy a gift card paid with another token
    question: Can I buy a gift card in one token but pay for it with another?
  phrasing_ops: 4
  slug: binance-gift-card-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Locked savings products with fixed-term commitments.
  name: Binance Locked Products API
  phrasing_intents:
  - id: listLockedProducts
    intent: List Simple Earn locked products
    question: Which locked Simple Earn products are available to invest in?
  - id: subscribeLockedProduct
    intent: Subscribe to a Simple Earn locked product
    question: How do I invest in a locked Simple Earn product?
  phrasing_ops: 2
  slug: binance-locked-products-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Mining algorithms, coin info, worker stats, and earnings endpoints.
  name: Binance Mining API
  phrasing_intents:
  - id: getAlgorithmList
    intent: List mining algorithms
    question: Which mining algorithms does Binance Pool support?
  - id: getCoinList
    intent: List coins available for mining
    question: Which coins can I mine on Binance Pool?
  - id: getWorkerDetail
    intent: Get a single miner's hashrate and status
    question: What is the hashrate and status of one specific miner?
  - id: getWorkerList
    intent: List a mining account's miners
    question: Which miners are in my mining account?
  - id: getEarningsList
    intent: Get mining earnings and revenue
    question: How much have I earned mining over a date range?
  - id: getStatistics
    intent: Get a mining account's hashrate statistics
    question: What is my mining account's hashrate and status?
  phrasing_ops: 6
  slug: binance-mining-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: NFT transaction history, deposit, withdrawal, and asset endpoints.
  name: Binance NFT API
  phrasing_intents:
  - id: getTransactionHistory
    intent: List NFT transactions
    question: What NFTs have I bought, sold or traded?
  - id: getDepositHistory
    intent: List NFT deposit history
    question: Which NFTs have I deposited into Binance?
  - id: getWithdrawHistory
    intent: List NFT withdrawal history
    question: Which NFTs have I withdrawn from Binance?
  - id: getNftAssets
    intent: List NFTs I own
    question: What NFTs do I currently hold?
  phrasing_ops: 4
  slug: binance-nft-api
- baseURL: https://bpay.binanceapi.com
  baseurl_source: contract
  description: Payment order management endpoints for creating, querying, and closing orders.
  name: Binance Orders API
  phrasing_intents:
  - id: createOrder
    intent: Create a Binance Pay order
    question: How do I create a Binance Pay order for a customer?
  - id: queryOrder
    intent: Query a Binance Pay order
    question: Has a customer paid for a Binance Pay order?
  - id: closeOrder
    intent: Close an unpaid Binance Pay order
    question: How do I cancel a Binance Pay order that hasn't been paid?
  phrasing_ops: 3
  slug: binance-orders-api
- baseURL: https://bpay.binanceapi.com
  baseurl_source: contract
  description: Batch payout and transfer endpoints.
  name: Binance Payouts API
  phrasing_intents:
  - id: batchPayout
    intent: Send a batch payout to many recipients
    question: How do I pay out to a list of Binance IDs or emails in one batch?
  phrasing_ops: 1
  slug: binance-payouts-api
- baseURL: https://bpay.binanceapi.com
  baseurl_source: contract
  description: Refund processing endpoints.
  name: Binance Refunds API
  phrasing_intents:
  - id: refundOrder
    intent: Refund a paid order
    question: How do I refund a customer's paid order?
  phrasing_ops: 1
  slug: binance-refunds-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Spot algorithmic trading endpoints.
  name: Binance Spot Algo API
  phrasing_intents:
  - id: createSpotTwapOrder
    intent: Place a time-weighted average price order
    question: How do I buy a large quantity of a coin over time to reduce market impact?
  - id: cancelSpotAlgoOrder
    intent: Cancel a spot algo order
    question: Can I cancel an algo order that is still running?
  - id: getSpotOpenAlgoOrders
    intent: List open spot algo orders
    question: Which spot algo orders are still open?
  - id: getSpotHistoricalAlgoOrders
    intent: List historical spot algo orders
    question: What spot algo orders have I placed in the past?
  phrasing_ops: 4
  slug: binance-spot-algo-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Endpoints for querying and transferring sub-account assets.
  name: Binance Sub-Account Assets API
  phrasing_intents:
  - id: getSubAccountAssets
    intent: Get a sub-account's assets
    question: What balances does a sub-account hold?
  - id: universalTransfer
    intent: Transfer assets between sub-accounts
    question: How do I move funds from my master account to a sub-account?
  - id: getUniversalTransferHistory
    intent: Query universal transfers between sub-accounts
    question: Did funds move between my sub-accounts?
  phrasing_ops: 3
  slug: binance-sub-account-assets-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Endpoints for creating and managing sub-accounts.
  name: Binance Sub-Account Management API
  phrasing_intents:
  - id: getSubAccountList
    intent: List sub-accounts
    question: Which sub-accounts exist under my master account?
  - id: createVirtualSubAccount
    intent: Create a virtual sub-account
    question: How do I create a virtual sub-account for a trading desk?
  - id: getSubAccountStatus
    intent: Check a sub-account's margin and futures status
    question: Is margin trading enabled on a particular sub-account?
  phrasing_ops: 3
  slug: binance-sub-account-management-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Withdrawal endpoints for initiating and tracking withdrawals.
  name: Binance Withdrawals API
  phrasing_intents:
  - id: withdraw
    intent: Withdraw cryptocurrency
    question: How do I withdraw crypto from my Binance wallet?
  - id: getWithdrawHistory
    intent: Check withdrawal history
    question: Has my withdrawal been approved yet?
  phrasing_ops: 2
  slug: binance-withdrawals-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Binance Leveraged Tokens Endpoints
  name: Binance BLVT API
  slug: binance-blvt-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Consumer-To-Consumer Endpoints
  name: Binance C2C API
  slug: binance-c2c-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Crypto Loans Endpoints
  name: Binance Crypto Loans API
  slug: binance-crypto-loans-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: The Dual Investment API from Binance, for dual investment.
  name: Binance Dual Investment API
  slug: binance-dual-investment-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Futures Endpoints
  name: Binance Futures API
  slug: binance-futures-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Isolated User Data Stream
  name: Binance Isolated Margin Stream API
  slug: binance-isolated-margin-stream-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Margin Account/Trade
  name: Binance Margin API
  slug: binance-margin-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Margin User Data Stream
  name: Binance Margin Stream API
  slug: binance-margin-stream-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Market Data
  name: Binance Market API
  slug: binance-market-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Pay Endpoints
  name: Binance Pay API
  slug: binance-pay-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Portfolio Margin Endpoints
  name: Binance Portfolio Margin API
  slug: binance-portfolio-margin-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Rebate Endpoints
  name: Binance Rebate API
  slug: binance-rebate-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Savings Endpoints
  name: Binance Savings API
  slug: binance-savings-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Simple Earn Endpoints
  name: Binance Simple Earn API
  slug: binance-simple-earn-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: The Staking API from Binance, for staking.
  name: Binance Staking API
  slug: binance-staking-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: User Data Stream
  name: Binance Stream API
  slug: binance-stream-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Sub-account Endpoints
  name: Binance Sub Account API
  slug: binance-sub-account-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Account/Trade
  name: Binance Trade API
  slug: binance-trade-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: VIP Loans Endpoints
  name: Binance VIP Loans API
  slug: binance-vip-loans-api
- baseURL: https://api.binance.com
  baseurl_source: declared
  description: Wallet Endpoints
  name: Binance Wallet API
  slug: binance-wallet-api
- baseURL: https://dapi.binance.com
  baseurl_source: declared
  description: Account endpoints for COIN-M futures positions and balances.
  name: Binance Account API
  phrasing_intents:
  - id: getAccountInfo
    intent: Get COIN-M futures account info
    question: What are my current COIN-M futures account balances and margin level?
  - id: getBalance
    intent: Get COIN-M futures account balance
    question: How much money is in my COIN-M futures account?
  - id: getPositionRisk
    intent: Get COIN-M futures position risk
    question: What is my unrealized PnL and margin used on COIN-M futures positions?
  - id: changeLeverage
    intent: Change COIN-M futures leverage
    question: How do I increase my leverage on a COIN-M futures contract?
  - id: getPosition
    intent: Get options position information
    question: What are my current options positions and PnL?
  - id: getAccountInfo
    intent: Get options account information
    question: What is my current options account balance and margin level?
  - id: getMarginAccountInfo
    intent: Get cross margin account details
    question: What are the balances and margin level of my cross margin account?
  - id: marginTransfer
    intent: Transfer between spot and cross margin
    question: How do I move funds from my spot account into cross margin?
  phrasing_ops: 24
  slug: binance-account-api
- baseURL: https://dapi.binance.com
  baseurl_source: declared
  description: Public market data endpoints for COIN-M futures.
  name: Binance Market Data API
  phrasing_intents:
  - id: testConnectivity
    intent: Test COIN-M futures API connectivity
    question: Is the COIN-M futures API up and responding?
  - id: getServerTime
    intent: Get the COIN-M futures server time
    question: What is the current server time on the COIN-M futures API?
  - id: getExchangeInfo
    intent: Get COIN-M futures trading rules and symbols
    question: What trading rules apply to COIN-M futures?
  - id: getOrderBook
    intent: Get the COIN-M futures order book
    question: What are the current bids and asks for a COIN-M futures contract?
  - id: getRecentTrades
    intent: Get recent COIN-M futures trades
    question: What trades have happened on a COIN-M futures contract recently?
  - id: getKlines
    intent: Get COIN-M futures candlestick data
    question: Can I get candlestick data for a COIN-M futures contract?
  - id: getMarkPrice
    intent: Get COIN-M futures mark price and funding rate
    question: What is the mark price and funding rate for a COIN-M futures contract?
  - id: getFundingRateHistory
    intent: Get COIN-M futures funding rate history
    question: What has the funding rate been for a COIN-M futures contract over time?
  phrasing_ops: 41
  slug: binance-market-data-api
- baseURL: https://dapi.binance.com
  baseurl_source: declared
  description: Trading endpoints for COIN-M futures orders.
  name: Binance Trading API
  phrasing_intents:
  - id: createOrder
    intent: Place a COIN-M futures order
    question: How do I open a long or short futures position on COIN-M?
  - id: getOrder
    intent: Check a COIN-M futures order
    question: Is my COIN-M futures order filled yet?
  - id: cancelOrder
    intent: Cancel a COIN-M futures order
    question: Can I cancel a futures order that hasn't filled?
  - id: getOpenOrders
    intent: List open COIN-M futures orders
    question: Which futures positions am I still open on?
  - id: createOrder
    intent: Place an options order
    question: How do I buy or sell an option contract?
  - id: getOrder
    intent: Check an options order
    question: Has my options order been filled?
  - id: cancelOrder
    intent: Cancel an options order
    question: Can I cancel an options order before it fills?
  - id: getOpenOrders
    intent: List open options orders
    question: Which options positions am I still open on?
  phrasing_ops: 29
  slug: binance-trading-api
- baseURL: https://dapi.binance.com
  baseurl_source: declared
  description: User data stream listen key management for COIN-M futures.
  name: Binance User Data Stream API
  phrasing_intents:
  - id: createListenKey
    intent: Start a COIN-M futures user data stream
    question: How do I start a user data stream for COIN-M futures?
  - id: keepAliveListenKey
    intent: Keep a COIN-M futures user data stream alive
    question: How do I keep my COIN-M futures user data stream from timing out?
  - id: closeListenKey
    intent: Close a COIN-M futures user data stream
    question: How do I close my COIN-M futures user data stream?
  - id: createListenKey
    intent: Start an options user data stream
    question: How do I start a user data stream for options?
  - id: keepAliveListenKey
    intent: Keep an options user data stream alive
    question: How do I keep my options user data stream alive?
  - id: closeListenKey
    intent: Close an options user data stream
    question: How do I close my options user data stream?
  - id: createListenKey
    intent: Start a portfolio margin user data stream
    question: How do I start a user data stream for portfolio margin?
  - id: keepAliveListenKey
    intent: Keep a portfolio margin user data stream alive
    question: How do I keep my portfolio margin user data stream alive?
  phrasing_ops: 15
  slug: binance-user-data-stream-api
artifact_total: 181
asyncapis:
- description: 'Binance Pay sends webhook notifications to merchants for real-time payment status updates. When a customer completes a payment or a refund is processed, Binance Pay sends an HTTPS POST request to the '
  name: Binance Pay Webhooks
  slug: binance-pay-webhooks-asyncapi
- description: The Binance Spot WebSocket API provides an alternative way to access spot trading functionality through persistent WebSocket connections. It is functionally equivalent to the REST API, accepting the s
  name: Binance Spot WebSocket API
  slug: binance-spot-websocket-api-asyncapi
- description: 'Binance Spot WebSocket Streams deliver real-time market data updates via persistent WebSocket connections. Developers can subscribe to individual symbol ticker streams, aggregate trade streams, kline '
  name: Binance Spot WebSocket Streams
  slug: binance-spot-websocket-streams-asyncapi
collections:
- collection_type: open
  name: Binance Algo Trading Account API
  slug: open-binance-account-api
- collection_type: open
  name: Binance Algo Trading API
  slug: open-binance-algo-trading
- collection_type: open
  name: Binance Algo Trading Account Assets API
  slug: open-binance-assets-api
- collection_type: open
  name: Binance Algo Trading Account Auto-Invest API
  slug: open-binance-auto-invest-api
- collection_type: open
  name: Binance Auto-Invest API
  slug: open-binance-auto-invest
- collection_type: open
  name: Binance Algo Trading Account Borrow/Repay API
  slug: open-binance-borrow-repay-api
- collection_type: open
  name: Binance COIN-M Futures API
  slug: open-binance-coin-margined-futures
- collection_type: open
  name: Binance Algo Trading Account Convert API
  slug: open-binance-convert-api
- collection_type: open
  name: Binance Convert API
  slug: open-binance-convert
- collection_type: open
  name: Binance Algo Trading Account Copy Trading API
  slug: open-binance-copy-trading-api
- collection_type: open
  name: Binance Copy Trading API
  slug: open-binance-copy-trading
- collection_type: open
  name: Binance Algo Trading Account Crypto Loan API
  slug: open-binance-crypto-loan-api
- collection_type: open
  name: Binance Crypto Loan API
  slug: open-binance-crypto-loan
- collection_type: open
  name: Binance Algo Trading Account Deposits API
  slug: open-binance-deposits-api
- collection_type: open
  name: Binance European Options API
  slug: open-binance-european-options
- collection_type: open
  name: Binance Algo Trading Account Fiat API
  slug: open-binance-fiat-api
- collection_type: open
  name: Binance Fiat API
  slug: open-binance-fiat
- collection_type: open
  name: Binance Algo Trading Account Flexible Products API
  slug: open-binance-flexible-products-api
- collection_type: open
  name: Binance Algo Trading Account Futures Algo API
  slug: open-binance-futures-algo-api
- collection_type: open
  name: Binance Algo Trading Account General API
  slug: open-binance-general-api
- collection_type: open
  name: Binance Algo Trading Account Gift Card API
  slug: open-binance-gift-card-api
- collection_type: open
  name: Binance Gift Card API
  slug: open-binance-gift-card
- collection_type: open
  name: Binance Algo Trading Account Locked Products API
  slug: open-binance-locked-products-api
- collection_type: open
  name: Binance Algo Trading Account Market Data API
  slug: open-binance-market-data-api
- collection_type: open
  name: Binance Algo Trading Account Mining API
  slug: open-binance-mining-api
- collection_type: open
  name: Binance Mining API
  slug: open-binance-mining
- collection_type: open
  name: Binance Algo Trading Account NFT API
  slug: open-binance-nft-api
- collection_type: open
  name: Binance NFT API
  slug: open-binance-nft
- collection_type: open
  name: Binance Algo Trading Account Orders API
  slug: open-binance-orders-api
- collection_type: open
  name: Binance Pay API
  slug: open-binance-pay
- collection_type: open
  name: Binance Algo Trading Account Payouts API
  slug: open-binance-payouts-api
- collection_type: open
  name: Binance Portfolio Margin API
  slug: open-binance-portfolio-margin
- collection_type: open
  name: Binance Algo Trading Account Refunds API
  slug: open-binance-refunds-api
- collection_type: open
  name: Binance Simple Earn API
  slug: open-binance-simple-earn
- collection_type: open
  name: Binance Algo Trading Account Spot Algo API
  slug: open-binance-spot-algo-api
- collection_type: open
  name: Binance Spot Trading API
  slug: open-binance-spot-trading
- collection_type: open
  name: Binance Algo Trading Account Sub-Account Assets API
  slug: open-binance-sub-account-assets-api
- collection_type: open
  name: Binance Algo Trading Account Sub-Account Management API
  slug: open-binance-sub-account-management-api
- collection_type: open
  name: Binance Sub-Account API
  slug: open-binance-sub-account
- collection_type: open
  name: Binance Algo Account Trading API
  slug: open-binance-trading-api
- collection_type: open
  name: Binance USD-S Margined Futures API
  slug: open-binance-usds-margined-futures
- collection_type: open
  name: Binance Algo Trading Account User Data Stream API
  slug: open-binance-user-data-stream-api
- collection_type: open
  name: Binance Wallet API
  slug: open-binance-wallet
- collection_type: open
  name: Binance Algo Trading Account Withdrawals API
  slug: open-binance-withdrawals-api
common:
- group: design
  href: https://artifacts.apis.io/binance/rules/binance-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/binance-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/binance/rules/binance-rules.yml
  title: ''
  type: Spectral
  url: rules/binance-rules.yml
- group: design
  href: https://artifacts.apis.io/binance/rules/binance-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/binance-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/binance/rules/binance-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/binance-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/binance/json-ld/binance-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/binance-context.jsonld
- group: design
  href: https://artifacts.apis.io/binance/vocabulary/binance-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/binance-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/binance/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/binance/asyncapi/binance-pay-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/binance-pay-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/binance/data-model/binance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/binance-data-model.yml
- group: auth
  href: https://artifacts.apis.io/binance/security/binance-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/binance-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/binance/errors/binance-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/binance-problem-types.yml
- group: design
  href: https://artifacts.apis.io/binance/conformance/binance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/binance-conformance.yml
- group: other
  href: https://artifacts.apis.io/binance/overlays/binance-account-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/binance-account-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/binance/well-known/binance-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/binance-security.txt
- group: agent
  href: https://artifacts.apis.io/binance/well-known/binance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/binance-well-known.yml
- group: other
  href: https://artifacts.apis.io/binance/hosts/binance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/binance-hosts.yml
- group: build
  href: https://artifacts.apis.io/binance/integrations/binance-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/binance-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/binance/vendors/binance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/binance-vendors.yml
- group: build
  href: https://artifacts.apis.io/binance/packages/binance-packages.yml
  title: ''
  type: SDKs
  url: packages/binance-packages.yml
- group: build
  href: https://artifacts.apis.io/binance/packages/binance-packages.yml
  title: ''
  type: Packages
  url: packages/binance-packages.yml
- group: other
  href: https://artifacts.apis.io/binance/capabilities/binance-capability-edges.yml
  title: Binance Business Capability Map
  type: CapabilityMap
  url: capabilities/binance-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/binance/plans/binance-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/binance-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/binance/rate-limits/binance-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/binance-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/binance/finops/binance-finops.yml
  title: ''
  type: FinOps
  url: finops/binance-finops.yml
- group: company
  title: ''
  type: Website
  url: https://binance.com
- group: agent
  href: https://artifacts.apis.io/binance/agentic-access/binance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/binance-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/binance/security/binance-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/binance-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/binance/security/binance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/binance-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/binance/authentication/binance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/binance-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/binance
- group: start
  title: ''
  type: Portal
  url: https://developers.binance.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.binance.com/docs/binance-spot-api-docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.binance.com/docs/binance-spot-api-docs/rest-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/binance
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/binance/binance-skills-hub
created: '2025-01-01'
description: Binance is the world's largest cryptocurrency exchange by trading volume, providing APIs for spot trading, futures, margin, wallet management, and market data across 19+ specialized REST APIs and WebSocket streams.
features:
- description: Buy and sell 500+ cryptocurrency pairs with limit, market, and stop-loss orders.
  name: Spot Trading
- description: Trade perpetual and delivery futures contracts settled in USDT.
  name: USD-M Futures
- description: Trade perpetual and delivery futures contracts settled in cryptocurrency.
  name: Coin-M Futures
- description: Trade on margin with up to 10x leverage using borrowed assets.
  name: Margin Trading
- description: Place algorithmic orders using TWAP, VP, and other execution strategies.
  name: Algo Trading
- description: Real-time market data streams for price, depth, and trade updates.
  name: WebSocket Streams
- description: Manage deposits, withdrawals, and asset transfers between wallets.
  name: Wallet Management
- description: Earn interest on idle cryptocurrency assets through flexible and locked products.
  name: Simple Earn
finops:
- has_sources: true
  method: generated
  name: Binance Finops
  primary_unit: ''
  service_category: Financial Services / Trading
  slug: binance-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/binance.png
integrations:
- description: Connect Binance to TradingView for charting and automated alert-based trading.
  name: TradingView
- description: Use MetaTrader bridge adapters to trade Binance from MT4/MT5.
  name: MetaTrader
- description: Receive Binance trade notifications and alerts via Telegram bot.
  name: Telegram
- description: Run serverless trading bots triggered by events on AWS Lambda.
  name: AWS Lambda
- description: Access Binance through the CCXT unified cryptocurrency exchange library.
  name: Python CCXT
json_schemas:
- name: Binance Account
  property_count: 16
  slug: binance-account
- name: AccountTrade
  property_count: 13
  slug: binance-account-trade
- name: AccountTrade
  property_count: 13
  slug: binance-accounttrade
- name: AggTrade
  property_count: 8
  slug: binance-agg-trade
- name: AggTrade
  property_count: 8
  slug: binance-aggtrade
- name: Balance
  property_count: 3
  slug: binance-balance
- name: BookTicker
  property_count: 5
  slug: binance-bookticker
- name: CancelOrderResponse
  property_count: 15
  slug: binance-cancel-order-response
- name: CancelOrderResponse
  property_count: 15
  slug: binance-cancelorderresponse
- name: Error
  property_count: 2
  slug: binance-error
- name: ExchangeInfo
  property_count: 5
  slug: binance-exchange-info
- name: ExchangeInfo
  property_count: 5
  slug: binance-exchangeinfo
- name: Fill
  property_count: 5
  slug: binance-fill
- name: FuturesAccount
  property_count: 19
  slug: binance-futures-account
- name: FuturesBalance
  property_count: 9
  slug: binance-futures-balance
- name: FuturesOrderResponse
  property_count: 23
  slug: binance-futures-order-response
- name: FuturesOrder
  property_count: 23
  slug: binance-futures-order
- name: FuturesSymbol
  property_count: 17
  slug: binance-futures-symbol
- name: FuturesTicker24hr
  property_count: 16
  slug: binance-futures-ticker24hr
- name: FuturesAccount
  property_count: 19
  slug: binance-futuresaccount
- name: FuturesBalance
  property_count: 9
  slug: binance-futuresbalance
- name: FuturesOrder
  property_count: 23
  slug: binance-futuresorder
- name: FuturesOrderResponse
  property_count: 23
  slug: binance-futuresorderresponse
- name: FuturesSymbol
  property_count: 17
  slug: binance-futuressymbol
- name: FuturesTicker24hr
  property_count: 16
  slug: binance-futuresticker24hr
- name: FuturesTrade
  property_count: 6
  slug: binance-futurestrade
- name: MarkPrice
  property_count: 8
  slug: binance-mark-price
- name: MarkPrice
  property_count: 8
  slug: binance-markprice
- name: OcoOrderResponse
  property_count: 9
  slug: binance-oco-order-response
- name: OcoOrderResponse
  property_count: 9
  slug: binance-ocoorderresponse
- name: OrderResponse
  property_count: 16
  slug: binance-order-response
- name: Binance Order
  property_count: 27
  slug: binance-order
- name: OrderBook
  property_count: 3
  slug: binance-orderbook
- name: OrderResponse
  property_count: 16
  slug: binance-orderresponse
- name: PositionRisk
  property_count: 16
  slug: binance-position-risk
- name: PositionRisk
  property_count: 16
  slug: binance-positionrisk
- name: PriceTicker
  property_count: 2
  slug: binance-priceticker
- name: RateLimit
  property_count: 4
  slug: binance-ratelimit
- name: SymbolInfo
  property_count: 13
  slug: binance-symbolinfo
- name: Ticker24hr
  property_count: 21
  slug: binance-ticker24hr
- name: Binance Trade
  property_count: 14
  slug: binance-trade
json_structures:
- name: Binance Structure
  property_count: 0
  slug: binance-structure
jsonld:
- class_count: 0
  name: Binance Context
  property_count: 8
  slug: binance-context
layout: provider
modified: '2026-09-16'
name: Binance
nav: Providers
network: true
overview: 'Binance publishes 20 API contracts, indexed on the [APIs.io](https://apis.io/) network as 48 APIs, including Spot WebSocket API, Spot WebSocket Streams, Assets API, and 45 more. Tagged areas include Cryptocurrency, Exchange, Trading, Blockchain, and Finance.


  The Binance catalog on APIs.io includes 3 event-driven AsyncAPI specifications, 1 JSON-LD context, and 4 Spectral governance rulesets.


  Binance''s developer surface includes authentication, developer portal, documentation, getting-started guide, and 31 more developer resources.'
plans:
- name: Binance Plans Pricing
  plan_count: 4
  slug: binance-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 4
  name: Binance Rate Limits
  slug: binance-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Binance — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 4
  slug: binance-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Binance — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: binance-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Binance API Rules
  rule_count: 63
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 15
  slug: binance-rules
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Binance API Rules
  rule_count: 30
  severity_counts:
    error: 8
    hint: 0
    info: 3
    warn: 19
  slug: binance-spectral-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.03
      facet: regulatory
      mean: 20.6
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.64
  coverage:
    artifact_dirs: 31
    catalog_earned: 60.9
    catalog_earned_first_party: 0.0
    catalog_gap: 54.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 18.2
    contract_quality: 63.2
    developer_ergonomics: 50.6
    discoverability: 82.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 46
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/binance/binance-2026-06-20T173243.png
security:
- kind: authentication
  name: Binance Authentication
  slug: binance-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Binance Domain Security
  slug: binance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Binance Vulnerability Disclosure
  slug: binance-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 14
skills:
- name: binance-agentic-wallet
  slug: binance-agentic-wallet
- name: binance-tokenized-securities-info
  slug: binance-tokenized-securities-info
- name: binance
  slug: binance
- name: crypto-market-rank
  slug: crypto-market-rank
- name: fiat
  slug: fiat
- name: meme-rush
  slug: meme-rush
- name: onchain-pay-open-api
  slug: onchain-pay-open-api
- name: p2p
  slug: p2p
- name: payment-assistant
  slug: payment-assistant
- name: query-address-info
  slug: query-address-info
- name: query-token-audit
  slug: query-token-audit
- name: query-token-info
  slug: query-token-info
- name: square-post
  slug: square-post
- name: trading-signal
  slug: trading-signal
slug: binance
tags:
- Cryptocurrency
- Exchange
- Trading
- Blockchain
- Finance
- DeFi
- Market Data
- Real-Time
use_cases:
- description: Build automated trading bots using Binance REST and WebSocket APIs.
  name: Algorithmic Trading
- description: Track and rebalance cryptocurrency portfolios programmatically.
  name: Portfolio Management
- description: Aggregate real-time price and order book data for analysis or display.
  name: Market Data Aggregation
- description: Bridge centralized Binance liquidity into DeFi protocols.
  name: DeFi Integration
- description: Exploit price differences across Binance spot, futures, and margin markets.
  name: Arbitrage Trading
website: https://binance.com
---
