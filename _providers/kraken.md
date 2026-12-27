---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 54.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 63
  human_in_the_loop: 0
  name: Kraken Agentic Access
  operation_count: 147
  slug: kraken-agentic-access
  summary_line: 147 operations · 63 acting
api_count: 1
apis:
- baseURL: wss://ws.kraken.com/v2
  baseurl_source: declared
  description: 'Real-time market data and private user data over WebSocket v2 using subscribe/unsubscribe semantics. Public channels include ticker (L1), book (L2), trade, ohlc, instrument, and admin frames (status, '
  name: Kraken Spot WebSocket API v2
  slug: kraken-spot-websocket-api-v2
- description: Legacy Kraken Spot WebSocket API. Continues to operate alongside v2 but v2 is the recommended path for new integrations. Public channels include ticker, book, trade, ohlc, spread; private channels inc
  name: Kraken Spot WebSocket API v1 (Legacy)
  slug: kraken-spot-websocket-api-v1-legacy
- description: Real-time market data and private user feeds for Kraken Futures over WebSocket. Public feeds include trade, book, ticker, ticker_lite, heartbeat; private feeds include fills, open_positions, open_orde
  name: Kraken Futures WebSocket API
  slug: kraken-futures-websocket-api
- description: FIX 4.4 / 5.0 SP2 protocol access for Kraken Spot and Futures, used by institutional and high-frequency clients. Provides order management (NewOrderSingle, OrderCancelRequest, OrderCancelReplaceReques
  name: Kraken FIX API
  slug: kraken-fix-api
- description: 'REST API for Kraken''s NFT marketplace surfaces: collections, asset lookups, listings, offers, watchlist, and user portfolio views. The NFT API is consumed alongside the Spot REST API using the same AP'
  name: Kraken NFT API
  slug: kraken-nft-api
- description: REST endpoints for Kraken Earn (staking, yield, rewards). Lists strategies, allocates funds to a strategy, deallocates funds, and surfaces allocation status and reward history.
  name: Kraken Earn API
  slug: kraken-earn-api-2
- description: B2B integration API enabling partners to embed Kraken trading, custody, and Earn capabilities into their own products. Provides user management, assets, deposits, withdrawals, quote-based and custom o
  name: Kraken Embed REST API
  slug: kraken-embed-rest-api
- description: OAuth 2.0 authorization surface allowing third-party applications to request scoped delegated access to a Kraken account holder's data and trading capabilities.
  name: Kraken OAuth REST API
  slug: kraken-oauth-rest-api
- description: Fiat on/off-ramp API surface that lets partner applications offer crypto purchase and conversion experiences powered by Kraken liquidity.
  name: Kraken Ramp REST API
  slug: kraken-ramp-rest-api
- description: Institutional custody API providing programmatic access to vaulting, sub-vaulting, wallet generation, transfers, and policy/governance configuration for assets held in Kraken Custody.
  name: Kraken Custody REST API
  slug: kraken-custody-rest-api
- description: Over-the-counter execution API for institutional clients to request quotes (RFQ), execute block trades, and retrieve OTC trade history.
  name: Kraken OTC REST API
  slug: kraken-otc-rest-api
- description: Prime brokerage API surface (REST, WebSocket, FIX) for institutional clients consolidating execution, custody, financing, and reporting under a single relationship.
  name: Kraken Prime REST + WebSocket + FIX API
  slug: kraken-prime-rest-websocket-fix-api
- baseURL: https://futures.kraken.com/derivatives/api/v3
  baseurl_source: contract
  conformant_ops: 5
  description: Accounts, positions, orders, fills
  name: Kraken Account API
  phrasing_intents:
  - id: getAccounts
    intent: View balances and margin across futures accounts
    question: What are the balances and margin levels across all my Kraken futures accounts?
  - id: getOpenPositionsFutures
    intent: List open futures positions
    question: Which futures positions do I currently have open?
  - id: getOpenOrdersFutures
    intent: List open futures orders
    question: What futures orders are still resting on the book for my account?
  - id: getFills
    intent: List recent futures execution fills
    question: Which of my futures orders were filled recently?
  - id: getNotifications
    intent: Check maintenance and risk notifications
    question: Are there any maintenance or risk notices affecting my futures account?
  phrasing_ops: 5
  slug: kraken-account-api
- baseURL: https://api.kraken.com
  baseurl_source: declared
  description: Private endpoints returning account-scoped data
  name: Kraken Account Data API
  phrasing_intents:
  - id: post0PrivateBalance
    intent: Get spot account asset balances
    question: How much of each asset do I hold in my Kraken account?
  - id: post0PrivateBalanceEx
    intent: Get balances with amounts on hold and credit
    question: How much of my balance is on hold in open orders?
  - id: post0PrivateTradeBalance
    intent: Get margin equity and free margin
    question: What is my margin level and how much free margin do I have?
  - id: post0PrivateOpenOrders
    intent: List open spot orders
    question: Which spot orders do I have open right now?
  - id: post0PrivateClosedOrders
    intent: List closed or cancelled orders
    question: What orders of mine have closed or been cancelled recently?
  - id: queryOrdersInfo
    intent: Look up specific orders by ID
    question: Can I check the details of particular orders if I know their transaction IDs?
  - id: getTradesHistory
    intent: View my spot trade history
    question: What trades have I executed, newest first?
  - id: queryTradesInfo
    intent: Look up specific trades by ID
    question: Can I fetch the details of a trade if I have its trade ID?
  phrasing_ops: 12
  slug: kraken-account-data-api
- baseURL: https://futures.kraken.com/derivatives/api/v3
  baseurl_source: contract
  description: API key checks
  name: Kraken Auth API
  phrasing_intents:
  - id: checkApiKeyV3
    intent: Check an API key's permissions and expiry
    question: Is my Kraken API key still valid and when does it expire?
  phrasing_ops: 1
  slug: kraken-auth-api
- baseURL: https://futures.kraken.com/derivatives/api/v3
  baseurl_source: contract
  description: OHLC candle data and analytics
  name: Kraken Charts API
  phrasing_intents:
  - id: getChartCandles
    intent: Get candles for a futures instrument
    question: How do I get candlestick data for a futures contract?
  phrasing_ops: 1
  slug: kraken-charts-api
- baseURL: https://api.kraken.com
  baseurl_source: declared
  description: Staking and yield allocation endpoints
  name: Kraken Earn API
  phrasing_intents:
  - id: allocateEarnFunds
    intent: Put funds into an Earn strategy
    question: How do I start earning rewards by staking an asset?
  - id: deallocateEarnFunds
    intent: Withdraw funds from an Earn strategy
    question: How do I unstake funds from an Earn strategy?
  - id: getEarnAllocateStatus
    intent: Check status of a pending Earn allocation
    question: Has my last Earn allocation finished processing?
  - id: getEarnDeallocateStatus
    intent: Check status of a pending Earn deallocation
    question: Has my unstaking request completed yet?
  - id: listEarnStrategies
    intent: Browse available Earn strategies
    question: Which staking and Earn options can I use, and what APRs do they offer?
  - id: listEarnAllocations
    intent: View my current Earn allocations and rewards
    question: How much do I currently have staked and what rewards have I earned?
  phrasing_ops: 6
  slug: kraken-earn-api
- baseURL: https://api.kraken.com
  baseurl_source: declared
  description: Private endpoints for deposits, withdrawals, and transfers
  name: Kraken Funding API
  phrasing_intents:
  - id: post0PrivateDepositMethods
    intent: List deposit methods for an asset
    question: What ways can I deposit a particular asset into my account?
  - id: post0PrivateDepositAddresses
    intent: Get or generate a deposit address
    question: Where do I send crypto to deposit it into my account?
  - id: getDepositStatus
    intent: Check the status of recent deposits
    question: Has my recent deposit arrived yet?
  - id: getWithdrawalInfo
    intent: Preview withdrawal fee and limits
    question: What fee will I pay to withdraw an amount to a saved address?
  - id: post0PrivateWithdraw
    intent: Withdraw crypto or cash to a saved address
    question: How do I withdraw funds to an address I already set up?
  - id: getWithdrawalStatus
    intent: Check the status of recent withdrawals
    question: Has my withdrawal been processed yet?
  - id: post0PrivateWithdrawCancel
    intent: Cancel a pending withdrawal
    question: Can I stop a withdrawal that hasn't gone out yet?
  - id: post0PrivateWalletTransfer
    intent: Move funds from Spot to Futures wallet
    question: How do I fund my futures wallet from my spot balance?
  phrasing_ops: 8
  slug: kraken-funding-api
- baseURL: https://futures.kraken.com/derivatives/api/v3
  baseurl_source: contract
  description: Account, execution, order, trigger, and market history
  name: Kraken History API
  phrasing_intents:
  - id: getHistoricalOrders
    intent: View past futures order events
    question: What happened to my past futures orders?
  - id: getHistoricalExecutions
    intent: View past futures executions
    question: Which of my futures trades executed recently?
  - id: getHistoricalTriggers
    intent: View past stop and trigger events
    question: When did my stop or trigger orders fire?
  - id: getAccountLog
    intent: View futures account log
    question: Where can I see settlements, funding payments and transfers on my futures account?
  phrasing_ops: 4
  slug: kraken-history-api
- baseURL: https://api.kraken.com
  baseurl_source: declared
  description: Subaccount creation and inter-account transfers
  name: Kraken Subaccounts API
  phrasing_intents:
  - id: post0PrivateCreateSubaccount
    intent: Create a subaccount
    question: How do I add a subaccount under my master account?
  - id: post0PrivateAccountTransfer
    intent: Move funds between master and subaccount
    question: How do I move funds from my master account to a subaccount?
  phrasing_ops: 2
  slug: kraken-subaccounts-api
- baseURL: https://futures.kraken.com/derivatives/api/v3
  baseurl_source: contract
  description: Wallet, margin, and subaccount transfers
  name: Kraken Transfers API
  phrasing_intents:
  - id: transferFutures
    intent: Transfer funds between futures accounts
    question: How do I move collateral between my futures accounts?
  - id: withdrawalFutures
    intent: Withdraw from futures wallet to spot
    question: How do I withdraw from my futures wallet back to my spot wallet?
  phrasing_ops: 2
  slug: kraken-transfers-api
- baseURL: https://api.kraken.com
  baseurl_source: declared
  description: Endpoints that mint tokens for private WebSocket subscriptions
  name: Kraken WebSocket API
  phrasing_intents:
  - id: getWebSocketsToken
    intent: Get a token for private WebSocket feeds
    question: How do I authenticate to Kraken's private WebSocket feeds?
  phrasing_ops: 1
  slug: kraken-websocket-api
- baseURL: wss://ws.kraken.com/v2
  baseurl_source: declared
  description: The funding-beta API from Kraken — 12 operation(s) for funding-beta.
  name: Kraken Funding Beta API
  phrasing_intents:
  - id: calculateFundingFeesV1
    intent: Calculate a funding withdrawal fee
    question: How much will a withdrawal cost on a given funding method?
  - id: claimFundingDepositAddressV1
    intent: Claim a deposit address for a funding method
    question: How do I get a deposit address for a funding method?
  - id: listFundingAddressesV1
    intent: List saved funding addresses
    question: Which withdrawal addresses have I saved?
  - id: createFundingAddressV1
    intent: Save a withdrawal address
    question: How do I save a withdrawal address for a network?
  - id: listFundingWithdrawalsV1
    intent: List funding withdrawals
    question: What funding withdrawals have I made?
  - id: createFundingWithdrawalV1
    intent: Withdraw funds to a saved address
    question: How do I withdraw funds from my account to a saved address?
  - id: updateFundingAddressV1
    intent: Rename or redescribe a saved withdrawal address
    question: How do I rename a withdrawal address I already saved?
  - id: deleteFundingAddressV1
    intent: Delete a saved withdrawal address
    question: How do I remove a withdrawal address I no longer use?
  phrasing_ops: 15
  slug: kraken-funding-beta-api
- baseURL: wss://ws.kraken.com/v2
  baseurl_source: declared
  description: The Transparency API from Kraken — 2 operation(s) for transparency.
  name: Kraken Transparency API
  phrasing_intents:
  - id: getPreTrade
    intent: Get pre-trade order book levels
    question: What are the best bid and ask prices and quantities for a pair before a trade?
  - id: getPostTrade
    intent: List spot trades
    question: What trades happened on the spot exchange recently?
  phrasing_ops: 2
  slug: kraken-transparency-api
- baseURL: https://api.kraken.com/0
  baseurl_source: declared
  description: The Market Data API from Kraken, for market data.
  name: Kraken Market Data API
  phrasing_intents:
  - id: getInstruments
    intent: List futures instruments
    question: Which futures contracts can I trade?
  - id: getInstrumentsStatus
    intent: Check futures instrument trading status
    question: Is trading paused on any futures instruments right now?
  - id: getTickers
    intent: Get tickers for all futures instruments
    question: What are the latest prices across all futures contracts?
  - id: getTickerForSymbol
    intent: Get the ticker for one futures instrument
    question: What is the latest price of a specific futures contract?
  - id: getOrderBookFutures
    intent: Get the order book for a futures instrument
    question: What does the futures order book look like for a contract?
  - id: getMarketHistory
    intent: Get public trade history for a futures instrument
    question: What trades recently happened on a futures contract?
  - id: getServerTime
    intent: Get the exchange server time
    question: What time does the Kraken server think it is?
  - id: getSystemStatus
    intent: Check exchange system status
    question: Is the exchange online or in maintenance right now?
  phrasing_ops: 15
  slug: kraken-market-data-api
- baseURL: https://api.kraken.com/0
  baseurl_source: declared
  description: The Trading API from Kraken, for trading.
  name: Kraken Trading API
  phrasing_intents:
  - id: sendOrder
    intent: Place a futures order
    question: How do I place a limit order on a futures contract?
  - id: editOrderFutures
    intent: Modify a resting futures order
    question: Can I change the size or limit price of a futures order already on the book?
  - id: cancelOrderFutures
    intent: Cancel one futures order
    question: How do I cancel a single futures order?
  - id: cancelAllOrdersFutures
    intent: Cancel all futures orders
    question: How do I cancel every open futures order at once?
  - id: cancelAllOrdersAfterFutures
    intent: Arm a futures dead man's switch
    question: How do I make sure my futures orders get cancelled if my bot disconnects?
  - id: batchOrderFutures
    intent: Place, edit and cancel futures orders in a batch
    question: Can I send several futures order changes in one request?
  - id: addOrder
    intent: Place a spot or margin order
    question: How do I place a market or limit order on a spot pair?
  - id: addOrderBatch
    intent: Place up to 15 spot orders at once
    question: Can I submit several orders on one spot pair in a single request?
  phrasing_ops: 14
  slug: kraken-trading-api
arazzos:
- description: List open orders, amend one in place, then confirm the new terms.
  name: Kraken Amend an Open Order
  slug: kraken-amend-open-order-workflow
- description: Read the account balance and live ticker, then branch on funding before buying.
  name: Kraken Balance-Aware Spot Buy
  slug: kraken-balance-aware-buy-workflow
- description: Inspect an order, cancel it, then place a replacement order.
  name: Kraken Cancel and Replace a Spot Order
  slug: kraken-cancel-and-replace-order-workflow
- description: Pick an Earn strategy, allocate funds, then poll until the allocation settles.
  name: Kraken Allocate Earn Funds and Confirm
  slug: kraken-earn-allocate-and-confirm-workflow
- description: Check spot balance, transfer to the futures wallet, then confirm it landed.
  name: Kraken Fund the Futures Wallet from Spot
  slug: kraken-fund-futures-wallet-workflow
- description: Pull account balances, open positions, and recent fills for a futures risk view.
  name: Kraken Futures Account Snapshot
  slug: kraken-futures-account-snapshot-workflow
- description: Check instrument status and ticker, place a futures order, then confirm it is open.
  name: Kraken Place a Futures Order
  slug: kraken-place-futures-order-workflow
- description: Check system status and live ticker, place a spot order, then confirm it.
  name: Kraken Preflight and Place Spot Order
  slug: kraken-preflight-place-spot-order-workflow
- description: Pull trade history, drill into specific trades, then tie them to ledger entries.
  name: Kraken Reconcile Spot Trade History
  slug: kraken-reconcile-trade-history-workflow
- description: Check balance and withdrawal fees, withdraw to a saved address, then track status.
  name: Kraken Withdraw Funds with Fee Preview
  slug: kraken-withdraw-funds-workflow
artifact_total: 447
asyncapis:
- description: 'Public WebSocket API for the Kraken cryptocurrency exchange (Spot v2). Provides real-time market data through subscribe/unsubscribe semantics over JSON. Channels documented here are restricted to the '
  name: Kraken Spot WebSocket API v2
  slug: kraken-asyncapi
- description: ''
  name: Kraken Webhooks
  slug: kraken-webhooks
collections:
- collection_type: postman
  name: Kraken Futures REST API
  slug: postman-kraken-futures-rest
- collection_type: postman
  name: Kraken Spot REST API
  slug: postman-kraken-spot-rest
- collection_type: open
  name: Kraken Futures REST Account API
  slug: open-kraken-account-api
- collection_type: open
  name: Kraken Futures REST Account Account Data API
  slug: open-kraken-account-data-api
- collection_type: open
  name: Kraken Futures REST Account Auth API
  slug: open-kraken-auth-api
- collection_type: open
  name: Kraken Futures REST Account Charts API
  slug: open-kraken-charts-api
- collection_type: open
  name: Kraken Futures REST Account Earn API
  slug: open-kraken-earn-api
- collection_type: open
  name: Kraken Futures REST Account Funding API
  slug: open-kraken-funding-api
- collection_type: open
  name: Kraken Futures REST API
  slug: open-kraken-futures-rest
- collection_type: open
  name: Kraken Futures REST Account History API
  slug: open-kraken-history-api
- collection_type: open
  name: Kraken Futures REST Account Market Data API
  slug: open-kraken-market-data-api
- collection_type: open
  name: Kraken Spot REST API
  slug: open-kraken-spot-rest
- collection_type: open
  name: Kraken Futures REST Account Subaccounts API
  slug: open-kraken-subaccounts-api
- collection_type: open
  name: Kraken Futures REST Account Trading API
  slug: open-kraken-trading-api
- collection_type: open
  name: Kraken Futures REST Account Transfers API
  slug: open-kraken-transfers-api
- collection_type: open
  name: Kraken Futures REST Account WebSocket API
  slug: open-kraken-websocket-api
common:
- group: design
  href: https://artifacts.apis.io/kraken/rules/kraken-rules.yml
  title: ''
  type: Spectral
  url: rules/kraken-rules.yml
- group: design
  href: https://artifacts.apis.io/kraken/rules/kraken-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/kraken-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/kraken/rules/kraken-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/kraken-asyncapi-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/kraken/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kraken/asyncapi/kraken-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kraken-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/kraken/changelog/kraken-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kraken-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.payward.com/
- group: other
  href: https://artifacts.apis.io/kraken/a2a/kraken-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/kraken-a2a.yml
- group: other
  href: https://artifacts.apis.io/kraken/hosts/kraken-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kraken-hosts.yml
- group: build
  href: https://artifacts.apis.io/kraken/integrations/kraken-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/kraken-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/kraken/vendors/kraken-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kraken-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.kraken.com/features/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.kraken.com/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.kraken.com/press/releases
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kraken.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kraken.com/exchange/api-reference/unified-websocket
- group: other
  href: https://artifacts.apis.io/kraken/capabilities/kraken-capability-edges.yml
  title: Kraken Business Capability Map
  type: CapabilityMap
  url: capabilities/kraken-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kraken/agentic-access/kraken-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kraken-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kraken/security/kraken-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kraken-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kraken/security/kraken-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kraken-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kraken/security/kraken-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kraken-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kraken/authentication/kraken-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kraken-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/kraken/overview
- group: design
  href: https://artifacts.apis.io/kraken/arazzo/kraken-amend-open-order-workflow.yml
  title: Kraken Amend an Open Order
  type: Arazzo
  url: arazzo/kraken-amend-open-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/kraken/arazzo/kraken-balance-aware-buy-workflow.yml
  title: Kraken Balance-Aware Spot Buy
  type: Arazzo
  url: arazzo/kraken-balance-aware-buy-workflow.yml
- group: design
  href: https://artifacts.apis.io/kraken/arazzo/kraken-cancel-and-replace-order-workflow.yml
  title: Kraken Cancel and Replace a Spot Order
  type: Arazzo
  url: arazzo/kraken-cancel-and-replace-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/kraken/arazzo/kraken-earn-allocate-and-confirm-workflow.yml
  title: Kraken Allocate Earn Funds and Confirm
  type: Arazzo
  url: arazzo/kraken-earn-allocate-and-confirm-workflow.yml
- group: design
  href: https://artifacts.apis.io/kraken/arazzo/kraken-fund-futures-wallet-workflow.yml
  title: Kraken Fund the Futures Wallet from Spot
  type: Arazzo
  url: arazzo/kraken-fund-futures-wallet-workflow.yml
- group: design
  href: https://artifacts.apis.io/kraken/arazzo/kraken-futures-account-snapshot-workflow.yml
  title: Kraken Futures Account Snapshot
  type: Arazzo
  url: arazzo/kraken-futures-account-snapshot-workflow.yml
- group: design
  href: https://artifacts.apis.io/kraken/arazzo/kraken-place-futures-order-workflow.yml
  title: Kraken Place a Futures Order
  type: Arazzo
  url: arazzo/kraken-place-futures-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/kraken/arazzo/kraken-preflight-place-spot-order-workflow.yml
  title: Kraken Preflight and Place Spot Order
  type: Arazzo
  url: arazzo/kraken-preflight-place-spot-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/kraken/arazzo/kraken-reconcile-trade-history-workflow.yml
  title: Kraken Reconcile Spot Trade History
  type: Arazzo
  url: arazzo/kraken-reconcile-trade-history-workflow.yml
- group: design
  href: https://artifacts.apis.io/kraken/arazzo/kraken-withdraw-funds-workflow.yml
  title: Kraken Withdraw Funds with Fee Preview
  type: Arazzo
  url: arazzo/kraken-withdraw-funds-workflow.yml
- group: agent
  href: https://artifacts.apis.io/kraken/well-known/kraken-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kraken-well-known.yml
- group: auth
  href: https://artifacts.apis.io/kraken/well-known/kraken-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kraken-security.txt
- group: agent
  href: https://artifacts.apis.io/kraken/mcp/kraken-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kraken-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kraken/llms/kraken-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kraken-llms.txt
- group: other
  href: https://artifacts.apis.io/kraken/overlays/kraken-spot-rest-overlay.yaml
  title: Kraken Spot REST enhancements
  type: Overlay
  url: overlays/kraken-spot-rest-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kraken/overlays/kraken-futures-rest-overlay.yaml
  title: Kraken Futures REST enhancements
  type: Overlay
  url: overlays/kraken-futures-rest-overlay.yaml
- group: design
  href: https://artifacts.apis.io/kraken/conformance/kraken-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kraken-conformance.yml
- group: design
  href: https://artifacts.apis.io/kraken/errors/kraken-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/kraken-error-codes.yml
- group: design
  href: https://artifacts.apis.io/kraken/lifecycle/kraken-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kraken-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/kraken/sandbox/kraken-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/kraken-sandbox.yml
- group: design
  href: https://artifacts.apis.io/kraken/conventions/kraken-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kraken-conventions.yml
- group: design
  href: https://artifacts.apis.io/kraken/data-model/kraken-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kraken-data-model.yml
- group: build
  href: https://artifacts.apis.io/kraken/cli/kraken-cli.yml
  title: Kraken CLI command surface
  type: CLI
  url: cli/kraken-cli.yml
- group: company
  title: ''
  type: Website
  url: https://www.kraken.com/
- group: start
  title: ''
  type: Portal
  url: https://docs.kraken.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kraken.com/api/docs/guides/global-intro
- group: start
  title: ''
  type: Signup
  url: https://www.kraken.com/sign-up
- group: auth
  title: ''
  type: Authentication
  url: https://docs.kraken.com/api/docs/guides/spot-rest-auth
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kraken.com/features/fee-schedule
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kraken.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kraken.com/legal/privacy
- group: company
  title: ''
  type: Blog
  url: https://blog.kraken.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kraken.com/
- group: operate
  title: ''
  type: Support
  url: https://support.kraken.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/krakenfx
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CryptoFacilities
- group: build
  title: Kraken Go SDK (Spot + Derivatives)
  type: SDKs
  url: https://github.com/krakenfx/api-go
- group: build
  title: Kraken PHP API Client (Spot)
  type: SDKs
  url: https://github.com/krakenfx/kraken-api-client
- group: build
  title: Kraken Python WebSocket Client
  type: SDKs
  url: https://github.com/krakenfx/kraken-wsclient-py
- group: build
  title: Crypto Facilities REST v3 Python (Futures)
  type: SDKs
  url: https://github.com/CryptoFacilities/REST-v3-Python
- group: build
  title: Crypto Facilities REST v3 Java (Futures)
  type: SDKs
  url: https://github.com/CryptoFacilities/REST-v3-Java
- group: build
  title: Crypto Facilities REST v3 C# (Futures)
  type: SDKs
  url: https://github.com/CryptoFacilities/REST-v3-CSharp
- group: build
  title: Crypto Facilities REST v3 Node.js (Futures)
  type: SDKs
  url: https://github.com/CryptoFacilities/REST-v3-NodeJs
- group: build
  title: Crypto Facilities REST v3 Kotlin (Futures)
  type: SDKs
  url: https://github.com/CryptoFacilities/REST-v3-kotlin
- group: build
  title: Crypto Facilities WebSocket v1 Python (Futures)
  type: SDKs
  url: https://github.com/CryptoFacilities/WebSocket-v1-Python
- group: build
  title: Crypto Facilities WebSocket v1 C# (Futures)
  type: SDKs
  url: https://github.com/CryptoFacilities/WebSocket-v1-CSharp
- group: build
  title: Crypto Facilities WebSocket v1 Rust (Futures)
  type: SDKs
  url: https://github.com/CryptoFacilities/WebSocket-v1-Rust
- group: build
  title: Kraken CLI (Rust, AI-native, MCP-capable)
  type: CLI
  url: https://github.com/krakenfx/kraken-cli
- group: build
  title: Kraken CLI MCP Server (official)
  type: Tools
  url: https://github.com/krakenfx/kraken-cli
- group: build
  title: oilst/kraken-mcp (community FastMCP server)
  type: Tools
  url: https://github.com/oilst/kraken-mcp
- group: build
  title: Kraken Wallet (self-custody)
  type: Tools
  url: https://github.com/krakenfx/wallet
- group: design
  href: https://artifacts.apis.io/kraken/rules/kraken-rules.yml
  title: ''
  type: SpectralRules
  url: rules/kraken-rules.yml
- group: design
  href: https://artifacts.apis.io/kraken/vocabulary/kraken-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kraken-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kraken/json-ld/kraken-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kraken-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/kraken/plans/kraken-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kraken-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kraken/rate-limits/kraken-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kraken-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kraken/finops/kraken-finops.yml
  title: ''
  type: FinOps
  url: finops/kraken-finops.yml
- group: other
  href: https://artifacts.apis.io/kraken/privacy/kraken-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kraken-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kraken/eligibility/kraken-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kraken-eligibility.yml
coverage:
  checked: '2026-12-09'
  detail: API documentation is served as a JavaScript‑rendered site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.kraken.com/api/
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-28'
description: Kraken is one of the world's largest and longest-running cryptocurrency exchanges, founded in 2011 and headquartered in San Francisco. Kraken offers Spot and Futures trading, staking and yield through Kraken Earn, NFT marketplace access, OTC services, custody, prime brokerage, and a B2B Embed surface for partners. Kraken exposes a comprehensive set of APIs spanning REST, WebSocket, and FIX across the Spot exchange, Futures exchange (Kraken Futures, formerly Crypto Facilities), institutional services (Custody, OTC, Prime), and partner integration surfaces (Embed, Ramp, OAuth).
examples:
- key_count: 3
  name: Futures Rest Batch Order Futures 200 Example
  slug: futures-rest-batch-order-futures-200-example
- key_count: 3
  name: Futures Rest Cancel All Orders After Futures 200 Example
  slug: futures-rest-cancel-all-orders-after-futures-200-example
- key_count: 3
  name: Futures Rest Cancel All Orders Futures 200 Example
  slug: futures-rest-cancel-all-orders-futures-200-example
- key_count: 3
  name: Futures Rest Cancel Order Futures 200 Example
  slug: futures-rest-cancel-order-futures-200-example
- key_count: 3
  name: Futures Rest Check Api Key V3 200 Example
  slug: futures-rest-check-api-key-v3-200-example
- key_count: 3
  name: Futures Rest Edit Order Futures 200 Example
  slug: futures-rest-edit-order-futures-200-example
- key_count: 3
  name: Futures Rest Get Account Log 200 Example
  slug: futures-rest-get-account-log-200-example
- key_count: 4
  name: Futures Rest Get Accounts 200 Example
  slug: futures-rest-get-accounts-200-example
- key_count: 3
  name: Futures Rest Get Chart Candles 200 Example
  slug: futures-rest-get-chart-candles-200-example
- key_count: 3
  name: Futures Rest Get Fills 200 Example
  slug: futures-rest-get-fills-200-example
- key_count: 3
  name: Futures Rest Get Historical Executions 200 Example
  slug: futures-rest-get-historical-executions-200-example
- key_count: 3
  name: Futures Rest Get Historical Orders 200 Example
  slug: futures-rest-get-historical-orders-200-example
- key_count: 3
  name: Futures Rest Get Historical Triggers 200 Example
  slug: futures-rest-get-historical-triggers-200-example
- key_count: 4
  name: Futures Rest Get Instruments 200 Example
  slug: futures-rest-get-instruments-200-example
- key_count: 3
  name: Futures Rest Get Instruments Status 200 Example
  slug: futures-rest-get-instruments-status-200-example
- key_count: 3
  name: Futures Rest Get Market History 200 Example
  slug: futures-rest-get-market-history-200-example
- key_count: 3
  name: Futures Rest Get Notifications 200 Example
  slug: futures-rest-get-notifications-200-example
- key_count: 3
  name: Futures Rest Get Open Orders Futures 200 Example
  slug: futures-rest-get-open-orders-futures-200-example
- key_count: 3
  name: Futures Rest Get Open Positions Futures 200 Example
  slug: futures-rest-get-open-positions-futures-200-example
- key_count: 3
  name: Futures Rest Get Order Book Futures 200 Example
  slug: futures-rest-get-order-book-futures-200-example
- key_count: 3
  name: Futures Rest Get Ticker For Symbol 200 Example
  slug: futures-rest-get-ticker-for-symbol-200-example
- key_count: 4
  name: Futures Rest Get Tickers 200 Example
  slug: futures-rest-get-tickers-200-example
- key_count: 3
  name: Futures Rest Send Order 200 Example
  slug: futures-rest-send-order-200-example
- key_count: 3
  name: Futures Rest Transfer Futures 200 Example
  slug: futures-rest-transfer-futures-200-example
- key_count: 3
  name: Futures Rest Withdrawal Futures 200 Example
  slug: futures-rest-withdrawal-futures-200-example
- key_count: 2
  name: Spot Rest Account Transfer 200 Example
  slug: spot-rest-account-transfer-200-example
- key_count: 2
  name: Spot Rest Add Order 200 Example
  slug: spot-rest-add-order-200-example
- key_count: 2
  name: Spot Rest Add Order Batch 200 Example
  slug: spot-rest-add-order-batch-200-example
- key_count: 2
  name: Spot Rest Allocate Earn Funds 200 Example
  slug: spot-rest-allocate-earn-funds-200-example
- key_count: 2
  name: Spot Rest Amend Order 200 Example
  slug: spot-rest-amend-order-200-example
- key_count: 2
  name: Spot Rest Cancel All Orders 200 Example
  slug: spot-rest-cancel-all-orders-200-example
- key_count: 2
  name: Spot Rest Cancel All Orders After 200 Example
  slug: spot-rest-cancel-all-orders-after-200-example
- key_count: 2
  name: Spot Rest Cancel Order 200 Example
  slug: spot-rest-cancel-order-200-example
- key_count: 2
  name: Spot Rest Cancel Order Batch 200 Example
  slug: spot-rest-cancel-order-batch-200-example
- key_count: 2
  name: Spot Rest Cancel Withdrawal 200 Example
  slug: spot-rest-cancel-withdrawal-200-example
- key_count: 2
  name: Spot Rest Create Subaccount 200 Example
  slug: spot-rest-create-subaccount-200-example
- key_count: 2
  name: Spot Rest Deallocate Earn Funds 200 Example
  slug: spot-rest-deallocate-earn-funds-200-example
- key_count: 2
  name: Spot Rest Edit Order 200 Example
  slug: spot-rest-edit-order-200-example
- key_count: 2
  name: Spot Rest Get Account Balance 200 Example
  slug: spot-rest-get-account-balance-200-example
- key_count: 2
  name: Spot Rest Get Asset Info 200 Example
  slug: spot-rest-get-asset-info-200-example
- key_count: 2
  name: Spot Rest Get Closed Orders 200 Example
  slug: spot-rest-get-closed-orders-200-example
- key_count: 2
  name: Spot Rest Get Deposit Addresses 200 Example
  slug: spot-rest-get-deposit-addresses-200-example
- key_count: 2
  name: Spot Rest Get Deposit Methods 200 Example
  slug: spot-rest-get-deposit-methods-200-example
- key_count: 2
  name: Spot Rest Get Deposit Status 200 Example
  slug: spot-rest-get-deposit-status-200-example
- key_count: 2
  name: Spot Rest Get Earn Allocate Status 200 Example
  slug: spot-rest-get-earn-allocate-status-200-example
- key_count: 2
  name: Spot Rest Get Earn Deallocate Status 200 Example
  slug: spot-rest-get-earn-deallocate-status-200-example
- key_count: 2
  name: Spot Rest Get Extended Balance 200 Example
  slug: spot-rest-get-extended-balance-200-example
- key_count: 2
  name: Spot Rest Get Ledgers Info 200 Example
  slug: spot-rest-get-ledgers-info-200-example
- key_count: 2
  name: Spot Rest Get Ohlc Data 200 Example
  slug: spot-rest-get-ohlc-data-200-example
- key_count: 2
  name: Spot Rest Get Open Orders 200 Example
  slug: spot-rest-get-open-orders-200-example
- key_count: 2
  name: Spot Rest Get Open Positions 200 Example
  slug: spot-rest-get-open-positions-200-example
- key_count: 2
  name: Spot Rest Get Order Book 200 Example
  slug: spot-rest-get-order-book-200-example
- key_count: 2
  name: Spot Rest Get Recent Spreads 200 Example
  slug: spot-rest-get-recent-spreads-200-example
- key_count: 2
  name: Spot Rest Get Recent Trades 200 Example
  slug: spot-rest-get-recent-trades-200-example
- key_count: 2
  name: Spot Rest Get Server Time 200 Example
  slug: spot-rest-get-server-time-200-example
- key_count: 2
  name: Spot Rest Get System Status 200 Example
  slug: spot-rest-get-system-status-200-example
- key_count: 2
  name: Spot Rest Get Ticker Information 200 Example
  slug: spot-rest-get-ticker-information-200-example
- key_count: 2
  name: Spot Rest Get Tradable Asset Pairs 200 Example
  slug: spot-rest-get-tradable-asset-pairs-200-example
- key_count: 2
  name: Spot Rest Get Trade Balance 200 Example
  slug: spot-rest-get-trade-balance-200-example
- key_count: 2
  name: Spot Rest Get Trade Volume 200 Example
  slug: spot-rest-get-trade-volume-200-example
- key_count: 2
  name: Spot Rest Get Trades History 200 Example
  slug: spot-rest-get-trades-history-200-example
- key_count: 2
  name: Spot Rest Get Web Sockets Token 200 Example
  slug: spot-rest-get-web-sockets-token-200-example
- key_count: 2
  name: Spot Rest Get Withdrawal Info 200 Example
  slug: spot-rest-get-withdrawal-info-200-example
- key_count: 2
  name: Spot Rest Get Withdrawal Status 200 Example
  slug: spot-rest-get-withdrawal-status-200-example
- key_count: 2
  name: Spot Rest List Earn Allocations 200 Example
  slug: spot-rest-list-earn-allocations-200-example
- key_count: 2
  name: Spot Rest List Earn Strategies 200 Example
  slug: spot-rest-list-earn-strategies-200-example
- key_count: 2
  name: Spot Rest Query Ledgers 200 Example
  slug: spot-rest-query-ledgers-200-example
- key_count: 2
  name: Spot Rest Query Orders Info 200 Example
  slug: spot-rest-query-orders-info-200-example
- key_count: 2
  name: Spot Rest Query Trades Info 200 Example
  slug: spot-rest-query-trades-info-200-example
- key_count: 2
  name: Spot Rest Wallet Transfer 200 Example
  slug: spot-rest-wallet-transfer-200-example
- key_count: 2
  name: Spot Rest Withdraw Funds 200 Example
  slug: spot-rest-withdraw-funds-200-example
features:
- description: Spot trading on 200+ cryptocurrency pairs with limit, market, stop loss, take profit, stop-loss-limit, take-profit-limit, settle position, trailing stop, and iceberg order types.
  name: Spot Trading
- description: Margin trading on supported pairs with leverage up to 5x for eligible users in eligible jurisdictions.
  name: Margin Trading
- description: Perpetual and fixed-maturity futures on Bitcoin, Ethereum, and other major assets via Kraken Futures.
  name: Futures Trading
- description: On-chain and off-chain staking plus opt-in bonded yield strategies across supported proof-of-stake and DeFi assets.
  name: Kraken Earn (Staking and Yield)
- description: Browse, list, bid, and buy NFTs across Ethereum and Solana with gas-free transactions and fiat settlement.
  name: NFT Marketplace
- description: Logical subaccount creation and inter-account transfers for institutional and family-office structuring.
  name: Subaccounts
- description: White-label trading, custody, and Earn primitives that partners can embed into their own consumer or business products.
  name: Embed (B2B Integration)
- description: OAuth 2.0 surface enabling third-party apps to act on a user's behalf with scoped permissions.
  name: OAuth Delegated Access
- description: Colocation endpoints in London (colo-london.*) for ultra-low-latency access to Spot, Futures, FIX, and WebSocket surfaces.
  name: Co-located Connectivity
- description: FIX 4.4 / 5.0 SP2 connectivity for institutional execution and market data flows.
  name: FIX Connectivity
- description: Modern WebSocket v2 surface supporting subscribe/unsubscribe for market data and authenticated request/response trading methods.
  name: WebSocket v2 with Authenticated Trading
- description: Automatic cancellation of resting orders when the trading session terminates, protecting algorithmic strategies from runaway risk.
  name: Cancel on Disconnect
finops:
- has_sources: true
  method: generated
  name: Kraken Finops
  primary_unit: ''
  service_category: Cryptocurrency Exchange + Brokerage
  slug: kraken-finops
  template: false
image: https://assets.kraken.com/marketing/web/kraken-logo.svg
integrations:
- description: Kraken Futures uses the Crypto Facilities REST v3 and WebSocket v1 protocols, with public GitHub example clients in multiple languages.
  name: Crypto Facilities (Kraken Futures)
- description: Self-custody wallet that signs transactions locally; integrates with dApps and uses Kraken-published OAuth helpers.
  name: Kraken Wallet
- description: The Kraken CLI ships an embedded MCP server so any MCP-compatible agent runtime (Claude, Gemini, Cursor) can drive Kraken accounts.
  name: Model Context Protocol
- description: Kraken markets are available as a charting source on TradingView, and Kraken Pro embeds TradingView charts in its web client.
  name: TradingView
- description: Kraken Spot is supported as a first-class exchange adapter in the CCXT cryptocurrency exchange library.
  name: CCXT
json_schemas:
- name: Account
  property_count: 6
  slug: futures-rest-account
- name: AccountsResponse
  property_count: 4
  slug: futures-rest-accounts-response
- name: EditOrderFuturesRequest
  property_count: 7
  slug: futures-rest-edit-order-futures-request
- name: Instrument
  property_count: 10
  slug: futures-rest-instrument
- name: InstrumentsResponse
  property_count: 4
  slug: futures-rest-instruments-response
- name: SendOrderRequest
  property_count: 11
  slug: futures-rest-send-order-request
- name: Ticker
  property_count: 18
  slug: futures-rest-ticker
- name: TickersResponse
  property_count: 4
  slug: futures-rest-tickers-response
- name: AccountTransferRequest
  property_count: 6
  slug: kraken-account-transfer-request
- name: AccountTransferResponse
  property_count: 2
  slug: kraken-account-transfer-response
- name: AccountsResponse
  property_count: 4
  slug: kraken-accounts-response
- name: AddOrderRequest
  property_count: 24
  slug: kraken-add-order-request
- name: Add Standard Order Request Body
  property_count: 25
  slug: kraken-add
- name: addresses-4
  property_count: 2
  slug: kraken-addresses-4
- name: Amend Order Request Body
  property_count: 10
  slug: kraken-amend
- name: amends-2
  property_count: 1
  slug: kraken-amends-2
- name: Asset
  property_count: 8
  slug: kraken-asset
- name: BaseEnvelope
  property_count: 3
  slug: kraken-base-envelope
- name: Add Standard Order Request Body
  property_count: 7
  slug: kraken-batchadd
- name: BookData
  property_count: 5
  slug: kraken-book-data
- name: BookEnvelope
  property_count: 3
  slug: kraken-book-envelope
- name: Candle
  property_count: 10
  slug: kraken-candle
- name: CreateSubaccountRequest
  property_count: 4
  slug: kraken-create-subaccount-request
- name: CreateSubaccountResponse
  property_count: 2
  slug: kraken-create-subaccount-response
- name: EarnAllocateRequest
  property_count: 4
  slug: kraken-earn-allocate-request
- name: EarnAllocationsResponse
  property_count: 2
  slug: kraken-earn-allocations-response
- name: EarnStatusResponse
  property_count: 2
  slug: kraken-earn-status-response
- name: EarnStrategiesRequest
  property_count: 7
  slug: kraken-earn-strategies-request
- name: EarnStrategiesResponse
  property_count: 2
  slug: kraken-earn-strategies-response
- name: edit-2
  property_count: 2
  slug: kraken-edit-2
- name: Edit Standard Order Request Body
  property_count: 13
  slug: kraken-edit
- name: emergencyEvent
  property_count: 8
  slug: kraken-emergency-event
- name: error
  property_count: 0
  slug: kraken-error
- name: google.protobuf.Timestamp
  property_count: 0
  slug: kraken-google-protobuf-timestamp
- name: InstrumentEnvelope
  property_count: 3
  slug: kraken-instrument-envelope
- name: methods-4
  property_count: 2
  slug: kraken-methods-4
- name: nonce
  property_count: 0
  slug: kraken-nonce
- name: NoncedRequest
  property_count: 2
  slug: kraken-nonced-request
- name: OHLCEnvelope
  property_count: 3
  slug: kraken-ohlc-envelope
- name: ohlc
  property_count: 2
  slug: kraken-ohlc
- name: Pair
  property_count: 16
  slug: kraken-pair
- name: AssetPair
  property_count: 25
  slug: kraken-pairs
- name: PingRequest
  property_count: 2
  slug: kraken-ping-request
- name: PongResponse
  property_count: 8
  slug: kraken-pong-response
- name: PostTradeResponse
  property_count: 2
  slug: kraken-post-trade
- name: PreTradeResponse
  property_count: 2
  slug: kraken-pre-trade
- name: PriceLevel
  property_count: 2
  slug: kraken-price-level
- name: Query Orders Info Request Body
  property_count: 7
  slug: kraken-query
- name: recent-2
  property_count: 2
  slug: kraken-recent-2
- name: Get Status of Recent Withdrawals Request Body
  property_count: 9
  slug: kraken-recent-3
- name: Get Status of Recent Deposits Request Body
  property_count: 9
  slug: kraken-recent
- name: scheduledMaintenanceEvent
  property_count: 11
  slug: kraken-scheduled-maintenance-event
- name: SubscribeBookRequest
  property_count: 3
  slug: kraken-subscribe-book-request
- name: SubscribeInstrumentRequest
  property_count: 3
  slug: kraken-subscribe-instrument-request
- name: SubscribeOHLCRequest
  property_count: 3
  slug: kraken-subscribe-ohlc-request
- name: SubscribeRequestBase
  property_count: 2
  slug: kraken-subscribe-request-base
- name: SubscribeTickerRequest
  property_count: 3
  slug: kraken-subscribe-ticker-request
- name: SubscribeTradeRequest
  property_count: 3
  slug: kraken-subscribe-trade-request
- name: SubscriptionStatusResponse
  property_count: 8
  slug: kraken-subscription-status-response
- name: SystemStatusResponse
  property_count: 2
  slug: kraken-system-status-response
- name: ticker-2
  property_count: 2
  slug: kraken-ticker-2
- name: TickerEnvelope
  property_count: 3
  slug: kraken-ticker-envelope
- name: Ticker
  property_count: 12
  slug: kraken-ticker
- name: Trade
  property_count: 27
  slug: kraken-trade-2
- name: TradeBalanceResponse
  property_count: 2
  slug: kraken-trade-balance-response
- name: TradeEnvelope
  property_count: 3
  slug: kraken-trade-envelope
- name: Trade
  property_count: 7
  slug: kraken-trade
- name: TradeVolumeResponse
  property_count: 2
  slug: kraken-trade-volume-response
- name: UnsubscribeBookRequest
  property_count: 3
  slug: kraken-unsubscribe-book-request
- name: UnsubscribeInstrumentRequest
  property_count: 3
  slug: kraken-unsubscribe-instrument-request
- name: UnsubscribeOHLCRequest
  property_count: 3
  slug: kraken-unsubscribe-ohlc-request
- name: UnsubscribeRequestBase
  property_count: 2
  slug: kraken-unsubscribe-request-base
- name: UnsubscribeTickerRequest
  property_count: 3
  slug: kraken-unsubscribe-ticker-request
- name: UnsubscribeTradeRequest
  property_count: 3
  slug: kraken-unsubscribe-trade-request
- name: volume
  property_count: 2
  slug: kraken-volume
- name: WebSocketsTokenResponse
  property_count: 2
  slug: kraken-web-sockets-token-response
- name: withdrawal
  property_count: 8
  slug: kraken-withdrawal
- name: AccountTransferRequest
  property_count: 6
  slug: spot-rest-account-transfer-request
- name: AccountTransferResponse
  property_count: 2
  slug: spot-rest-account-transfer-response
- name: AddOrderBatchRequest
  property_count: 6
  slug: spot-rest-add-order-batch-request
- name: AddOrderBatchResponse
  property_count: 2
  slug: spot-rest-add-order-batch-response
- name: AddOrderRequest
  property_count: 24
  slug: spot-rest-add-order-request
- name: AddOrderResponse
  property_count: 2
  slug: spot-rest-add-order-response
- name: AmendOrderRequest
  property_count: 10
  slug: spot-rest-amend-order-request
- name: AmendOrderResponse
  property_count: 2
  slug: spot-rest-amend-order-response
- name: AssetInfoResponse
  property_count: 2
  slug: spot-rest-asset-info-response
- name: AssetInfo
  property_count: 6
  slug: spot-rest-asset-info
- name: AssetPair
  property_count: 20
  slug: spot-rest-asset-pair
- name: AssetPairsResponse
  property_count: 2
  slug: spot-rest-asset-pairs-response
- name: BalanceExResponse
  property_count: 2
  slug: spot-rest-balance-ex-response
- name: BalanceResponse
  property_count: 2
  slug: spot-rest-balance-response
- name: CancelAllAfterRequest
  property_count: 3
  slug: spot-rest-cancel-all-after-request
- name: CancelAllAfterResponse
  property_count: 2
  slug: spot-rest-cancel-all-after-response
- name: CancelAllResponse
  property_count: 2
  slug: spot-rest-cancel-all-response
- name: CancelOrderBatchRequest
  property_count: 3
  slug: spot-rest-cancel-order-batch-request
- name: CancelOrderBatchResponse
  property_count: 2
  slug: spot-rest-cancel-order-batch-response
- name: CancelOrderRequest
  property_count: 4
  slug: spot-rest-cancel-order-request
- name: CancelOrderResponse
  property_count: 2
  slug: spot-rest-cancel-order-response
- name: ClosedOrdersRequest
  property_count: 9
  slug: spot-rest-closed-orders-request
- name: ClosedOrdersResponse
  property_count: 2
  slug: spot-rest-closed-orders-response
- name: CreateSubaccountRequest
  property_count: 4
  slug: spot-rest-create-subaccount-request
- name: CreateSubaccountResponse
  property_count: 2
  slug: spot-rest-create-subaccount-response
- name: DepositAddressesRequest
  property_count: 6
  slug: spot-rest-deposit-addresses-request
- name: DepositAddressesResponse
  property_count: 2
  slug: spot-rest-deposit-addresses-response
- name: DepositMethodsResponse
  property_count: 2
  slug: spot-rest-deposit-methods-response
- name: DepositStatusRequest
  property_count: 8
  slug: spot-rest-deposit-status-request
- name: DepositStatusResponse
  property_count: 2
  slug: spot-rest-deposit-status-response
- name: EarnAllocateRequest
  property_count: 4
  slug: spot-rest-earn-allocate-request
- name: EarnAllocationsResponse
  property_count: 2
  slug: spot-rest-earn-allocations-response
- name: EarnSimpleResponse
  property_count: 2
  slug: spot-rest-earn-simple-response
- name: EarnStatusResponse
  property_count: 2
  slug: spot-rest-earn-status-response
- name: EarnStrategiesRequest
  property_count: 7
  slug: spot-rest-earn-strategies-request
- name: EarnStrategiesResponse
  property_count: 2
  slug: spot-rest-earn-strategies-response
- name: EarnStrategy
  property_count: 12
  slug: spot-rest-earn-strategy
- name: EditOrderRequest
  property_count: 13
  slug: spot-rest-edit-order-request
- name: EditOrderResponse
  property_count: 2
  slug: spot-rest-edit-order-response
- name: FundingTxn
  property_count: 11
  slug: spot-rest-funding-txn
- name: LedgerEntry
  property_count: 9
  slug: spot-rest-ledger-entry
- name: LedgersRequest
  property_count: 8
  slug: spot-rest-ledgers-request
- name: LedgersResponse
  property_count: 2
  slug: spot-rest-ledgers-response
- name: OHLCResponse
  property_count: 2
  slug: spot-rest-ohlc-response
- name: OpenOrdersRequest
  property_count: 5
  slug: spot-rest-open-orders-request
- name: OpenOrdersResponse
  property_count: 2
  slug: spot-rest-open-orders-response
- name: OpenPositionsRequest
  property_count: 5
  slug: spot-rest-open-positions-request
- name: OpenPositionsResponse
  property_count: 2
  slug: spot-rest-open-positions-response
- name: OrderBookResponse
  property_count: 2
  slug: spot-rest-order-book-response
- name: OrderBook
  property_count: 2
  slug: spot-rest-order-book
- name: OrderInfo
  property_count: 18
  slug: spot-rest-order-info
- name: Position
  property_count: 17
  slug: spot-rest-position
- name: QueryLedgersRequest
  property_count: 4
  slug: spot-rest-query-ledgers-request
- name: QueryLedgersResponse
  property_count: 2
  slug: spot-rest-query-ledgers-response
- name: QueryOrdersRequest
  property_count: 6
  slug: spot-rest-query-orders-request
- name: QueryOrdersResponse
  property_count: 2
  slug: spot-rest-query-orders-response
- name: QueryTradesRequest
  property_count: 4
  slug: spot-rest-query-trades-request
- name: QueryTradesResponse
  property_count: 2
  slug: spot-rest-query-trades-response
- name: RecentSpreadsResponse
  property_count: 2
  slug: spot-rest-recent-spreads-response
- name: RecentTradesResponse
  property_count: 2
  slug: spot-rest-recent-trades-response
- name: ServerTimeResponse
  property_count: 2
  slug: spot-rest-server-time-response
- name: SystemStatusResponse
  property_count: 2
  slug: spot-rest-system-status-response
- name: TickerResponse
  property_count: 2
  slug: spot-rest-ticker-response
- name: Ticker
  property_count: 9
  slug: spot-rest-ticker
- name: TradeBalanceRequest
  property_count: 3
  slug: spot-rest-trade-balance-request
- name: TradeBalanceResponse
  property_count: 2
  slug: spot-rest-trade-balance-response
- name: TradeInfo
  property_count: 13
  slug: spot-rest-trade-info
- name: TradeVolumeRequest
  property_count: 4
  slug: spot-rest-trade-volume-request
- name: TradeVolumeResponse
  property_count: 2
  slug: spot-rest-trade-volume-response
- name: TradesHistoryRequest
  property_count: 7
  slug: spot-rest-trades-history-request
- name: TradesHistoryResponse
  property_count: 2
  slug: spot-rest-trades-history-response
- name: WalletTransferRequest
  property_count: 6
  slug: spot-rest-wallet-transfer-request
- name: WalletTransferResponse
  property_count: 2
  slug: spot-rest-wallet-transfer-response
- name: WebSocketsTokenResponse
  property_count: 2
  slug: spot-rest-web-sockets-token-response
- name: WithdrawCancelRequest
  property_count: 4
  slug: spot-rest-withdraw-cancel-request
- name: WithdrawCancelResponse
  property_count: 2
  slug: spot-rest-withdraw-cancel-response
- name: WithdrawInfoRequest
  property_count: 5
  slug: spot-rest-withdraw-info-request
- name: WithdrawInfoResponse
  property_count: 2
  slug: spot-rest-withdraw-info-response
- name: WithdrawRequest
  property_count: 7
  slug: spot-rest-withdraw-request
- name: WithdrawResponse
  property_count: 2
  slug: spot-rest-withdraw-response
- name: WithdrawStatusRequest
  property_count: 8
  slug: spot-rest-withdraw-status-request
- name: WithdrawStatusResponse
  property_count: 2
  slug: spot-rest-withdraw-status-response
json_structures:
- name: Futures Rest Account Structure
  property_count: 6
  slug: futures-rest-account-structure
- name: Futures Rest Accounts Response Structure
  property_count: 0
  slug: futures-rest-accounts-response-structure
- name: Futures Rest Edit Order Futures Request Structure
  property_count: 7
  slug: futures-rest-edit-order-futures-request-structure
- name: Futures Rest Instrument Structure
  property_count: 10
  slug: futures-rest-instrument-structure
- name: Futures Rest Instruments Response Structure
  property_count: 0
  slug: futures-rest-instruments-response-structure
- name: Futures Rest Send Order Request Structure
  property_count: 11
  slug: futures-rest-send-order-request-structure
- name: Futures Rest Ticker Structure
  property_count: 18
  slug: futures-rest-ticker-structure
- name: Futures Rest Tickers Response Structure
  property_count: 0
  slug: futures-rest-tickers-response-structure
- name: Kraken Asset Structure
  property_count: 8
  slug: kraken-asset-structure
- name: Kraken Book Data Structure
  property_count: 5
  slug: kraken-book-data-structure
- name: Kraken Book Envelope Structure
  property_count: 3
  slug: kraken-book-envelope-structure
- name: Kraken Candle Structure
  property_count: 10
  slug: kraken-candle-structure
- name: Kraken Instrument Envelope Structure
  property_count: 3
  slug: kraken-instrument-envelope-structure
- name: Kraken Ohlc Envelope Structure
  property_count: 3
  slug: kraken-ohlc-envelope-structure
- name: Kraken Pair Structure
  property_count: 16
  slug: kraken-pair-structure
- name: Kraken Ping Request Structure
  property_count: 2
  slug: kraken-ping-request-structure
- name: Kraken Pong Response Structure
  property_count: 8
  slug: kraken-pong-response-structure
- name: Kraken Price Level Structure
  property_count: 2
  slug: kraken-price-level-structure
- name: Kraken Subscribe Book Request Structure
  property_count: 0
  slug: kraken-subscribe-book-request-structure
- name: Kraken Subscribe Instrument Request Structure
  property_count: 0
  slug: kraken-subscribe-instrument-request-structure
- name: Kraken Subscribe Ohlc Request Structure
  property_count: 0
  slug: kraken-subscribe-ohlc-request-structure
- name: Kraken Subscribe Request Base Structure
  property_count: 2
  slug: kraken-subscribe-request-base-structure
- name: Kraken Subscribe Ticker Request Structure
  property_count: 0
  slug: kraken-subscribe-ticker-request-structure
- name: Kraken Subscribe Trade Request Structure
  property_count: 0
  slug: kraken-subscribe-trade-request-structure
- name: Kraken Subscription Status Response Structure
  property_count: 8
  slug: kraken-subscription-status-response-structure
- name: Kraken Ticker Envelope Structure
  property_count: 3
  slug: kraken-ticker-envelope-structure
- name: Kraken Ticker Structure
  property_count: 12
  slug: kraken-ticker-structure
- name: Kraken Trade Envelope Structure
  property_count: 3
  slug: kraken-trade-envelope-structure
- name: Kraken Trade Structure
  property_count: 7
  slug: kraken-trade-structure
- name: Kraken Unsubscribe Book Request Structure
  property_count: 0
  slug: kraken-unsubscribe-book-request-structure
- name: Kraken Unsubscribe Instrument Request Structure
  property_count: 0
  slug: kraken-unsubscribe-instrument-request-structure
- name: Kraken Unsubscribe Ohlc Request Structure
  property_count: 0
  slug: kraken-unsubscribe-ohlc-request-structure
- name: Kraken Unsubscribe Request Base Structure
  property_count: 2
  slug: kraken-unsubscribe-request-base-structure
- name: Kraken Unsubscribe Ticker Request Structure
  property_count: 0
  slug: kraken-unsubscribe-ticker-request-structure
- name: Kraken Unsubscribe Trade Request Structure
  property_count: 0
  slug: kraken-unsubscribe-trade-request-structure
- name: Spot Rest Account Transfer Request Structure
  property_count: 0
  slug: spot-rest-account-transfer-request-structure
- name: Spot Rest Account Transfer Response Structure
  property_count: 0
  slug: spot-rest-account-transfer-response-structure
- name: Spot Rest Add Order Batch Request Structure
  property_count: 0
  slug: spot-rest-add-order-batch-request-structure
- name: Spot Rest Add Order Batch Response Structure
  property_count: 0
  slug: spot-rest-add-order-batch-response-structure
- name: Spot Rest Add Order Request Structure
  property_count: 0
  slug: spot-rest-add-order-request-structure
- name: Spot Rest Add Order Response Structure
  property_count: 0
  slug: spot-rest-add-order-response-structure
- name: Spot Rest Amend Order Request Structure
  property_count: 0
  slug: spot-rest-amend-order-request-structure
- name: Spot Rest Amend Order Response Structure
  property_count: 0
  slug: spot-rest-amend-order-response-structure
- name: Spot Rest Asset Info Response Structure
  property_count: 0
  slug: spot-rest-asset-info-response-structure
- name: Spot Rest Asset Info Structure
  property_count: 6
  slug: spot-rest-asset-info-structure
- name: Spot Rest Asset Pair Structure
  property_count: 20
  slug: spot-rest-asset-pair-structure
- name: Spot Rest Asset Pairs Response Structure
  property_count: 0
  slug: spot-rest-asset-pairs-response-structure
- name: Spot Rest Balance Ex Response Structure
  property_count: 0
  slug: spot-rest-balance-ex-response-structure
- name: Spot Rest Balance Response Structure
  property_count: 0
  slug: spot-rest-balance-response-structure
- name: Spot Rest Cancel All After Request Structure
  property_count: 0
  slug: spot-rest-cancel-all-after-request-structure
- name: Spot Rest Cancel All After Response Structure
  property_count: 0
  slug: spot-rest-cancel-all-after-response-structure
- name: Spot Rest Cancel All Response Structure
  property_count: 0
  slug: spot-rest-cancel-all-response-structure
- name: Spot Rest Cancel Order Batch Request Structure
  property_count: 0
  slug: spot-rest-cancel-order-batch-request-structure
- name: Spot Rest Cancel Order Batch Response Structure
  property_count: 0
  slug: spot-rest-cancel-order-batch-response-structure
- name: Spot Rest Cancel Order Request Structure
  property_count: 0
  slug: spot-rest-cancel-order-request-structure
- name: Spot Rest Cancel Order Response Structure
  property_count: 0
  slug: spot-rest-cancel-order-response-structure
- name: Spot Rest Closed Orders Request Structure
  property_count: 0
  slug: spot-rest-closed-orders-request-structure
- name: Spot Rest Closed Orders Response Structure
  property_count: 0
  slug: spot-rest-closed-orders-response-structure
- name: Spot Rest Create Subaccount Request Structure
  property_count: 0
  slug: spot-rest-create-subaccount-request-structure
- name: Spot Rest Create Subaccount Response Structure
  property_count: 0
  slug: spot-rest-create-subaccount-response-structure
- name: Spot Rest Deposit Addresses Request Structure
  property_count: 0
  slug: spot-rest-deposit-addresses-request-structure
- name: Spot Rest Deposit Addresses Response Structure
  property_count: 0
  slug: spot-rest-deposit-addresses-response-structure
- name: Spot Rest Deposit Methods Response Structure
  property_count: 0
  slug: spot-rest-deposit-methods-response-structure
- name: Spot Rest Deposit Status Request Structure
  property_count: 0
  slug: spot-rest-deposit-status-request-structure
- name: Spot Rest Deposit Status Response Structure
  property_count: 0
  slug: spot-rest-deposit-status-response-structure
- name: Spot Rest Earn Allocate Request Structure
  property_count: 0
  slug: spot-rest-earn-allocate-request-structure
- name: Spot Rest Earn Allocations Response Structure
  property_count: 0
  slug: spot-rest-earn-allocations-response-structure
- name: Spot Rest Earn Simple Response Structure
  property_count: 0
  slug: spot-rest-earn-simple-response-structure
- name: Spot Rest Earn Status Response Structure
  property_count: 0
  slug: spot-rest-earn-status-response-structure
- name: Spot Rest Earn Strategies Request Structure
  property_count: 0
  slug: spot-rest-earn-strategies-request-structure
- name: Spot Rest Earn Strategies Response Structure
  property_count: 0
  slug: spot-rest-earn-strategies-response-structure
- name: Spot Rest Earn Strategy Structure
  property_count: 12
  slug: spot-rest-earn-strategy-structure
- name: Spot Rest Edit Order Request Structure
  property_count: 0
  slug: spot-rest-edit-order-request-structure
- name: Spot Rest Edit Order Response Structure
  property_count: 0
  slug: spot-rest-edit-order-response-structure
- name: Spot Rest Funding Txn Structure
  property_count: 11
  slug: spot-rest-funding-txn-structure
- name: Spot Rest Ledger Entry Structure
  property_count: 9
  slug: spot-rest-ledger-entry-structure
- name: Spot Rest Ledgers Request Structure
  property_count: 0
  slug: spot-rest-ledgers-request-structure
- name: Spot Rest Ledgers Response Structure
  property_count: 0
  slug: spot-rest-ledgers-response-structure
- name: Spot Rest Ohlc Response Structure
  property_count: 0
  slug: spot-rest-ohlc-response-structure
- name: Spot Rest Open Orders Request Structure
  property_count: 0
  slug: spot-rest-open-orders-request-structure
- name: Spot Rest Open Orders Response Structure
  property_count: 0
  slug: spot-rest-open-orders-response-structure
- name: Spot Rest Open Positions Request Structure
  property_count: 0
  slug: spot-rest-open-positions-request-structure
- name: Spot Rest Open Positions Response Structure
  property_count: 0
  slug: spot-rest-open-positions-response-structure
- name: Spot Rest Order Book Response Structure
  property_count: 0
  slug: spot-rest-order-book-response-structure
- name: Spot Rest Order Book Structure
  property_count: 2
  slug: spot-rest-order-book-structure
- name: Spot Rest Order Info Structure
  property_count: 18
  slug: spot-rest-order-info-structure
- name: Spot Rest Position Structure
  property_count: 17
  slug: spot-rest-position-structure
- name: Spot Rest Query Ledgers Request Structure
  property_count: 0
  slug: spot-rest-query-ledgers-request-structure
- name: Spot Rest Query Ledgers Response Structure
  property_count: 0
  slug: spot-rest-query-ledgers-response-structure
- name: Spot Rest Query Orders Request Structure
  property_count: 0
  slug: spot-rest-query-orders-request-structure
- name: Spot Rest Query Orders Response Structure
  property_count: 0
  slug: spot-rest-query-orders-response-structure
- name: Spot Rest Query Trades Request Structure
  property_count: 0
  slug: spot-rest-query-trades-request-structure
- name: Spot Rest Query Trades Response Structure
  property_count: 0
  slug: spot-rest-query-trades-response-structure
- name: Spot Rest Recent Spreads Response Structure
  property_count: 0
  slug: spot-rest-recent-spreads-response-structure
- name: Spot Rest Recent Trades Response Structure
  property_count: 0
  slug: spot-rest-recent-trades-response-structure
- name: Spot Rest Server Time Response Structure
  property_count: 0
  slug: spot-rest-server-time-response-structure
- name: Spot Rest System Status Response Structure
  property_count: 0
  slug: spot-rest-system-status-response-structure
- name: Spot Rest Ticker Response Structure
  property_count: 0
  slug: spot-rest-ticker-response-structure
- name: Spot Rest Ticker Structure
  property_count: 9
  slug: spot-rest-ticker-structure
- name: Spot Rest Trade Balance Request Structure
  property_count: 0
  slug: spot-rest-trade-balance-request-structure
- name: Spot Rest Trade Balance Response Structure
  property_count: 0
  slug: spot-rest-trade-balance-response-structure
- name: Spot Rest Trade Info Structure
  property_count: 13
  slug: spot-rest-trade-info-structure
- name: Spot Rest Trade Volume Request Structure
  property_count: 0
  slug: spot-rest-trade-volume-request-structure
- name: Spot Rest Trade Volume Response Structure
  property_count: 0
  slug: spot-rest-trade-volume-response-structure
- name: Spot Rest Trades History Request Structure
  property_count: 0
  slug: spot-rest-trades-history-request-structure
- name: Spot Rest Trades History Response Structure
  property_count: 0
  slug: spot-rest-trades-history-response-structure
- name: Spot Rest Wallet Transfer Request Structure
  property_count: 0
  slug: spot-rest-wallet-transfer-request-structure
- name: Spot Rest Wallet Transfer Response Structure
  property_count: 0
  slug: spot-rest-wallet-transfer-response-structure
- name: Spot Rest Web Sockets Token Response Structure
  property_count: 0
  slug: spot-rest-web-sockets-token-response-structure
- name: Spot Rest Withdraw Cancel Request Structure
  property_count: 0
  slug: spot-rest-withdraw-cancel-request-structure
- name: Spot Rest Withdraw Cancel Response Structure
  property_count: 0
  slug: spot-rest-withdraw-cancel-response-structure
- name: Spot Rest Withdraw Info Request Structure
  property_count: 0
  slug: spot-rest-withdraw-info-request-structure
- name: Spot Rest Withdraw Info Response Structure
  property_count: 0
  slug: spot-rest-withdraw-info-response-structure
- name: Spot Rest Withdraw Request Structure
  property_count: 0
  slug: spot-rest-withdraw-request-structure
- name: Spot Rest Withdraw Response Structure
  property_count: 0
  slug: spot-rest-withdraw-response-structure
- name: Spot Rest Withdraw Status Request Structure
  property_count: 0
  slug: spot-rest-withdraw-status-request-structure
- name: Spot Rest Withdraw Status Response Structure
  property_count: 0
  slug: spot-rest-withdraw-status-response-structure
jsonld:
- class_count: 16
  name: Kraken Context
  property_count: 25
  slug: kraken-context
layout: provider
mcp_servers:
- description: Kraken ships an official MCP server embedded in the Kraken CLI (krakenfx/kraken-cli). Running `kraken mcp` starts a Model Context Protocol server over stdio that exposes 151 tools across the Spot, Fut
  name: Kraken MCP Server
  slug: kraken
modified: '2026-06-20'
name: Kraken
nav: Providers
network: true
overview: 'Kraken publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Spot WebSocket API v2, Account API, Account Data API, and 23 more. Tagged areas include Kraken, Cryptocurrency, Exchange, Trading, and Market Data.


  The Kraken catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Kraken''s developer surface includes changelog, documentation, API reference, authentication, sandbox, CLI, developer portal, and 75 more developer resources.'
plans:
- name: Kraken Plans Pricing
  plan_count: 8
  slug: kraken-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 16
  name: Kraken Rate Limits
  slug: kraken-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Kraken — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: kraken-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Kraken — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: kraken-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 35
  extends:
  - '@stoplight/spectral:oas'
  name: Kraken API Rules
  rule_count: 35
  severity_counts:
    error: 15
    hint: 0
    info: 3
    warn: 17
  slug: kraken-rules
score:
  band: exemplar
  composite: 68.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.08
      facet: regulatory
      mean: 20.6
      score: 47.8
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 61.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.83
  coverage:
    artifact_dirs: 48
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 61.7
    contract_governance: 31.8
    contract_quality: 49.6
    developer_ergonomics: 91.3
    discoverability: 73.3
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 68.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 8
      marker_coverage: 62.5
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 47.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/kraken/kraken-2026-06-20T184148.png
security:
- kind: authentication
  name: Kraken Authentication
  slug: kraken-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Kraken Domain Security
  slug: kraken-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Kraken Vulnerability Disclosure
  slug: kraken-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Kraken Trust Center
  slug: kraken-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
skill_count: 3
skills:
- name: kraken-fund-withdrawal
  slug: kraken-fund-withdrawal
  url: https://artifacts.apis.io/kraken/skills/kraken-fund-withdrawal.md
- name: kraken-get-account-balance
  slug: kraken-get-account-balance
  url: https://artifacts.apis.io/kraken/skills/kraken-get-account-balance.md
- name: kraken-trading-place-and-cancel-order
  slug: kraken-trading-place-and-cancel-order
  url: https://artifacts.apis.io/kraken/skills/kraken-trading-place-and-cancel-order.md
slug: kraken
solutions:
- description: The simplified Kraken consumer app for buying, selling, sending, and staking crypto with a fixed 1.0% / 1.5% spread on instant and custom orders.
  name: Kraken
- description: The advanced trading platform with full Spot, Margin, and Futures surfaces, volume-tiered maker/taker fees from 0.25%/0.40% down to 0.00%/0.10% at $10M+ 30-day USD volume.
  name: Kraken Pro
- description: Institutional offering bundling Custody, OTC, Prime brokerage, colocation, FIX, and dedicated relationship management.
  name: Kraken Institutional
- description: B2B integration platform letting partners offer Kraken trading, custody, and Earn primitives inside their own products.
  name: Kraken Embed
tags:
- Kraken
- Cryptocurrency
- Exchange
- Trading
- Market Data
- Spot Trading
- Futures
- Derivatives
- Staking
- Earn
- NFT
- WebSocket
- FIX
- Custody
- OTC
- Prime Brokerage
- Embed
- OAuth
- Public APIs
- Real-Time
- Authentication
use_cases:
- description: Build and operate automated trading strategies against Kraken Spot using REST for order management and WebSocket v2 for low-latency market data and execution streams.
  name: Algorithmic Spot Trading
- description: Use real-time order book and ticker feeds with low-latency colocation endpoints to power arbitrage strategies across Kraken and other venues.
  name: Cross-Exchange Arbitrage
- description: Run market-making strategies on Kraken Futures using batched order entry, WebSocket fills, and FIX for high-volume connectivity.
  name: Derivatives Market Making
- description: Manage corporate or fund treasury balances using Kraken Custody and programmatic transfers, deposits, and withdrawals.
  name: Treasury and Custody Operations
- description: Offer staking and yield products to end users via Kraken Earn allocation/deallocation endpoints, exposed through your own product.
  name: Staking-as-a-Service
- description: Partners (fintechs, neobanks, wallets) use Kraken Embed to add trading, conversion, and custody capabilities to their own apps without building exchange infrastructure.
  name: Embedded Crypto Brokerage
- description: Use the NFT API to power portfolio dashboards, valuation feeds, and collection-level analytics.
  name: NFT Portfolio Management
- description: Use the Kraken CLI's built-in MCP server (or the community oilst/kraken-mcp) to let LLM agents place orders, manage positions, and stream market data with tool-calling.
  name: AI Agent Trading
- description: Pull trades history, ledgers, deposits, and withdrawals to drive tax-lot accounting, regulatory reporting, and audit pipelines.
  name: Tax and Reporting Pipelines
website: https://www.kraken.com/
---
