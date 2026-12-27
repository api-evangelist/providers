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
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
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
    pagination_ratio: partial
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
  score: 39.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 52
  human_in_the_loop: 0
  name: Coins.ph Agentic Access
  operation_count: 113
  slug: coinsph-agentic-access
  summary_line: 113 operations · 52 acting
api_count: 11
apis:
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  description: Account management APIs.
  name: Coins.ph Account API
  phrasing_intents:
  - id: query_crypto_account_balance
    intent: Get my crypto balances
    question: How much of each supported cryptocurrency do I have?
  - id: get_account_information
    intent: Get my trading account snapshot
    question: What are my withdrawal limits and fee tier on Coins.ph?
  phrasing_ops: 2
  slug: coinsph-account-api
- baseURL: https://api.coins.ph
  baseurl_source: contract
  description: The Account Validation API from Coins.ph — 2 operation(s) for account validation.
  name: Coins.ph Account Validation API
  phrasing_intents:
  - id: createAccountValidation
    intent: Validate a recipient's account before sending money
    question: How do I check whether a recipient's bank account is valid before sending a transfer?
  - id: getAccountValidationStatus
    intent: Check the result of an account validation
    question: Did the account validation I submitted come back with a match?
  phrasing_ops: 2
  slug: coinsph-account-validation-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  conformant_ops: 1
  description: Checkout creation and management
  name: Coins.ph Checkout API
  phrasing_intents:
  - id: createCheckout
    intent: Create a checkout link for a customer
    question: How do I generate a checkout link for a customer to pay a total amount?
  - id: getCheckoutStatus
    intent: Check a checkout's status
    question: Has a customer paid for a checkout I created?
  phrasing_ops: 2
  slug: coinsph-checkout-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  conformant_ops: 1
  description: Checkout refund operations
  name: Coins.ph Checkout Refund API
  phrasing_intents:
  - id: checkoutRefund
    intent: Refund a Checkout payment
    question: How do I refund a customer's Checkout transaction?
  - id: checkoutRefundStatusCheck
    intent: Check a Checkout refund status
    question: Has my Checkout refund gone through?
  phrasing_ops: 2
  slug: coinsph-checkout-refund-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  conformant_ops: 1
  description: Crypto deposit address
  name: Coins.ph Collections - Crypto API
  phrasing_intents:
  - id: getCryptoDepositAddress
    intent: Get a crypto deposit address
    question: Where should a customer send crypto to deposit funds?
  phrasing_ops: 1
  slug: coinsph-collections-crypto-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  conformant_ops: 1
  description: QRPH code generation and management
  name: Coins.ph Collections - QRPH API
  phrasing_intents:
  - id: generateDynamicQRPH
    intent: Generate a dynamic QR code for payments
    question: How do I generate a dynamic QR code for a customer to pay me?
  - id: cancelDynamicQRPH
    intent: Cancel a dynamic QR code
    question: Can I cancel a dynamic QR code that was already generated?
  - id: generateStaticQRPH
    intent: Generate a static QRPH code
    question: How do I get a reusable static QRPH code that customers can scan to pay me?
  - id: updateStaticQRPH
    intent: Change the state of a static QR code
    question: Can I deactivate a static QR code without regenerating it?
  - id: getStaticQRPHList
    intent: List static QR codes
    question: Which static QR codes have I generated?
  - id: getQRPHStatus
    intent: Check the status of a QR code
    question: Has a customer paid on the QR code I generated?
  phrasing_ops: 6
  slug: coinsph-collections-qrph-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  description: Convert quote and acceptance operations.
  name: Coins.ph Convert API
  phrasing_intents:
  - id: convert_get_supported_trading_pairs
    intent: List supported convert pairs
    question: Which currency pairs can I convert on Coins?
  - id: convert_get_quote
    intent: Get a conversion quote
    question: How many US dollars will I get for 100,000 PHP?
  - id: convert_accept_quote
    intent: Accept a conversion quote
    question: How do I actually execute a currency conversion at the quoted rate?
  - id: convert_query_order_history
    intent: List conversion order history
    question: What conversion orders has my account made recently?
  phrasing_ops: 4
  slug: coinsph-convert-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  description: Cash-out and disbursement operations
  name: Coins.ph Disbursements API
  phrasing_intents:
  - id: getSupportChannel
    intent: List cash-out channels for an amount
    question: Which cash-out channels support a given amount in PHP?
  - id: decodeQRPH
    intent: Decode a QR code for cash-out
    question: How do I read the details encoded in a QR code for a cash-out?
  - id: initiateCashOut
    intent: Disburse funds to a bank account
    question: How do I disburse funds to an external bank account?
  - id: cryptoApplyWithdrawal
    intent: Withdraw crypto to an external wallet
    question: How do I withdraw crypto to an external wallet?
  phrasing_ops: 4
  slug: coinsph-disbursements-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  conformant_ops: 2
  description: General endpoints for connectivity, server time, system status, and user IP.
  name: Coins.ph General API
  phrasing_intents:
  - id: test_connectivity
    intent: Check that the API is reachable
    question: Is the Coins.ph API up and responding right now?
  - id: check_server_time
    intent: Get the server's current time
    question: What time is the server right now, in Unix milliseconds?
  - id: get_user_ip
    intent: Get the IP address the server sees
    question: Which IP address is the server seeing for my current request?
  - id: check_system_status
    intent: Check whether SPOT or CONVERT is enabled
    question: Is the SPOT business type currently enabled?
  - id: get_api_keys
    intent: List my API keys
    question: Which API key do I need to authenticate requests to Coins?
  phrasing_ops: 5
  slug: coinsph-general-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  description: Manage user data stream listenKeys for WebSocket connections. A listenKey is required to establish a private WebSocket connection for receiving real-time account updates (orders, balances, positions).
  name: Coins.ph Listens API
  phrasing_intents:
  - id: create_listen_key
    intent: Start a user data stream
    question: How do I get real-time account updates like balance and order changes over a WebSocket?
  - id: keepalive_listen_key
    intent: Keep a user data stream alive
    question: How do I stop my user data stream from timing out after 60 minutes?
  - id: close_listen_key
    intent: Close a user data stream
    question: How do I close a user data stream so its listenKey can't be reused?
  phrasing_ops: 3
  slug: coinsph-listens-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  conformant_ops: 4
  description: Market data APIs.
  name: Coins.ph Markets API
  phrasing_intents:
  - id: get_cryptoasset_trading_pairs
    intent: List all cryptoasset trading pairs
    question: Which base and quote token pairs can I trade on Coins.ph?
  - id: get_order_book
    intent: Get the order book depth for a pair
    question: What are the best bid and ask prices for a symbol?
  - id: get_kline_candlestick_data
    intent: Get candlestick bars for a symbol
    question: Can I pull hourly candlesticks for BTCUSDT?
  - id: get_24hr_ticker_price_change_statistics
    intent: Get 24-hour price change stats for a symbol
    question: What was the price change and volume for BTCUSDT over the last 24 hours?
  - id: get_latest_price_for_symbol
    intent: Get the latest price for a symbol
    question: What is the current price of BTCUSDT?
  - id: get_best_price_quantity_on_order_book
    intent: Get the best bid and ask on the book
    question: What is the best bid and ask price for BTCUSDT right now?
  - id: get_recent_trades_list
    intent: List recent trades for a symbol
    question: What were the most recent trades for BTCUSDT?
  - id: get_current_average_price
    intent: Get a smoothed average price for a symbol
    question: What is the current average price for BTCUSDT?
  phrasing_ops: 8
  slug: coinsph-markets-api
