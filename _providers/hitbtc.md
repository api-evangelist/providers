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
    agent_skills: false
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 67
  human_in_the_loop: 0
  name: HitBTC Agentic Access
  operation_count: 191
  slug: hitbtc-agentic-access
  summary_line: 191 operations · 67 acting
api_count: 4
apis:
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Account API from HitBTC — 6 operation(s) for account.
  name: HitBTC Account API
  phrasing_intents:
  - id: postAccountTransferInternal
    intent: Transfer funds to a user by email or username
    question: How do I send money to another user on Hitbtc by their email?
  - id: getAccountFeatures
    intent: List my account features
    question: Which features are enabled on my account?
  - id: getAccountBalance
    intent: Get my main account balance
    question: What is my main account balance?
  - id: getAccountTransactions
    intent: List my account transactions
    question: What transactions have happened on my account?
  - id: getAccountTransactionsById
    intent: Get one account transaction
    question: How do I look up a single transaction by its ID?
  - id: postAccountTransfer
    intent: Move funds between main and trading accounts
    question: How do I move funds from my main account to my trading account?
  phrasing_ops: 6
  slug: hitbtc-account-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Addresses API from HitBTC — 5 operation(s) for addresses.
  name: HitBTC Addresses API
  phrasing_intents:
  - id: getWalletCryptoAddress
    intent: Get a currency's latest deposit address
    question: What deposit address has been generated for a currency?
  - id: postWalletCryptoAddress
    intent: Generate a new deposit address
    question: How do I generate a new deposit address for a currency?
  - id: getWalletCryptoAddressRecentDeposit
    intent: List addresses that received deposits
    question: Which addresses have received deposits recently?
  - id: getWalletCryptoAddressRecentWithdraw
    intent: List addresses that received withdrawals
    question: Which addresses have received withdrawals recently?
  - id: getWalletCryptoAddressCheckMine
    intent: Check if an address belongs to me
    question: Does this deposit address belong to my account?
  - id: getWalletCryptoAddressWhiteList
    intent: List my whitelisted deposit addresses
    question: Which deposit addresses are whitelisted on my account?
  phrasing_ops: 6
  slug: hitbtc-addresses-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Airdrops API from HitBTC — 2 operation(s) for airdrops.
  name: HitBTC Airdrops API
  phrasing_intents:
  - id: getWalletAirdrops
    intent: List airdrops I can claim
    question: Which airdrops are still available to claim on my account?
  - id: postWalletAirdropsByIdClaim
    intent: Claim an airdrop
    question: How do I claim an airdrop I'm eligible for?
  phrasing_ops: 2
  slug: hitbtc-airdrops-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Amount Locks API from HitBTC — 1 operation(s) for amount locks.
  name: HitBTC Amount Locks API
  phrasing_intents:
  - id: getWalletAmountLocks
    intent: List amount locks on a currency
    question: How much of my balance is locked on a currency?
  phrasing_ops: 1
  slug: hitbtc-amount-locks-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The API Keys API from HitBTC — 1 operation(s) for api keys.
  name: HitBTC API Keys API
  phrasing_intents:
  - id: getUserApiKeys
    intent: List my API keys
    question: Which API keys have I created?
  phrasing_ops: 1
  slug: hitbtc-api-keys-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  conformant_ops: 0
  description: The Candles API from HitBTC — 4 operation(s) for candles.
  name: HitBTC Candles API
  phrasing_intents:
  - id: getPublicCandles
    intent: Get candles for several symbols
    question: Can I pull candlestick data for all symbols at once?
  - id: getPublicCandlesBySymbol
    intent: Get candles for one symbol
    question: What candles are available for a single trading pair?
  - id: getPublicConvertedCandles
    intent: Get candles converted to a target currency
    question: Can I see OHLCV data converted into my own currency?
  - id: getPublicConvertedCandlesBySymbol
    intent: Get OHLCV candles converted to a target currency
    question: How do I get candles for a symbol converted into dollars?
  phrasing_ops: 4
  slug: hitbtc-candles-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Conversions API from HitBTC — 2 operation(s) for conversions.
  name: HitBTC Conversions API
  phrasing_intents:
  - id: getTransferConvertConfig
    intent: List currencies available for 1:1 conversion
    question: Which currency pairs can I convert between at a 1:1 rate?
  - id: postWalletConvert
    intent: Convert one currency to another
    question: How do I convert BTC to ETH in my wallet?
  phrasing_ops: 2
  slug: hitbtc-conversions-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Crypto Address API from HitBTC — 4 operation(s) for crypto address.
  name: HitBTC Crypto Address API
  phrasing_intents:
  - id: getAccountCryptoAddressesByCurrency
    intent: List my deposit addresses
    question: What deposit addresses have I used for a currency?
  - id: getAccountCryptoUsedAddressesByCurrency
    intent: List my withdrawal addresses
    question: Which addresses have I withdrawn to?
  - id: getAccountCryptoAddress
    intent: List all my deposit addresses
    question: What deposit addresses do I have across all currencies?
  - id: getAccountCryptoAddressByCurrency
    intent: Get my deposit address for a currency
    question: What deposit address do I have for BTC?
  - id: postAccountCryptoAddressByCurrency
    intent: Create a deposit address
    question: How do I get a new deposit address for a currency?
  phrasing_ops: 5
  slug: hitbtc-crypto-address-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  conformant_ops: 0
  description: The Currencies API from HitBTC — 2 operation(s) for currencies.
  name: HitBTC Currencies API
  phrasing_intents:
  - id: getPublicCurrency
    intent: List supported currencies
    question: Which currencies does Hitbtc support for deposits and withdrawals?
  - id: getPublicCurrencyByCurrency
    intent: Get a currency
    question: What is the minimum deposit amount for a specific currency?
  phrasing_ops: 2
  slug: hitbtc-currencies-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  conformant_ops: 0
  description: The Currency API from HitBTC — 2 operation(s) for currency.
  name: HitBTC Currency API
  phrasing_intents:
  - id: getPublicCurrency
    intent: List available currencies
    question: Which currencies and tokens can I trade on Hitbtc?
  - id: getPublicCurrencyByCurrency
    intent: Get a currency
    question: What are the details of a single currency?
  phrasing_ops: 2
  slug: hitbtc-currency-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Exchange Balances API from HitBTC — 2 operation(s) for exchange balances.
  name: HitBTC Exchange Balances API
  phrasing_intents:
  - id: getSpotBalance
    intent: Get my spot exchange balances
    question: What balances do I hold on the spot exchange?
  - id: getSpotBalanceByCurrency
    intent: Get one spot balance
    question: How much of one currency do I hold on the spot exchange?
  phrasing_ops: 2
  slug: hitbtc-exchange-balances-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  conformant_ops: 0
  description: The Funding History API from HitBTC — 2 operation(s) for funding history.
  name: HitBTC Funding History API
  phrasing_intents:
  - id: getPublicFuturesHistoryFunding
    intent: Get funding history for all contracts
    question: What were the funding rates paid across all futures contracts?
  - id: getPublicFuturesHistoryFundingBySymbol
    intent: Get funding history for one contract
    question: How much funding has a specific futures contract paid?
  phrasing_ops: 2
  slug: hitbtc-funding-history-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Futures Accounts API from HitBTC — 5 operation(s) for futures accounts.
  name: HitBTC Futures Accounts API
  phrasing_intents:
  - id: getFuturesAccount
    intent: Get all futures margin accounts
    question: What is my total futures margin balance across all instruments?
  - id: getFuturesAccountIsolatedBySymbol
    intent: Get one isolated futures margin account
    question: How much margin does a single isolated futures position have?
  - id: getFuturesAccountCrossByCurrency
    intent: Get a cross-margin futures account
    question: What is the cross-margin balance in a given currency?
  - id: putFuturesAccountByMarginModeByInstrument
    intent: Set leverage on a futures account
    question: How do I change the leverage on a futures position?
  - id: putFuturesMarginSettingsAmr
    intent: Turn auto margin replenishment on or off
    question: Can I turn auto margin replenishment on for an isolated futures account?
  phrasing_ops: 5
  slug: hitbtc-futures-accounts-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Futures Balances API from HitBTC — 2 operation(s) for futures balances.
  name: HitBTC Futures Balances API
  phrasing_intents:
  - id: getFuturesBalance
    intent: Get my futures account balance
    question: What is my current balance in the futures account?
  - id: getFuturesBalanceByCurrency
    intent: Get one futures balance
    question: How much of a single futures currency do I hold?
  phrasing_ops: 2
  slug: hitbtc-futures-balances-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Futures Fees API from HitBTC — 2 operation(s) for futures fees.
  name: HitBTC Futures Fees API
  phrasing_intents:
  - id: getFuturesFee
    intent: Get my personal futures fees
    question: What are my personal trading fee rates on futures?
  - id: getFuturesFeeBySymbol
    intent: Get the fee for one futures contract
    question: What fee do I pay on a specific futures contract?
  phrasing_ops: 2
  slug: hitbtc-futures-fees-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Futures History API from HitBTC — 4 operation(s) for futures history.
  name: HitBTC Futures History API
  phrasing_intents:
  - id: getFuturesHistoryOrder
    intent: Get my futures order history
    question: Which of my futures orders were filled in the last 24 hours?
  - id: getFuturesHistoryTrade
    intent: Get my futures trade history
    question: What trades did my futures orders generate?
  - id: getFuturesHistoryPositions
    intent: Get my futures positions history
    question: What positions did I open and close in the past?
  - id: getFuturesHistoryClearing
    intent: Get funding payment history
    question: How much funding have I paid or received on my positions?
  phrasing_ops: 4
  slug: hitbtc-futures-history-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  conformant_ops: 0
  description: The Futures Info API from HitBTC — 2 operation(s) for futures info.
  name: HitBTC Futures Info API
  phrasing_intents:
  - id: getPublicFuturesInfo
    intent: List futures contract info for several symbols
    question: What are the details of several futures contracts at once?
  - id: getPublicFuturesInfoBySymbol
    intent: Get one futures contract's info
    question: What are the details of a single futures contract?
  phrasing_ops: 2
  slug: hitbtc-futures-info-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Futures Order Lists API from HitBTC — 1 operation(s) for futures order lists.
  name: HitBTC Futures Order Lists API
  phrasing_intents:
  - id: postFuturesOrderList
    intent: Place a futures order list
    question: How do I submit a list of futures orders at once?
  phrasing_ops: 1
  slug: hitbtc-futures-order-lists-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Futures Orders API from HitBTC — 2 operation(s) for futures orders.
  name: HitBTC Futures Orders API
  phrasing_intents:
  - id: getFuturesOrder
    intent: List active and parked futures orders
    question: Which futures orders are still open or parked on my account?
  - id: postFuturesOrder
    intent: Place a futures order
    question: How do I open a futures position with a market or limit order?
  - id: deleteFuturesOrder
    intent: Cancel all active and parked futures orders
    question: How do I cancel every open futures order at once?
  - id: getFuturesOrderByClientOrderId
    intent: Get one futures order
    question: What is the status of a specific futures order?
  - id: patchFuturesOrderByClientOrderId
    intent: Replace a futures order
    question: Can I change a futures order's price or size by replacing it?
  - id: deleteFuturesOrderByClientOrderId
    intent: Cancel one futures order
    question: How do I cancel a single futures order by its ID?
  phrasing_ops: 6
  slug: hitbtc-futures-orders-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Futures Parameters API from HitBTC — 1 operation(s) for futures parameters.
  name: HitBTC Futures Parameters API
  phrasing_intents:
  - id: getFuturesConfig
    intent: Get futures margin parameters
    question: What margin parameters apply to new futures positions?
  phrasing_ops: 1
  slug: hitbtc-futures-parameters-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Futures Positions API from HitBTC — 3 operation(s) for futures positions.
  name: HitBTC Futures Positions API
  phrasing_intents:
  - id: postFuturesPositionLeverage
    intent: Set leverage for a position
    question: How do I change my leverage on a futures position?
  - id: deleteFuturesPosition
    intent: Close all futures margin positions
    question: How do I close every futures position I hold?
  - id: deleteFuturesPositionByMarginModeBySymbol
    intent: Close one futures position
    question: How do I close a single futures position on a specific symbol?
  phrasing_ops: 3
  slug: hitbtc-futures-positions-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The History API from HitBTC — 5 operation(s) for history.
  name: HitBTC History API
  phrasing_intents:
  - id: getHistoryOrder
    intent: List order history
    question: What has been the history of my orders?
  - id: getHistoryOrderByIdTrades
    intent: List trades for an order
    question: What trades filled a specific order?
  - id: getHistoryTrades
    intent: List trade history
    question: What trades have I made?
  - id: getSpotHistoryOrder
    intent: List spot order history
    question: What spot orders have I placed recently?
  - id: getSpotHistoryTrade
    intent: List spot trade history
    question: What spot trades have I filled?
  phrasing_ops: 5
  slug: hitbtc-history-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  conformant_ops: 0
  description: The Index Price Candles API from HitBTC — 2 operation(s) for index price candles.
  name: HitBTC Index Price Candles API
  phrasing_intents:
  - id: getPublicFuturesCandlesIndexPrice
    intent: Get index price candles for futures
    question: Can I pull index price candles for all futures contracts?
  - id: getPublicFuturesCandlesIndexPriceBySymbol
    intent: Get index price candles for a futures contract
    question: What were a futures index price's candles over a period?
  phrasing_ops: 2
  slug: hitbtc-index-price-candles-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  conformant_ops: 1
  description: The Mapping API from HitBTC — 2 operation(s) for mapping.
  name: HitBTC Mapping API
  phrasing_intents:
  - id: getPublicMappingCurrency
    intent: Map currency codes to exchange IDs
    question: How do I find the exchange currency ID for a given code?
  - id: getPublicMappingSymbol
    intent: Map trading symbols to exchange IDs
    question: How do I find the exchange symbol ID for a trading pair?
  phrasing_ops: 2
  slug: hitbtc-mapping-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Margin Account API from HitBTC — 2 operation(s) for margin account.
  name: HitBTC Margin Account API
  phrasing_intents:
  - id: getMarginAccount
    intent: List margin accounts
    question: Which margin accounts do I have?
  - id: deleteMarginAccount
    intent: Close all margin positions
    question: How do I close every open margin position at once?
  - id: getMarginAccountBySymbol
    intent: Get a margin account for a symbol
    question: What is my margin balance for BTC/USD?
  - id: putMarginAccountBySymbol
    intent: Update a margin account
    question: Can I change the margin balance on a symbol?
  - id: deleteMarginAccountBySymbol
    intent: Close one margin account
    question: Can I close just the margin account for one symbol?
  phrasing_ops: 5
  slug: hitbtc-margin-account-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Margin Accounts API from HitBTC — 5 operation(s) for margin accounts.
  name: HitBTC Margin Accounts API
  phrasing_intents:
  - id: getMarginAccount
    intent: Get my margin account balance
    question: What is my current margin balance?
  - id: getMarginAccountIsolatedBySymbol
    intent: Get an isolated margin account
    question: What is the balance of my isolated margin account for BTC?
  - id: getMarginAccountCrossByCurrency
    intent: Get a cross-margin account
    question: What is my cross-margin balance in USD?
  - id: putMarginAccountByMarginModeByInstrument
    intent: Open, update or close a margin account
    question: How do I open a new margin account?
  - id: putMarginMarginSettingsAmr
    intent: Turn auto margin replenishment on or off
    question: Can I turn auto margin replenishment on for my isolated margin account?
  phrasing_ops: 5
  slug: hitbtc-margin-accounts-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Margin History API from HitBTC — 4 operation(s) for margin history.
  name: HitBTC Margin History API
  phrasing_intents:
  - id: getMarginHistoryOrder
    intent: List margin orders and trades from the last 24 hours
    question: Which margin orders and trades happened in the last 24 hours?
  - id: getMarginHistoryTrade
    intent: List margin trades
    question: What trades closed out my margin positions?
  - id: getMarginHistoryPositions
    intent: List margin positions history
    question: What margin positions did I open and close?
  - id: getMarginHistoryClearing
    intent: List margin interest payments
    question: How much interest did I pay on my margin positions?
  phrasing_ops: 4
  slug: hitbtc-margin-history-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Margin Order Lists API from HitBTC — 1 operation(s) for margin order lists.
  name: HitBTC Margin Order Lists API
  phrasing_intents:
  - id: postMarginOrderList
    intent: Place a margin order list
    question: How do I place a stop-loss and take-profit order together?
  phrasing_ops: 1
  slug: hitbtc-margin-order-lists-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Margin Orders API from HitBTC — 3 operation(s) for margin orders.
  name: HitBTC Margin Orders API
  phrasing_intents:
  - id: getMarginOrder
    intent: List margin orders
    question: What margin orders have I placed?
  - id: postMarginOrder
    intent: Place a margin order
    question: How do I open a leveraged long or short position?
  - id: deleteMarginOrder
    intent: Cancel all margin orders
    question: Can I cancel every margin order at once?
  - id: getMarginOrderByClientOrderId
    intent: Get a margin order by client ID
    question: Can I look up one margin order by its client order ID?
  - id: putMarginOrderByClientOrderId
    intent: Place a margin order with a client ID
    question: Can I place a margin order and choose its client order ID?
  - id: patchMarginOrderByClientOrderId
    intent: Replace a margin order by client ID
    question: Can I change the price and quantity of a margin order I already placed?
  - id: deleteMarginOrderByClientOrderId
    intent: Cancel a margin order by client ID
    question: Can I cancel one margin order by its client order ID?
  - id: getMarginOrderByClientOrderId
    intent: Look up a margin order by its client order ID
    question: Is my margin order filled or still open?
  phrasing_ops: 10
  slug: hitbtc-margin-orders-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Margin Parameters API from HitBTC — 1 operation(s) for margin parameters.
  name: HitBTC Margin Parameters API
  phrasing_intents:
  - id: getMarginConfig
    intent: Get margin parameters for new positions
    question: What margin parameters apply to new positions?
  phrasing_ops: 1
  slug: hitbtc-margin-parameters-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Margin Positions API from HitBTC — 3 operation(s) for margin positions.
  name: HitBTC Margin Positions API
  phrasing_intents:
  - id: getMarginPosition
    intent: List open margin positions
    question: Which margin positions do I currently have open?
  - id: deleteMarginPosition
    intent: Close all margin positions
    question: How do I close every margin position at once?
  - id: getMarginPositionBySymbol
    intent: Get one margin position
    question: What is my open margin position on a specific symbol?
  - id: deleteMarginPositionBySymbol
    intent: Close a margin position by symbol
    question: How do I close just the margin position on one symbol?
  - id: deleteMarginPositionByMarginModeBySymbol
    intent: Close a margin position by mode and symbol
    question: Can I close a margin position using the margin mode?
  phrasing_ops: 5
  slug: hitbtc-margin-positions-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Margin Settings API from HitBTC — 2 operation(s) for margin settings.
  name: HitBTC Margin Settings API
  phrasing_intents:
  - id: getMarginSettings
    intent: Get auto margin management settings
    question: Is auto margin management on for my account?
  - id: putMarginSettingsAmm
    intent: Turn auto margin management on or off
    question: Can I switch auto margin management on or off?
  phrasing_ops: 2
  slug: hitbtc-margin-settings-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Mark Price Candles API from HitBTC — 2 operation(s) for mark price candles.
  name: HitBTC Mark Price Candles API
  phrasing_intents:
  - id: getPublicFuturesCandlesMarkPrice
    intent: Get mark price candles for futures contracts
    question: Can I pull mark price candles for all futures contracts?
  - id: getPublicFuturesCandlesMarkPriceBySymbol
    intent: Get mark price candles for a contract
    question: What did the mark price of a futures contract do over the past day?
  phrasing_ops: 2
  slug: hitbtc-mark-price-candles-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Network Fees API from HitBTC — 5 operation(s) for network fees.
  name: HitBTC Network Fees API
  phrasing_intents:
  - id: postWalletCryptoFeesEstimate
    intent: Estimate on-chain withdrawal fees
    question: What will my network fee be on a crypto withdrawal?
  - id: getWalletCryptoFeeEstimate
    intent: Get a single on-chain withdrawal fee
    question: What is the fee to withdraw a specific amount of a coin?
  - id: postWalletCryptoFeeEstimateBulk
    intent: Estimate fees for many withdrawals
    question: Can I get fee estimates for several withdrawals in one request?
  - id: getWalletCryptoFeeWithdrawList
    intent: List fixed withdrawal fees
    question: Which coins have a fixed withdrawal fee?
  - id: getWalletCryptoFeeWithdrawHash
    intent: Get the withdrawal fees hash
    question: Can I get a hash of the current withdrawal fees?
  phrasing_ops: 5
  slug: hitbtc-network-fees-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Offchain And Commissions API from HitBTC — 4 operation(s) for offchain and commissions.
  name: HitBTC Offchain And Commissions API
  phrasing_intents:
  - id: postAccountCryptoCheckOffchainAvailable
    intent: Check if a crypto address is off-chain available
    question: Can I check whether a withdrawal address is off-chain available before sending?
  - id: getAccountCryptoEstimateWithdraw
    intent: Estimate a crypto withdrawal fee
    question: How much will a withdrawal cost me?
  - id: getAccountCryptoIsMineByAddress
    intent: Check if a crypto address belongs to my account
    question: Does a given crypto address belong to my account?
  - id: postAccountCryptoTransferConvert
    intent: Convert between crypto currencies
    question: Can I convert one cryptocurrency into another?
  phrasing_ops: 4
  slug: hitbtc-offchain-and-commissions-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Open Interest Candles API from HitBTC — 2 operation(s) for open interest candles.
  name: HitBTC Open Interest Candles API
  phrasing_intents:
  - id: getPublicFuturesCandlesOpenInterest
    intent: Get open interest candles for futures contracts
    question: How has open interest in Bitcoin futures changed over time?
  - id: getPublicFuturesCandlesOpenInterestBySymbol
    intent: Get open interest candles for one futures contract
    question: What does the open interest history look like for a single futures contract?
  phrasing_ops: 2
  slug: hitbtc-open-interest-candles-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Order Books API from HitBTC — 2 operation(s) for order books.
  name: HitBTC Order Books API
  phrasing_intents:
  - id: getPublicOrderbook
    intent: Get order books for several symbols
    question: Can I get the order book for BTC/USD and ETH/USD at once?
  - id: getPublicOrderbookBySymbol
    intent: Get an order book for one symbol
    question: What bids and asks are on the BTC/USD book?
  phrasing_ops: 2
  slug: hitbtc-order-books-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Order Lists API from HitBTC — 1 operation(s) for order lists.
  name: HitBTC Order Lists API
  phrasing_intents:
  - id: postSpotOrderList
    intent: Place an order list
    question: How do I place a set of orders that all execute together or none?
  phrasing_ops: 1
  slug: hitbtc-order-lists-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Orderbook API from HitBTC — 1 operation(s) for orderbook.
  name: HitBTC Orderbook API
  phrasing_intents:
  - id: getPublicOrderbookBySymbol
    intent: Get the order book for a symbol
    question: What are the buy and sell orders for BTC/USD right now?
  phrasing_ops: 1
  slug: hitbtc-orderbook-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Orders API from HitBTC — 2 operation(s) for orders.
  name: HitBTC Orders API
  phrasing_intents:
  - id: getSpotOrder
    intent: List active and parked spot orders
    question: Which spot orders are still active or parked on my account?
  - id: postSpotOrder
    intent: Place a spot order
    question: How do I buy or sell a spot pair on Hitbtc?
  - id: deleteSpotOrder
    intent: Cancel all active and parked spot orders
    question: How do I cancel every active and parked spot order at once?
  - id: getSpotOrderByClientOrderId
    intent: Get a spot order by client ID
    question: What is the status of one spot order I placed?
  - id: patchSpotOrderByClientOrderId
    intent: Replace a spot order by client ID
    question: How do I change the price or amount of a spot order I already placed?
  - id: deleteSpotOrderByClientOrderId
    intent: Cancel one spot order by client ID
    question: How do I cancel a single spot order by its client ID?
  phrasing_ops: 6
  slug: hitbtc-orders-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Premium Index Candles API from HitBTC — 2 operation(s) for premium index candles.
  name: HitBTC Premium Index Candles API
  phrasing_intents:
  - id: getPublicFuturesCandlesPremiumIndex
    intent: Get premium index candles
    question: Can I get the premium index candles for several futures contracts at once?
  - id: getPublicFuturesCandlesPremiumIndexBySymbol
    intent: Get premium index candles for one futures contract
    question: How do I pull premium index candles for a single futures contract on HitBTC?
  phrasing_ops: 2
  slug: hitbtc-premium-index-candles-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Price History API from HitBTC — 1 operation(s) for price history.
  name: HitBTC Price History API
  phrasing_intents:
  - id: getPublicHistory
    intent: Get price history for a currency pair
    question: Can I get daily price history for BTC/USD?
  phrasing_ops: 1
  slug: hitbtc-price-history-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Quote History API from HitBTC — 1 operation(s) for quote history.
  name: HitBTC Quote History API
  phrasing_intents:
  - id: getPublicPriceHistory
    intent: Get trade price history
    question: What has the last trade price been for a currency pair?
  phrasing_ops: 1
  slug: hitbtc-quote-history-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Quote Tickers API from HitBTC — 2 operation(s) for quote tickers.
  name: HitBTC Quote Tickers API
  phrasing_intents:
  - id: getPublicPriceTicker
    intent: Get last prices for several symbols
    question: What was the last price on BTC/USD and ETH/USD?
  - id: getPublicPriceTickerBySymbol
    intent: Get the last price for one symbol
    question: What is the current last price for BTC/USD?
  phrasing_ops: 2
  slug: hitbtc-quote-tickers-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Quotes API from HitBTC — 1 operation(s) for quotes.
  name: HitBTC Quotes API
  phrasing_intents:
  - id: getPublicPriceRate
    intent: Get the exchange rate between two currencies
    question: What is the current exchange rate from USD to EUR?
  phrasing_ops: 1
  slug: hitbtc-quotes-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Rate API from HitBTC — 1 operation(s) for rate.
  name: HitBTC Rate API
  phrasing_intents:
  - id: getPublicRate
    intent: Get a currency conversion rate
    question: What is the current price of one US dollar in euros?
  phrasing_ops: 1
  slug: hitbtc-rate-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Spot Orders API from HitBTC — 2 operation(s) for spot orders.
  name: HitBTC Spot Orders API
  phrasing_intents:
  - id: getOrder
    intent: List spot orders
    question: What spot orders have I placed?
  - id: postOrder
    intent: Place a spot order
    question: How do I buy or sell a spot pair?
  - id: deleteOrder
    intent: Cancel all spot orders
    question: How do I cancel every active spot order at once?
  - id: getOrderByClientOrderId
    intent: Get an active spot order
    question: What are the details of one active spot order?
  - id: putOrderByClientOrderId
    intent: Place a spot order with a client ID
    question: Can I place a spot order and choose my own client order ID?
  - id: patchOrderByClientOrderId
    intent: Replace a spot order
    question: Can I change the price and quantity of an existing spot order?
  - id: deleteOrderByClientOrderId
    intent: Cancel a spot order by client ID
    question: How do I cancel one spot order using my client order ID?
  phrasing_ops: 7
  slug: hitbtc-spot-orders-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Subaccounts API from HitBTC — 17 operation(s) for subaccounts.
  name: HitBTC Subaccounts API
  phrasing_intents:
  - id: getSubAcc
    intent: List subaccounts (v2)
    question: Which subaccounts does the v2 API return for my user?
  - id: postSubAccFreeze
    intent: Freeze subaccounts (v2)
    question: How do I freeze several subaccounts at once with the v2 API?
  - id: postSubAccActivate
    intent: Activate frozen subaccounts
    question: How do I unfreeze subaccounts frozen for security?
  - id: postSubAccTransfer
    intent: Transfer funds between super and subaccount (v2)
    question: How do I move funds from my super account to a subaccount with the v2 API?
  - id: getSubAccAcl
    intent: Get ACL for subaccounts (v2)
    question: What access control does the v2 API return for my subaccounts?
  - id: putSubAccAclByUserId
    intent: Set ACL for a subaccount (v2)
    question: How do I allow payouts for a subaccount with the v2 API?
  - id: getSubAccBalanceByUserId
    intent: Get a subaccount's balance (v2)
    question: What is the balance of a subaccount according to the v2 API?
  - id: getSubAccDepositAddressByUserIdByCurrency
    intent: Get a subaccount deposit address (v2)
    question: How do I get a deposit address for a subaccount with the v2 API?
  phrasing_ops: 19
  slug: hitbtc-subaccounts-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Symbol API from HitBTC — 2 operation(s) for symbol.
  name: HitBTC Symbol API
  phrasing_intents:
  - id: getPublicSymbol
    intent: List traded currency pairs
    question: Which currency pairs are traded on Hitbtc?
  - id: getPublicSymbolBySymbol
    intent: Get one traded currency pair
    question: What are the details of a single traded pair?
  phrasing_ops: 2
  slug: hitbtc-symbol-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Symbols API from HitBTC — 2 operation(s) for symbols.
  name: HitBTC Symbols API
  phrasing_intents:
  - id: getPublicSymbol
    intent: List trading symbols
    question: What symbols are available for trading?
  - id: getPublicSymbolBySymbol
    intent: Get a trading symbol
    question: What is the base and quote currency of a symbol?
  phrasing_ops: 2
  slug: hitbtc-symbols-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Ticker API from HitBTC — 2 operation(s) for ticker.
  name: HitBTC Ticker API
  phrasing_intents:
  - id: getPublicTicker
    intent: Get ticker information for several symbols
    question: What is the latest price and volume for BTC/USD and ETH/USD?
  - id: getPublicTickerBySymbol
    intent: Get the ticker for one symbol
    question: What is the current bid, ask and last price for BTC/USD?
  phrasing_ops: 2
  slug: hitbtc-ticker-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Tickers API from HitBTC — 2 operation(s) for tickers.
  name: HitBTC Tickers API
  phrasing_intents:
  - id: getPublicTicker
    intent: Get market tickers for all symbols
    question: What is the current price and volume for every trading pair?
  - id: getPublicTickerBySymbol
    intent: Get a ticker for one symbol
    question: What is the current bid, ask and volume for one trading pair?
  phrasing_ops: 2
  slug: hitbtc-tickers-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Trades API from HitBTC — 2 operation(s) for trades.
  name: HitBTC Trades API
  phrasing_intents:
  - id: getPublicTrades
    intent: Get recent trades across all symbols
    question: What trades have happened on Hitbtc recently across every symbol?
  - id: getPublicTradesBySymbol
    intent: Get recent trades for one symbol
    question: What trades happened on a single currency pair recently?
  phrasing_ops: 2
  slug: hitbtc-trades-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Trades History API from HitBTC — 2 operation(s) for trades history.
  name: HitBTC Trades History API
  phrasing_intents:
  - id: getPublicTrades
    intent: Get public trades history
    question: What trades happened on Hitbtc over a time range?
  - id: getPublicTradesBySymbol
    intent: Get trades history for one symbol
    question: What trades happened on a single currency pair?
  phrasing_ops: 2
  slug: hitbtc-trades-history-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Trading API from HitBTC — 2 operation(s) for trading.
  name: HitBTC Trading API
  phrasing_intents:
  - id: getTradingBalance
    intent: Get my trading balances
    question: What are my current balances across all trading accounts?
  - id: getTradingFeeBySymbol
    intent: Get my trading fee for a symbol
    question: What is my trading fee for BTC/USDT?
  phrasing_ops: 2
  slug: hitbtc-trading-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Trading Fees API from HitBTC — 2 operation(s) for trading fees.
  name: HitBTC Trading Fees API
  phrasing_intents:
  - id: getSpotFee
    intent: Get my personal trading fees
    question: What fee do I pay on spot trades?
  - id: getSpotFeeBySymbol
    intent: Get my fee on one symbol
    question: What fee do I pay on spot trades in BTC/USDT?
  phrasing_ops: 2
  slug: hitbtc-trading-fees-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Transactions API from HitBTC — 2 operation(s) for transactions.
  name: HitBTC Transactions API
  phrasing_intents:
  - id: getWalletTransactions
    intent: List wallet transactions
    question: How do I see my deposit and withdrawal history?
  - id: getWalletTransactionsById
    intent: Get a wallet transaction
    question: How do I look up one transaction by its id?
  phrasing_ops: 2
  slug: hitbtc-transactions-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Transfers API from HitBTC — 1 operation(s) for transfers.
  name: HitBTC Transfers API
  phrasing_intents:
  - id: postWalletTransfer
    intent: Move funds between wallet and exchange accounts
    question: How do I move crypto from my wallet to my exchange account?
  phrasing_ops: 1
  slug: hitbtc-transfers-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Wallet Balances API from HitBTC — 2 operation(s) for wallet balances.
  name: HitBTC Wallet Balances API
  phrasing_intents:
  - id: getWalletBalance
    intent: Get all wallet balances
    question: What are my non-zero wallet balances across all currencies?
  - id: getWalletBalanceByCurrency
    intent: Get a wallet balance for one currency
    question: How much of one specific currency do I have in my wallet?
  phrasing_ops: 2
  slug: hitbtc-wallet-balances-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Withdraw API from HitBTC — 3 operation(s) for withdraw.
  name: HitBTC Withdraw API
  phrasing_intents:
  - id: getAccountCryptoEstimateWithdrawLevels
    intent: Estimate withdrawal fees for a currency
    question: What fee will a withdrawal of this amount cost for a given currency?
  - id: postAccountCryptoWithdraw
    intent: Withdraw crypto to an address
    question: How do I send crypto from my account to an address?
  - id: putAccountCryptoWithdrawById
    intent: Commit a pending withdrawal
    question: How do I confirm a withdrawal I created earlier?
  - id: deleteAccountCryptoWithdrawById
    intent: Roll back a pending withdrawal
    question: How do I cancel a withdrawal I created but haven't committed yet?
  phrasing_ops: 4
  slug: hitbtc-withdraw-api