- baseURL: https://ramp.pro.coins.ph
  baseurl_source: contract
  description: Fiat-to-crypto and crypto-to-fiat ramp operations
  name: Coins.ph ON/OFF Ramp API
  phrasing_intents:
  - id: getRampPaymentConfigurations
    intent: List supported ramp token pairs and networks
    question: Which crypto tokens can I buy or sell in a given country?
  - id: getRampTrialPrice
    intent: Estimate a ramp transaction price
    question: How much will a crypto-to-fiat ramp cost me?
  - id: confirmOnChainFunding
    intent: Confirm an on-chain ramp deposit
    question: How do I confirm a crypto deposit for an off-ramp?
  - id: getRampOrderDetail
    intent: Get a ramp order's status
    question: Has my ramp order been completed?
  - id: initOnChainFund
    intent: Notify merchant to send crypto on-chain
    question: How do I tell the merchant to send crypto for an off-ramp?
  phrasing_ops: 5
  slug: coinsph-on-off-ramp-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  description: Order history and details
  name: Coins.ph Order History API
  phrasing_intents:
  - id: getOrderDetails
    intent: Get a fiat order's details
    question: What are the details of a specific fiat currency order?
  - id: getFiatOrderHistoryV2
    intent: List fiat currency order history
    question: How do I see all my cash-in and cash-out orders?
  phrasing_ops: 2
  slug: coinsph-order-history-api
- baseURL: https://ramp.pro.coins.ph
  baseurl_source: contract
  description: Webhook callbacks sent to the merchant's configured callback URL when order status changes
  name: Coins.ph Ramp Callback API
  phrasing_intents:
  - id: rampOrderStatusCallback
    intent: Receive ramp order status changes
    question: What does Coins.ph send to my callback when a ramp order status changes?
  phrasing_ops: 1
  slug: coinsph-ramp-callback-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  description: Reconciliation report
  name: Coins.ph Reconciliation API
  phrasing_intents:
  - id: applyForReport
    intent: Request a reconciliation report
    question: How do I get the transaction statement file for yesterday?
  - id: retrieveReport
    intent: Download the reconciliation report
    question: Can I download the reconciliation report file for settlement?
  phrasing_ops: 2
  slug: coinsph-reconciliation-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  description: Refund operations
  name: Coins.ph Refund API
  phrasing_intents:
  - id: cashInRefund
    intent: Refund a cash-in transaction
    question: How do I refund a cash-in payment made through QRPH?
  - id: getPayerAccount
    intent: Look up the payer of a refund
    question: Who paid for a particular refund transaction?
  phrasing_ops: 2
  slug: coinsph-refund-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  conformant_ops: 1
  description: QR code scan-to-pay payment operations
  name: Coins.ph Scan to Pay API
  phrasing_intents:
  - id: paymentQRCodeDecode
    intent: Preview a scan-to-pay payment from a QR code
    question: How do I decode a QR code scanned from a merchant's payment screen?
  - id: executeScanToPayPayment
    intent: Pay a scan-to-pay QR code
    question: How do I pay a merchant using a scan-to-pay QR code?
  - id: getScanToPayPaymentResult
    intent: Check a scan-to-pay payment result
    question: Did the scan-to-pay payment I just made go through?
  - id: createKycAccount
    intent: Create a KYC account for a scan-to-pay user
    question: How do I register a new user for scan-to-pay with KYC?
  - id: getCreateAccountRequest
    intent: Check a KYC account creation request
    question: Has the KYC account creation request I sent been processed?
  phrasing_ops: 5
  slug: coinsph-scan-to-pay-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  conformant_ops: 1
  description: Spot trading operations including order placement, querying, cancellation, and trade history.
  name: Coins.ph Spot API
  phrasing_intents:
  - id: get_exchange_info
    intent: Get trading rules and symbol info
    question: What are the trading rules for a given symbol?
  - id: test_new_order
    intent: Test a trade order without sending it
    question: Can I check a buy or sell order's parameters before actually placing it?
  - id: create_new_order
    intent: Place a new trade order
    question: How do I buy or sell a coin at a limit price?
  - id: query_order
    intent: Check an order's status
    question: Has my order been filled yet?
  - id: cancel_order
    intent: Cancel an active order
    question: How do I cancel a limit order I placed by mistake?
  - id: get_open_orders
    intent: List my open orders
    question: What orders do I have open on a symbol?
  - id: cancel_all_open_orders
    intent: Cancel all open orders on a symbol
    question: How do I clear every open order on a trading pair at once?
  - id: cancel_replace_order
    intent: Cancel an order and place a new one
    question: Can I change the price of an existing open order by cancelling it and placing a new one?
  phrasing_ops: 13
  slug: coinsph-spot-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  description: Sub Account deposit, withdrawal, and transfer operations.
  name: Coins.ph Sub Account API
  phrasing_intents:
  - id: create_virtual_sub_account
    intent: Create a virtual sub-account
    question: How do I create a virtual sub-account under my master account?
  - id: query_sub_account_list
    intent: List sub-accounts under a master account
    question: Which sub-accounts exist under my master account?
  - id: query_sub_account_assets
    intent: Get a sub-account's balance
    question: What are the free and locked balances of a sub-account?
  - id: collect_sub_account_assets
    intent: Collect all sub-account funds into the master account
    question: How do I pull all sub-account balances into my master account?
  - id: retrieve_asset_collection_records
    intent: Check sub-account asset collection status
    question: Has my asset collection from sub-accounts finished?
  - id: get_sub_account_ip_restriction
    intent: Check a sub-account's IP restriction
    question: Is IP restriction enabled on a sub-account's API key?
  - id: add_sub_account_ip_restriction
    intent: Set IP restrictions on a sub-account API key
    question: How do I restrict a sub-account's API key to certain IP addresses?
  - id: delete_sub_account_ip_restriction
    intent: Remove IPs from a sub-account API key's whitelist
    question: How do I take an IP off a sub-account's API key whitelist?
  phrasing_ops: 14
  slug: coinsph-sub-account-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  description: Password-free (auto-debit) checkout
  name: Coins.ph Tokenized Checkout API
  phrasing_intents:
  - id: tokenApply
    intent: Create an auto-debit authorization link
    question: How do I let a customer pay by auto-debit without re-authorizing every time?
  - id: tokenQuery
    intent: Check an auto-debit token's status
    question: Is a customer's auto-debit token still valid or has it expired?
  - id: removePaymentToken
    intent: Revoke an auto-debit token
    question: How do I stop a customer from paying by auto-debit?
  - id: payWithToken
    intent: Pay using an auto-debit token
    question: How do I charge a customer's auto-debit token?
  phrasing_ops: 4
  slug: coinsph-tokenized-checkout-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  description: Convert trading operations
  name: Coins.ph Trading - Convert API
  phrasing_intents:
  - id: getSupportedConvertTradingPairs
    intent: List currency pairs available for convert trading
    question: Which currency pairs can I convert between?
  - id: convertFetchQuote
    intent: Get a conversion quote
    question: How many US dollars will I get for 1000 pesos?
  - id: convertAcceptQuote
    intent: Accept a convert quote
    question: How do I lock in a currency conversion at a quoted rate?
  phrasing_ops: 3
  slug: coinsph-trading-convert-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  description: OTC trading for Business Account
  name: Coins.ph Trading - OTC API
  phrasing_intents:
  - id: getOTCSupportedTradingPairs
    intent: List OTC trading pairs
    question: Which currency pairs can I trade OTC?
  - id: createRFQ
    intent: Get an OTC quote
    question: How do I get a quote to sell my crypto for fiat?
  - id: acceptRFQ
    intent: Accept an OTC quote
    question: How do I accept an OTC quote and get paid?
  - id: manualSettle
    intent: Manually settle an OTC order
    question: How do I settle a deferred OTC order manually?
  phrasing_ops: 4
  slug: coinsph-trading-otc-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  description: The Transfers API from Coins.ph — 2 operation(s) for transfers.
  name: Coins.ph Transfers API
  phrasing_intents:
  - id: post_transfers
    intent: Transfer funds between accounts
    question: How do I send money from my wallet to someone's phone number?
  - id: get_transfers
    intent: List or look up transfers
    question: How do I check the status of a transfer I sent?
  phrasing_ops: 2
  slug: coinsph-transfers-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  conformant_ops: 1
  description: Account balance, transfers, and utility endpoints
  name: Coins.ph Utility API
  phrasing_intents:
  - id: getAccountBalance
    intent: Check my account balance
    question: What is the current balance of my Coins.ph account?
  - id: p2pTransfer
    intent: Send a P2P transfer
    question: How do I send money from my Coins.ph account to another user?
  - id: getUserIP
    intent: Get my current IP address
    question: What IP address is my Coins.ph account currently using?
  phrasing_ops: 3
  slug: coinsph-utility-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  description: Virtual account creation and management
  name: Coins.ph Virtual Account API
  phrasing_intents:
  - id: createVirtualAccount
    intent: Create a virtual bank account
    question: How do I create a virtual bank account for a customer?
  - id: updateVirtualAccount
    intent: Update a virtual account's fiat or crypto settings
    question: How do I add a new fiat address to an existing virtual account?
  - id: getVirtualAccountDetails
    intent: Get a virtual account's details
    question: What are the details of a virtual account?
  - id: listVirtualAccounts
    intent: List virtual accounts
    question: Which virtual accounts does my merchant have?
  - id: reactivateVirtualAccount
    intent: Reactivate a deactivated virtual account
    question: How do I reactivate a deactivated virtual account?
  - id: deactivateVirtualAccount
    intent: Deactivate a virtual account's channels
    question: How do I deactivate the fiat channel of a virtual account?
  - id: listVirtualAccountTransactions
    intent: List transactions for a virtual account
    question: What transactions have been made to a virtual account?
  - id: checkVirtualAccountNetwork
    intent: Check a network for a virtual account
    question: Is a given address valid for a virtual account's network?
  phrasing_ops: 8
  slug: coinsph-virtual-account-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  description: Convert, Deposit, Withdraw, Transfers, and Sub Account Transfer operations.
  name: Coins.ph Wallet API
  phrasing_intents:
  - id: wallet_get_all_coins_info
    intent: Get details for all coins
    question: What is the deposit and withdrawal status for every coin?
  - id: wallet_get_deposit_address
    intent: Get a deposit address for a coin
    question: What deposit address should I send a crypto transfer to for a coin?
  - id: get_deposit_history
    intent: List deposit history
    question: Which deposits have come into my wallet recently?
  - id: post_withdraw_apply
    intent: Withdraw crypto to an external address
    question: How do I send crypto from my wallet to an external address?
  - id: get_withdraw_history
    intent: List withdrawal history
    question: Which withdrawals have I submitted and what is their status?
  - id: get_withdraw_address_whitelist
    intent: List whitelisted withdrawal addresses
    question: Which withdrawal addresses are whitelisted on my account?
  phrasing_ops: 6
  slug: coinsph-wallet-api