- baseURL: https://api.hitbtc.com/api/3
  baseurl_source: declared
  description: The Withdrawals API from HitBTC — 5 operation(s) for withdrawals.
  name: HitBTC Withdrawals API
  phrasing_intents:
  - id: postWalletInternalWithdraw
    intent: Move funds from one user wallet to another
    question: How do I send funds from my wallet to another exchange user's wallet?
  - id: postWalletCryptoCheckOffchainAvailable
    intent: Check if off-chain withdrawal is allowed to an address
    question: Can I withdraw crypto to a given deposit address off-chain?
  - id: postWalletCryptoWithdraw
    intent: Create a crypto withdrawal
    question: How do I withdraw crypto to an address?
  - id: putWalletCryptoWithdrawById
    intent: Commit a pending crypto withdrawal
    question: How do I commit a withdrawal I created earlier?
  - id: deleteWalletCryptoWithdrawById
    intent: Roll back a pending crypto withdrawal
    question: How do I roll back a withdrawal before it is committed?
  - id: putWalletCryptoWithdrawByIdCancel
    intent: Cancel a crypto withdrawal
    question: Can I cancel a withdrawal that is still being processed?
  phrasing_ops: 6
  slug: hitbtc-withdrawals-api
artifact_total: 139
common:
- group: other
  href: https://artifacts.apis.io/hitbtc/capabilities/hitbtc-capability-edges.yml
  title: HitBTC Business Capability Map
  type: CapabilityMap
  url: capabilities/hitbtc-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hitbtc/agentic-access/hitbtc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hitbtc-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/hitbtc/rate-limits/hitbtc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hitbtc-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/hitbtc/rules/hitbtc-rules.yml
  title: ''
  type: Spectral
  url: rules/hitbtc-rules.yml