artifact_total: 106
asyncapis:
- description: ''
  name: Coinsph Webhooks
  slug: coinsph-webhooks
collections:
- collection_type: open
  name: TRADING Account API
  slug: open-coinsph-account-api
- collection_type: open
  name: TRADING Account Account Validation API
  slug: open-coinsph-account-validation-api
- collection_type: open
  name: TRADING Account Checkout API
  slug: open-coinsph-checkout-api
- collection_type: open
  name: TRADING Account Checkout Refund API
  slug: open-coinsph-checkout-refund-api
- collection_type: open
  name: TRADING Account Collections - Crypto API
  slug: open-coinsph-collections-crypto-api
- collection_type: open
  name: TRADING Account Collections - QRPH API
  slug: open-coinsph-collections-qrph-api
- collection_type: open
  name: TRADING Account Convert API
  slug: open-coinsph-convert-api
- collection_type: open
  name: TRADING Account Disbursements API
  slug: open-coinsph-disbursements-api
- collection_type: open
  name: TRADING Account General API
  slug: open-coinsph-general-api
- collection_type: open
  name: TRADING Account Listens API
  slug: open-coinsph-listens-api
- collection_type: open
  name: TRADING Account Markets API
  slug: open-coinsph-markets-api
- collection_type: open
  name: TRADING Account ON/OFF Ramp API
  slug: open-coinsph-on-off-ramp-api