- group: design
  href: https://artifacts.apis.io/hitbtc/json-ld/hitbtc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hitbtc-context.jsonld
- group: design
  href: https://artifacts.apis.io/hitbtc/vocabulary/hitbtc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hitbtc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hitbtc/data-model/hitbtc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hitbtc-data-model.yml
- group: operate
  href: https://artifacts.apis.io/hitbtc/changelog/hitbtc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hitbtc-changelog.yml
- group: design
  href: https://artifacts.apis.io/hitbtc/conventions/hitbtc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hitbtc-conventions.yml
- group: start
  href: https://artifacts.apis.io/hitbtc/sandbox/hitbtc-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hitbtc-sandbox.yml
- group: design
  href: https://artifacts.apis.io/hitbtc/errors/hitbtc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hitbtc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hitbtc/conformance/hitbtc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hitbtc-conformance.yml
- group: other
  href: https://artifacts.apis.io/hitbtc/hosts/hitbtc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hitbtc-hosts.yml
- group: other
  href: https://artifacts.apis.io/hitbtc/vendors/hitbtc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hitbtc-vendors.yml
- group: build
  href: https://artifacts.apis.io/hitbtc/packages/hitbtc-packages.yml
  title: ''
  type: SDKs
  url: packages/hitbtc-packages.yml
- group: build
  href: https://artifacts.apis.io/hitbtc/packages/hitbtc-packages.yml
  title: ''
  type: Packages
  url: packages/hitbtc-packages.yml
- group: auth
  href: https://artifacts.apis.io/hitbtc/authentication/hitbtc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hitbtc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hitbtc/security/hitbtc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hitbtc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hitbtc.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.hitbtc.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.hitbtc.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hitbtc-com
- group: operate
  title: ''
  type: Support
  url: https://support.hitbtc.com/en/support/home
- group: company
  title: ''
  type: Twitter
  url: https://x.com/hitbtc
created: '2026-10-13'
description: HitBTC is a cryptocurrency exchange offering spot, margin and futures trading. It publishes a public REST API (v3, with legacy v2) at api.hitbtc.com with market data, spot/margin/futures trading, wallet, sub-account and user-management endpoints, three WebSocket streaming APIs (market data, trading, wallet), HMAC (HS256) and Basic authentication, a demo sandbox at api.demo.hitbtc.com, and a Swagger UI API explorer serving its OpenAPI 3.1 contract.
image: https://api.hitbtc.com/images/favicon.png
json_schemas:
- name: Candle
  property_count: 5
  slug: hitbtc-market-data-candle-base
- name: marketData_Candle
  property_count: 7
  slug: hitbtc-market-data-candle