- collection_type: open
  name: TRADING Account Order History API
  slug: open-coinsph-order-history-api
- collection_type: open
  name: TRADING Account Ramp Callback API
  slug: open-coinsph-ramp-callback-api
- collection_type: open
  name: TRADING Account Reconciliation API
  slug: open-coinsph-reconciliation-api
- collection_type: open
  name: TRADING Account Refund API
  slug: open-coinsph-refund-api
- collection_type: open
  name: TRADING Account Scan to Pay API
  slug: open-coinsph-scan-to-pay-api
- collection_type: open
  name: TRADING Account Spot API
  slug: open-coinsph-spot-api
- collection_type: open
  name: TRADING Account Sub Account API
  slug: open-coinsph-sub-account-api
- collection_type: open
  name: TRADING Account Tokenized Checkout API
  slug: open-coinsph-tokenized-checkout-api
- collection_type: open
  name: TRADING Account Trading - Convert API
  slug: open-coinsph-trading-convert-api
- collection_type: open
  name: TRADING Account Trading - OTC API
  slug: open-coinsph-trading-otc-api
- collection_type: open
  name: TRADING Account Transfers API
  slug: open-coinsph-transfers-api
- collection_type: open
  name: TRADING Account Utility API
  slug: open-coinsph-utility-api
- collection_type: open
  name: TRADING Account Virtual Account API
  slug: open-coinsph-virtual-account-api
- collection_type: open
  name: TRADING Account Wallet API
  slug: open-coinsph-wallet-api
common:
- group: operate
  href: https://artifacts.apis.io/coinsph/rate-limits/coinsph-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coinsph-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/coinsph/rules/coinsph-rules.yml
  title: ''
  type: Spectral
  url: rules/coinsph-rules.yml
- group: design
  href: https://artifacts.apis.io/coinsph/json-ld/coinsph-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coinsph-context.jsonld
- group: design
  href: https://artifacts.apis.io/coinsph/vocabulary/coinsph-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coinsph-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/coinsph/changelog/coinsph-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/coinsph-changelog.yml
- group: agent
  href: https://artifacts.apis.io/coinsph/well-known/coinsph-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coinsph-well-known.yml
- group: other
  href: https://artifacts.apis.io/coinsph/hosts/coinsph-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coinsph-hosts.yml
- group: build
  href: https://artifacts.apis.io/coinsph/integrations/coinsph-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/coinsph-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/coinsph/vendors/coinsph-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coinsph-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.coins.ph/en-ph/press
- group: start
  title: ''
  type: Login
  url: https://www.coins.ph/en-ph/login
- group: other
  href: https://artifacts.apis.io/coinsph/capabilities/coinsph-capability-edges.yml
  title: Coins.ph Business Capability Map
  type: CapabilityMap
  url: capabilities/coinsph-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.docs.coins.ph
- group: docs
  title: ''
  type: Documentation
  url: https://api.docs.coins.ph
- group: docs
  title: ''
  type: APIReference
  url: https://api.docs.coins.ph
- group: start
  title: ''
  type: GettingStarted
  url: https://api.docs.coins.ph
- group: operate
  title: ''
  type: ChangeLog
  url: https://api.docs.coins.ph/changelog
- group: operate
  title: ''
  type: Support
  url: https://support.coins.ph/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://coins.ph/en-ph/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coinsph
- group: commercial
  title: ''
  type: Pricing
  url: https://coins.ph/en-ph/fees
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coins.ph/en-ph/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coins.ph/en-ph/legal#privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coins.ph
- group: auth
  title: ''
  type: Security
  url: https://coins.ph/en-ph/bug-bounty
- group: company
  title: ''
  type: Website
  url: https://coins.ph/
- group: auth
  href: https://artifacts.apis.io/coinsph/authentication/coinsph-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coinsph-authentication.yml
- group: agent
  href: https://artifacts.apis.io/coinsph/agentic-access/coinsph-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coinsph-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/coinsph/packages/coinsph-packages.yml
  title: ''
  type: Packages
  url: packages/coinsph-packages.yml
- group: build
  href: https://artifacts.apis.io/coinsph/packages/coinsph-packages.yml
  title: ''
  type: SDKs
  url: packages/coinsph-packages.yml
- group: design
  href: https://artifacts.apis.io/coinsph/components/coinsph-components.yml
  title: ''
  type: Components
  url: components/coinsph-components.yml
- group: design
  href: https://artifacts.apis.io/coinsph/conventions/coinsph-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coinsph-conventions.yml
- group: design
  href: https://artifacts.apis.io/coinsph/conventions/coinsph-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/coinsph-conventions.yml
- group: design
  href: https://artifacts.apis.io/coinsph/lifecycle/coinsph-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coinsph-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coinsph/conformance/coinsph-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coinsph-conformance.yml