- name: Converted candle
  property_count: 2
  slug: hitbtc-market-data-converted-candle
- name: Converted candle
  property_count: 2
  slug: hitbtc-market-data-converted-candles
- name: marketData_CurrencyMapping
  property_count: 3
  slug: hitbtc-market-data-currency-mapping
- name: marketData_Currency
  property_count: 25
  slug: hitbtc-market-data-currency
- name: Fundings history
  property_count: 0
  slug: hitbtc-market-data-funding-history-map
- name: Funding history
  property_count: 5
  slug: hitbtc-market-data-funding-history
- name: Futures candles
  property_count: 0
  slug: hitbtc-market-data-futures-candle-map
- name: Futures info
  property_count: 0
  slug: hitbtc-market-data-futures-info-map
- name: marketData_FuturesInfo
  property_count: 0
  slug: hitbtc-market-data-futures-info
- name: Order books
  property_count: 0
  slug: hitbtc-market-data-order-book-map
- name: Order book
  property_count: 3
  slug: hitbtc-market-data-order-book
- name: marketData_SymbolMapping
  property_count: 10
  slug: hitbtc-market-data-symbol-mapping
- name: Cross
  property_count: 10
  slug: hitbtc-trading-account-cross
- name: Isolated
  property_count: 10
  slug: hitbtc-trading-account-isolated
- name: trading_Account
  property_count: 0
  slug: hitbtc-trading-account
- name: Close position request
  property_count: 2
  slug: hitbtc-trading-close-position-request
- name: Contract
  property_count: 0
  slug: hitbtc-trading-contract
- name: Currency
  property_count: 1
  slug: hitbtc-trading-currency
- name: Exchange balance
  property_count: 4
  slug: hitbtc-trading-exchange-balance
- name: Trading fees
  property_count: 2
  slug: hitbtc-trading-fee
- name: Cross
  property_count: 10
  slug: hitbtc-trading-futures-account-cross
- name: Isolated
  property_count: 10
  slug: hitbtc-trading-futures-account-isolated
- name: trading_FuturesOrderRequest
  property_count: 0
  slug: hitbtc-trading-futures-order-request
- name: trading_FuturesOrder
  property_count: 0
  slug: hitbtc-trading-futures-order
- name: trading_HistoryOrder
  property_count: 21
  slug: hitbtc-trading-history-order
- name: trading_HistoryTrade
  property_count: 15
  slug: hitbtc-trading-history-trade
- name: Leverage
  property_count: 1
  slug: hitbtc-trading-leverage-request
- name: Margin balance request
  property_count: 2
  slug: hitbtc-trading-margin-balance-request