- group: design
  href: https://artifacts.apis.io/coinsph/errors/coinsph-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coinsph-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coinsph/data-model/coinsph-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coinsph-data-model.yml
- group: agent
  href: https://artifacts.apis.io/coinsph/mcp/coinsph-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/coinsph-mcp.yml
- group: auth
  href: https://artifacts.apis.io/coinsph/security/coinsph-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coinsph-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coinsph/security/coinsph-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coinsph-domain-security.yml
- group: design
  href: https://artifacts.apis.io/coinsph/asyncapi/coinsph-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/coinsph-webhooks.yml
- group: other
  href: https://artifacts.apis.io/coinsph/overlays/coinsph-payment-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coinsph-payment-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/coinsph/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/coinsph/terms/coinsph-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coinsph-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coinsph/privacy/coinsph-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coinsph-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coinsph/eligibility/coinsph-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coinsph-eligibility.yml
created: '2026-07-17'
description: Coins.ph is a BSP-regulated Philippine fintech super app combining a licensed crypto exchange (Coins Pro), an e-wallet for pesos and 170+ cryptocurrencies, and a merchant/partner payments platform. Its public developer platform exposes a Partner Integration / Payment API (QRPH collections, checkout, disbursements, refunds, virtual accounts, reconciliation) and the Coins Pro exchange API (spot trading, wallets, market data, convert, sub-accounts, and a WebSocket user-data stream), plus an on/off ramp API. All requests are authenticated with an API key and HMAC-SHA256 request signing (X-COINS-APIKEY, Timestamp, Signature). Backed by Pantera Capital and Ribbit Capital.
image: https://coins.ph/favicon.ico
json_schemas:
- name: AccountBalanceResponse
  property_count: 10
  slug: coinsph-account-balance-response
- name: CancelQRPHResponse
  property_count: 9
  slug: coinsph-cancel-qrphresponse
- name: CashInRefundRequest
  property_count: 7
  slug: coinsph-cash-in-refund-request
- name: ChannelQRCodeMap
  property_count: 13
  slug: coinsph-channel-qrcode-map
- name: CheckoutRefundData
  property_count: 10
  slug: coinsph-checkout-refund-data
- name: CheckoutStatusResponse
  property_count: 12
  slug: coinsph-checkout-status-response
- name: CreateAccountResponse
  property_count: 5
  slug: coinsph-create-account-response
- name: CreateCheckoutRequest
  property_count: 12
  slug: coinsph-create-checkout-request
- name: CreateCheckoutResponse
  property_count: 4
  slug: coinsph-create-checkout-response
- name: CreateValidationRequest
  property_count: 6
  slug: coinsph-create-validation-request
- name: CreateValidationResponse
  property_count: 3
  slug: coinsph-create-validation-response
- name: CreateVirtualAccountSuccess
  property_count: 4
  slug: coinsph-create-virtual-account-success
- name: CryptoDestination
  property_count: 7
  slug: coinsph-crypto-destination
- name: DynamicQRPHResponse
  property_count: 13
  slug: coinsph-dynamic-qrphresponse
- name: FiatBaseResponse
  property_count: 3
  slug: coinsph-fiat-base-response
- name: FiatDestination
  property_count: 4
  slug: coinsph-fiat-destination
- name: GetCreateAccountResponse
  property_count: 9
  slug: coinsph-get-create-account-response
- name: InitOnChainFundResponse
  property_count: 3
  slug: coinsph-init-on-chain-fund-response
- name: OrderDetailsResponse
  property_count: 22
  slug: coinsph-order-details-response
- name: OTCTradingPair
  property_count: 9
  slug: coinsph-otctrading-pair
- name: PaymentExecutionResponse
  property_count: 3
  slug: coinsph-payment-execution-response
- name: PaymentPreviewResponse
  property_count: 6
  slug: coinsph-payment-preview-response
- name: PaymentResultResponse
  property_count: 22
  slug: coinsph-payment-result-response
- name: QRPHStatusResponse
  property_count: 13
  slug: coinsph-qrphstatus-response