- name: Margin order list request
  property_count: 3
  slug: hitbtc-trading-margin-order-list-request
- name: trading_MarginOrder
  property_count: 0
  slug: hitbtc-trading-margin-order
- name: Margin parameters
  property_count: 11
  slug: hitbtc-trading-margin-params
- name: Margin settings
  property_count: 6
  slug: hitbtc-trading-margin-settings
- name: trading_NewFuturesOrder
  property_count: 0
  slug: hitbtc-trading-new-futures-order
- name: trading_NewOrderRequest
  property_count: 14
  slug: hitbtc-trading-new-order-request
- name: Order list request
  property_count: 3
  slug: hitbtc-trading-order-list-request
- name: trading_Order
  property_count: 0
  slug: hitbtc-trading-order
- name: trading_PositionChangeRequest
  property_count: 2
  slug: hitbtc-trading-position-change-request
- name: Positions history
  property_count: 25
  slug: hitbtc-trading-position-history
- name: Margin position
  property_count: 18
  slug: hitbtc-trading-position
- name: Replace order request
  property_count: 0
  slug: hitbtc-trading-replace-order-request
- name: Report reason
  property_count: 1
  slug: hitbtc-trading-report-reason
- name: Set AMR request
  property_count: 4
  slug: hitbtc-trading-set-amr-request