- name: RampCallbackRequest
  property_count: 11
  slug: coinsph-ramp-callback-request
- name: RampCallbackResponse
  property_count: 3
  slug: coinsph-ramp-callback-response
- name: RampOrderDetailResponse
  property_count: 3
  slug: coinsph-ramp-order-detail-response
- name: RampPaymentConfigResponse
  property_count: 3
  slug: coinsph-ramp-payment-config-response
- name: RampTrialPriceResponse
  property_count: 3
  slug: coinsph-ramp-trial-price-response
- name: StaticQRPHResponse
  property_count: 5
  slug: coinsph-static-qrphresponse
- name: SupportChannelItem
  property_count: 24
  slug: coinsph-support-channel-item
- name: TokenApplyRequest
  property_count: 4
  slug: coinsph-token-apply-request
- name: TokenApplyResponse
  property_count: 4
  slug: coinsph-token-apply-response
- name: TokenPayRequest
  property_count: 17
  slug: coinsph-token-pay-request
- name: TokenPayResponse
  property_count: 9
  slug: coinsph-token-pay-response
- name: TokenQueryRequest
  property_count: 2
  slug: coinsph-token-query-request
- name: TokenQueryResponse
  property_count: 7
  slug: coinsph-token-query-response
- name: TransferResponse
  property_count: 10
  slug: coinsph-transfer-response
- name: ValidationStatusResponse
  property_count: 3
  slug: coinsph-validation-status-response
- name: VirtualAccountCheckResult
  property_count: 8
  slug: coinsph-virtual-account-check-result
- name: VirtualAccountDetail
  property_count: 22
  slug: coinsph-virtual-account-detail
- name: VirtualAccountTransaction
  property_count: 15
  slug: coinsph-virtual-account-transaction
jsonld:
- class_count: 58
  name: Coinsph Context
  property_count: 211
  slug: coinsph-context
layout: provider
modified: '2026-07-18'
name: Coins.ph
nav: Providers
network: true
overview: 'Coins.ph publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Account API, Account Validation API, Checkout API, and 23 more. Tagged areas include Company, Cryptocurrency, Cryptocurrency Exchange, Payments, and Fintech.


  The Coins.ph catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Coins.ph''s developer surface includes changelog, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 39 more developer resources.'
random_paper: 36
rate_limits:
- limit_count: 1
  name: Coins.ph Rate Limits
  slug: coinsph-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Coins.ph API Rules
  rule_count: 59
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 14
  slug: coinsph-rules
score:
  band: strong
  composite: 64.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 19.5
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 60.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.59
  coverage:
    artifact_dirs: 44
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 72.7
    developer_ergonomics: 64.5
    discoverability: 80.4
    operational_transparency: 69.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - philippines
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 64.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 96.2
      derived: 0
      marker_coverage: 0.0
      total: 26
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/coinsph/coinsph-2026-07-25T210033.png
security:
- kind: authentication
  name: Coins.ph Authentication
  slug: coinsph-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Coins.ph Domain Security
  slug: coinsph-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Coins.ph Vulnerability Disclosure
  slug: coinsph-vulnerability-disclosure
  summary_line: contact published
skill_count: 4
skills:
- name: convert-one-crypto-to-another-via-quote-and-accept
  slug: coinsph-convert-quote
  url: https://artifacts.apis.io/coinsph/skills/coinsph-convert-quote.md
- name: collect-a-payment-with-a-dynamic-qr-ph-code
  slug: coinsph-qrph-collection
  url: https://artifacts.apis.io/coinsph/skills/coinsph-qrph-collection.md
- name: place-and-manage-a-spot-order-on-coins-pro
  slug: coinsph-spot-trading
  url: https://artifacts.apis.io/coinsph/skills/coinsph-spot-trading.md
- name: deposit-and-withdraw-crypto-on-coins-pro
  slug: coinsph-wallet-deposit-withdraw
  url: https://artifacts.apis.io/coinsph/skills/coinsph-wallet-deposit-withdraw.md
slug: coinsph
tags:
- Company
- Cryptocurrency
- Cryptocurrency Exchange
- Payments
- Fintech
- Wallets
- Philippines
- Trading
website: https://coins.ph/
---