- name: Set AMR
  property_count: 4
  slug: hitbtc-trading-set-amr
- name: trading_UserMarginAccountInfo
  property_count: 8
  slug: hitbtc-trading-user-margin-account-info
- name: trading_UserOrderInfo
  property_count: 17
  slug: hitbtc-trading-user-order-info
- name: trading_UserPositionInfo
  property_count: 10
  slug: hitbtc-trading-user-position-info
- name: wallet_AddressResponse
  property_count: 5
  slug: hitbtc-wallet-address-response
- name: Airdrop
  property_count: 11
  slug: hitbtc-wallet-airdrop
- name: Amount lock
  property_count: 9
  slug: hitbtc-wallet-amount-lock
- name: API key
  property_count: 10
  slug: hitbtc-wallet-api-key
- name: wallet_CheckOffchainRequest
  property_count: 3
  slug: hitbtc-wallet-check-offchain-request
- name: Conversion config
  property_count: 5
  slug: hitbtc-wallet-convert-config
- name: Conversion request
  property_count: 3
  slug: hitbtc-wallet-convert-request
- name: wallet_CryptoAddress
  property_count: 3
  slug: hitbtc-wallet-crypto-address
- name: Deposit address request
  property_count: 2
  slug: hitbtc-wallet-deposit-address-request
- name: Deposit address
  property_count: 5
  slug: hitbtc-wallet-deposit-address
- name: Exchange ↔ Exchange
  property_count: 0
  slug: hitbtc-wallet-double-transfer
- name: Estimated fee
  property_count: 4
  slug: hitbtc-wallet-estimated-fee-bulk
- name: Estimated fee
  property_count: 0
  slug: hitbtc-wallet-estimated-fee
- name: Withdrawal fee
  property_count: 1
  slug: hitbtc-wallet-fee
- name: Fee estimate request
  property_count: 0
  slug: hitbtc-wallet-fees-estimate-request
- name: Deposit address
  property_count: 2
  slug: hitbtc-wallet-recent-deposit-address
- name: Get fee hash response
  property_count: 1
  slug: hitbtc-wallet-res-get-fee-hash
- name: Get fee list response
  property_count: 3
  slug: hitbtc-wallet-res-get-fee-list
- name: Result
  property_count: 1
  slug: hitbtc-wallet-result
- name: Subaccount created
  property_count: 5
  slug: hitbtc-wallet-subaccount-created
- name: wallet_Transaction
  property_count: 20
  slug: hitbtc-wallet-transaction
- name: wallet_TransferConvertRequest
  property_count: 3
  slug: hitbtc-wallet-transfer-convert-request
- name: Whitelisted address
  property_count: 5
  slug: hitbtc-wallet-whitelisted-address
- name: Withdrawal request
  property_count: 10
  slug: hitbtc-wallet-withdrawal-request
jsonld:
- class_count: 120
  name: Hitbtc Context
  property_count: 202
  slug: hitbtc-context
layout: provider
modified: '2026-10-13'
name: HitBTC
nav: Providers
network: true
overview: 'HitBTC publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 61 APIs, including Account API, Addresses API, Airdrops API, and 58 more. Tagged areas include Company, Cryptocurrency, Cryptocurrency Exchange, Trading, and Market Data.


  The HitBTC catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HitBTC''s developer surface includes changelog, sandbox, authentication, documentation, API reference, support, and 18 more developer resources.'
random_paper: 38
rate_limits:
- limit_count: 13
  name: HitBTC Rate Limits
  slug: hitbtc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: HitBTC API Rules
  rule_count: 12
  severity_counts:
    error: 6
    hint: 0
    info: 3
    warn: 3
  slug: hitbtc-rules
score:
  band: developing
  composite: 43.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 20.6
      score: 12.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 43.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.1
  coverage:
    artifact_dirs: 29
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 74.4
    developer_ergonomics: 46.5
    discoverability: 71.4
    operational_transparency: 47.6
  previous_composite: 43.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 61
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/hitbtc/hitbtc-2026-11-03T133425.png
security:
- kind: authentication
  name: HitBTC Authentication
  slug: hitbtc-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: HitBTC Domain Security
  slug: hitbtc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hitbtc
tags:
- Company
- Cryptocurrency
- Cryptocurrency Exchange
- Trading
- Market Data
- Futures
- Wallets
website: https://hitbtc.com
---
