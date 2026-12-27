---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Jupiter Agentic Access
  operation_count: 28
  slug: jupiter-ag-agentic-access
  summary_line: 28 operations · 5 acting
api_count: 14
apis:
- description: Returns the best swap route across Solana DEX liquidity and produces a versioned transaction ready to sign and send. Supports quote-then-swap, swap-instructions for custom transaction building, slippa
  name: Jupiter Swap API
  slug: swap-api
- description: Search Solana tokens by mint, symbol, or name; fetch metadata, verification status, tags, and trading metrics. Backs Jupiter's verified token list.
  name: Jupiter Tokens API
  slug: tokens-api
- description: USD pricing for up to 50 Solana tokens per request, sourced from on-chain aggregated liquidity. Used for portfolio valuation, charting, and quote previews.
  name: Jupiter Price API
  slug: price-api
- description: Create, query, and cancel on-chain trigger orders — single limit orders as well as one-cancels-the-other (OCO) and one-triggers-the-other (OTOCO) order structures.
  name: Jupiter Trigger API (Limit Orders)
  slug: trigger-api
- description: Schedule recurring (dollar-cost-averaging) swaps that execute on a time interval. Manage active DCA positions and fetch execution history.
  name: Jupiter Recurring API (DCA)
  slug: recurring-api
- description: REST interface to Jupiter Perpetuals — fetch markets, positions, funding, pricing, and build open / close / modify position transactions.
  name: Jupiter Perps API
  slug: perps-api
- description: Lending product API for supplying, borrowing, repaying, withdrawing, and executing flash loans against Jupiter Lend markets.
  name: Jupiter Lend API
  slug: lend-api
- description: Binary prediction-market API for browsing markets, fetching prices and positions, and constructing trade transactions.
  name: Jupiter Prediction API
  slug: prediction-api
- description: Public, no-key, rate-limited mirror of the Jupiter API surface intended for experimentation, demos, and low-volume integrations.
  name: Jupiter Lite API
  slug: lite-api
- description: Open-source embeddable swap widget that drops a fully-featured Jupiter swap experience into any web app with a few lines of code.
  name: Jupiter Terminal
  slug: terminal
- baseURL: https://api.jup.ag/swap
  baseurl_source: declared
  conformant_ops: 1
  description: The Events API from Jupiter — 6 operation(s) for events.
  name: Jupiter Events API
  phrasing_intents:
  - id: getEventsSearch
    intent: Search prediction events by title
    question: How do I find prediction events by keyword?
  - id: getEvents
    intent: List prediction events
    question: What binary prediction events are available?
  - id: getEventsByEventId
    intent: Get one prediction event
    question: What are the details of a single prediction event?
  - id: getEventsSuggestedByPubkey
    intent: Suggest prediction events for a wallet
    question: Which prediction events are suggested for my wallet?
  - id: getEventsScores
    intent: Get live scores for several events
    question: How do I get live scores for many sports events at once?
  - id: getEventsByEventIdScore
    intent: Get the live score of one event
    question: What is the current score of a sports event?
  phrasing_ops: 6
  slug: jupiter-ag-events-api
- baseURL: https://api.jup.ag/swap
  baseurl_source: declared
  description: The Forecast API from Jupiter — 1 operation(s) for forecast.
  name: Jupiter Forecast API
  phrasing_intents:
  - id: getForecast
    intent: Get a market's forecast history
    question: How has the forecast for a prediction market changed over time?
  phrasing_ops: 1
  slug: jupiter-ag-forecast-api
- baseURL: https://api.jup.ag/swap
  baseurl_source: declared
  description: The History API from Jupiter — 1 operation(s) for history.
  name: Jupiter History API
  phrasing_intents:
  - id: getHistory
    intent: Get order, fill, settlement and claim history
    question: What has happened to a position on the prediction market?
  phrasing_ops: 1
  slug: jupiter-ag-history-api
- baseURL: https://api.jup.ag/swap
  baseurl_source: declared
  conformant_ops: 1
  description: The Leaderboards API from Jupiter — 1 operation(s) for leaderboards.
  name: Jupiter Leaderboards API
  phrasing_intents:
  - id: getLeaderboards
    intent: Rank traders by P&L, volume or win rate
    question: Who are the top traders over the last week by P&L?
  phrasing_ops: 1
  slug: jupiter-ag-leaderboards-api
- baseURL: https://api.jup.ag/swap
  baseurl_source: declared
  conformant_ops: 0
  description: The Markets API from Jupiter — 3 operation(s) for markets.
  name: Jupiter Markets API
  phrasing_intents:
  - id: getEventsByEventIdMarkets
    intent: List the markets of an event
    question: What YES/NO markets exist for a prediction event?
  - id: getEventsByEventIdMarketsByMarketId
    intent: Get one market within an event
    question: What are the rules and current prices of a single market in an event?
  - id: getMarketsByMarketId
    intent: Get a market by its id
    question: Can I look up a market's title and pricing by its id?
  phrasing_ops: 3
  slug: jupiter-ag-markets-api
- baseURL: https://api.jup.ag/swap
  baseurl_source: declared
  conformant_ops: 1
  description: The Orderbook API from Jupiter — 1 operation(s) for orderbook.
  name: Jupiter Orderbook API
  phrasing_intents:
  - id: getOrderbookByMarketId
    intent: Get the order book for a prediction market
    question: What are the current YES and NO contract prices and depth for a prediction market?
  phrasing_ops: 1
  slug: jupiter-ag-orderbook-api
- baseURL: https://api.jup.ag/swap
  baseurl_source: declared
  description: The Orders API from Jupiter — 4 operation(s) for orders.
  name: Jupiter Orders API
  phrasing_intents:
  - id: getOrders
    intent: List prediction market orders
    question: Which prediction market orders have I placed?
  - id: postOrders
    intent: Build a prediction market order
    question: How do I buy or sell YES or NO contracts on a prediction market?
  - id: postExecute
    intent: Execute a signed prediction market order
    question: How do I submit a signed prediction market order for execution?
  - id: getOrdersByOrderPubkey
    intent: Get a prediction market order
    question: What market, side and size does a specific order have?
  - id: getOrdersStatusByOrderPubkey
    intent: Check a prediction market order's status
    question: Has my prediction market order filled yet?
  phrasing_ops: 5
  slug: jupiter-ag-orders-api
- baseURL: https://api.jup.ag/swap
  baseurl_source: declared
  description: The Profile API from Jupiter — 2 operation(s) for profile.
  name: Jupiter Profile API
  phrasing_intents:
  - id: getProfilesByOwnerPubkey
    intent: Get a wallet's trading profile
    question: What is a wallet's realised P&L, volume and portfolio value?
  - id: getProfilesByOwnerPubkeyPnlHistory
    intent: Get a wallet's P&L history
    question: How has a wallet's profit and loss changed over time?
  phrasing_ops: 2
  slug: jupiter-ag-profile-api
- baseURL: https://api.jup.ag/swap
  baseurl_source: declared
  conformant_ops: 1
  description: The Trades API from Jupiter — 1 operation(s) for trades.
  name: Jupiter Trades API
  phrasing_intents:
  - id: getTrades
    intent: Get recent fills across the exchange
    question: What trades have happened recently on the exchange?
  phrasing_ops: 1
  slug: jupiter-ag-trades-api
- baseURL: https://api.jup.ag/swap
  baseurl_source: declared
  conformant_ops: 1
  description: The Trading API from Jupiter — 1 operation(s) for trading.
  name: Jupiter Trading API
  phrasing_intents:
  - id: getTradingStatus
    intent: Check whether trading is active
    question: Is the prediction market currently accepting orders?
  phrasing_ops: 1
  slug: jupiter-ag-trading-api
- baseURL: https://api.jup.ag/swap
  baseurl_source: declared
  conformant_ops: 1
  description: The Vault API from Jupiter — 1 operation(s) for vault.
  name: Jupiter Vault API
  phrasing_intents:
  - id: getVaultInfo
    intent: Get the vault settlement account info
    question: What is the public key of the vault settlement account?
  phrasing_ops: 1
  slug: jupiter-ag-vault-api
- baseURL: https://api.jup.ag/ultra/v1
  baseurl_source: declared
  description: The Balances API from Jupiter, for balances.
  name: Jupiter Balances API
  slug: jupiter-ag-balances-api
- baseURL: https://api.jup.ag/lend/v1
  baseurl_source: declared
  description: Vault discovery, position lookup, and operate transaction building
  name: Jupiter Borrow API
  slug: jupiter-ag-borrow-api
- baseURL: https://api.jup.ag/trigger/v1
  baseurl_source: declared
  description: The CancelOrders API from Jupiter, for cancelorders.
  name: Jupiter Cancel Orders API
  slug: jupiter-ag-cancelorders-api
- baseURL: https://api.jup.ag/studio/v1
  baseurl_source: declared
  description: The Dbc API from Jupiter, for dbc.
  name: Jupiter Dbc API
  slug: jupiter-ag-dbc-api
- baseURL: https://api.jup.ag/studio/v1
  baseurl_source: declared
  description: The Dbc Pool API from Jupiter, for dbc pool.
  name: Jupiter Dbc Pool API
  slug: jupiter-ag-dbc-pool-api
- baseURL: https://api.jup.ag/lend/v1
  baseurl_source: declared
  description: The Earn API from Jupiter, for earn.
  name: Jupiter Earn API
  slug: jupiter-ag-earn-api
- baseURL: https://api.jup.ag/recurring/v1
  baseurl_source: declared
  description: The GetRecurringOrders API from Jupiter, for getrecurringorders.
  name: Jupiter Get Recurring Orders API
  slug: jupiter-ag-getrecurringorders-api
- baseURL: https://api.jup.ag/trigger/v1
  baseurl_source: declared
  description: The GetTriggerOrders API from Jupiter, for gettriggerorders.
  name: Jupiter Get Trigger Orders API
  slug: jupiter-ag-gettriggerorders-api
- baseURL: https://api.jup.ag/swap/v2/jupiterz
  baseurl_source: declared
  description: The Global Order API from Jupiter, for global order.
  name: Jupiter Global Order API
  slug: jupiter-ag-global-order-api
- baseURL: https://api.jup.ag/ultra/v1
  baseurl_source: declared
  description: The Holdings API from Jupiter, for holdings.
  name: Jupiter Holdings API
  slug: jupiter-ag-holdings-api
- baseURL: https://api.jup.ag/recurring/v1
  baseurl_source: declared
  description: The PriceDeposit API from Jupiter, for pricedeposit.
  name: Jupiter Price Deposit API
  slug: jupiter-ag-pricedeposit-api
- baseURL: https://api.jup.ag/recurring/v1
  baseurl_source: declared
  description: The PriceWithdraw API from Jupiter, for pricewithdraw.
  name: Jupiter Price Withdraw API
  slug: jupiter-ag-pricewithdraw-api
- baseURL: https://api.jup.ag/ultra/v1
  baseurl_source: declared
  description: The Search API from Jupiter, for search.
  name: Jupiter Search API
  slug: jupiter-ag-search-api
- baseURL: https://api.jup.ag/ultra/v1
  baseurl_source: declared
  description: The Shield API from Jupiter, for shield.
  name: Jupiter Shield API
  slug: jupiter-ag-shield-api
- baseURL: https://api.jup.ag/swap/v1
  baseurl_source: declared
  description: The Swap API from Jupiter, for swap.
  name: Jupiter Swap API
  slug: jupiter-ag-swap-api
- baseURL: https://api.jup.ag/recurring/v1
  baseurl_source: declared
  description: The CancelOrder API from Jupiter, for cancelorder.
  name: Jupiter Cancel Order API
  slug: jupiter-ag-cancelorder-api
- baseURL: https://api.jup.ag/recurring/v1
  baseurl_source: declared
  description: The CreateOrder API from Jupiter, for createorder.
  name: Jupiter Create Order API
  slug: jupiter-ag-createorder-api
- baseURL: https://api.jup.ag/recurring/v1
  baseurl_source: declared
  description: The Execute API from Jupiter, for execute.
  name: Jupiter Execute API
  slug: jupiter-ag-execute-api
- baseURL: https://api.jup.ag/ultra/v1
  baseurl_source: declared
  description: The Order API from Jupiter, for order.
  name: Jupiter Order API
  slug: jupiter-ag-order-api
- baseURL: https://api.jup.ag/portfolio/v2
  baseurl_source: declared
  description: The Positions API from Jupiter, for positions.
  name: Jupiter Positions API
  phrasing_intents:
  - id: getPositions
    intent: List onchain prediction market positions
    question: Which YES and NO positions does a wallet hold in a prediction market?
  - id: deletePositions
    intent: Sell all open positions of a wallet
    question: How do I close every open position in a prediction market wallet at once?
  - id: getPositionsByPositionPubkey
    intent: Get one prediction market position
    question: What side and unrealised P&L does a single position have?
  - id: deletePositionsByPositionPubkey
    intent: Close one prediction market position
    question: How do I close a single open position before the market resolves?
  - id: postPositionsByPositionPubkeyClaim
    intent: Claim a winning prediction market position
    question: How do I claim the payout of a winning position after the market resolves?
  phrasing_ops: 5
  slug: jupiter-ag-positions-api
artifact_total: 99
collections:
- collection_type: open
  name: Jupiter Swap API
  slug: open-jupiter-ag-swap-api
- collection_type: open
  name: Jupiter Swap API
  slug: open-jupiter-ag
common:
- group: build
  href: https://artifacts.apis.io/jupiter-ag/packages/jupiter-ag-packages.yml
  title: ''
  type: SDKs
  url: packages/jupiter-ag-packages.yml
- group: build
  href: https://artifacts.apis.io/jupiter-ag/packages/jupiter-ag-packages.yml
  title: ''
  type: Packages
  url: packages/jupiter-ag-packages.yml
- group: other
  href: https://artifacts.apis.io/jupiter-ag/a2a/jupiter-ag-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/jupiter-ag-a2a.yml
- group: design
  href: https://artifacts.apis.io/jupiter-ag/rules/jupiter-ag-rules.yml
  title: ''
  type: Spectral
  url: rules/jupiter-ag-rules.yml
- group: design
  href: https://artifacts.apis.io/jupiter-ag/json-ld/jupiter-ag-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jupiter-ag-context.jsonld
- group: design
  href: https://artifacts.apis.io/jupiter-ag/vocabulary/jupiter-ag-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jupiter-ag-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/jupiter-ag/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jupiter-ag/data-model/jupiter-ag-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jupiter-ag-data-model.yml
- group: build
  href: https://artifacts.apis.io/jupiter-ag/cli/jupiter-ag-cli.yml
  title: ''
  type: CLI
  url: cli/jupiter-ag-cli.yml
- group: design
  href: https://artifacts.apis.io/jupiter-ag/errors/jupiter-ag-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jupiter-ag-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jupiter-ag/conformance/jupiter-ag-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jupiter-ag-conformance.yml
- group: other
  href: https://artifacts.apis.io/jupiter-ag/overlays/jupiter-ag-events-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/jupiter-ag-events-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/jupiter-ag/llms/jupiter-ag-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jupiter-ag-llms.txt
- group: agent
  href: https://artifacts.apis.io/jupiter-ag/well-known/jupiter-ag-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jupiter-ag-well-known.yml
- group: other
  href: https://artifacts.apis.io/jupiter-ag/hosts/jupiter-ag-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jupiter-ag-hosts.yml
- group: build
  href: https://artifacts.apis.io/jupiter-ag/integrations/jupiter-ag-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/jupiter-ag-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/jupiter-ag/vendors/jupiter-ag-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jupiter-ag-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jup.ag/mobile/terms
- group: operate
  title: ''
  type: Support
  url: https://support.jup.ag/
- group: auth
  title: ''
  type: Security
  url: https://jup.ag/wallet/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.jup.ag/user-docs/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://developers.jup.ag/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.jup.ag/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.jup.ag/docs/get-started/environment-setup
- group: docs
  title: ''
  type: APIReference
  url: https://developers.jup.ag/docs/llms.txt
- group: other
  href: https://artifacts.apis.io/jupiter-ag/capabilities/jupiter-ag-capability-edges.yml
  title: Jupiter Business Capability Map
  type: CapabilityMap
  url: capabilities/jupiter-ag-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/jupiter-ag/plans/jupiter-ag-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jupiter-ag-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jupiter-ag/rate-limits/jupiter-ag-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jupiter-ag-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jupiter-ag/finops/jupiter-ag-finops.yml
  title: ''
  type: FinOps
  url: finops/jupiter-ag-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/jup-ag/jupiter-quote-api-node/issues
- group: agent
  href: https://artifacts.apis.io/jupiter-ag/agentic-access/jupiter-ag-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jupiter-ag-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/jupiter-ag/security/jupiter-ag-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jupiter-ag-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/jupiter-ag/authentication/jupiter-ag-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jupiter-ag-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://jup.ag
- group: other
  title: ''
  type: Developers
  url: https://dev.jup.ag
- group: docs
  title: ''
  type: Documentation
  url: https://dev.jup.ag/docs
- group: build
  title: ''
  type: GitHub
  url: https://github.com/jup-ag
- group: company
  title: ''
  type: Twitter
  url: https://x.com/JupiterExchange
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/jup
created: '2026-05-23'
description: Jupiter is the liquidity infrastructure powering the majority of DeFi on Solana. It aggregates spot DEXes, runs leveraged perpetuals, supports limit orders, dollar cost averaging, lending and flash loans, prediction markets, and a token launchpad. Developers integrate via production-grade REST APIs at api.jup.ag (and the rate- limited lite-api.jup.ag) covering Swap, Tokens, Price, Lend, Trigger (limit orders), Recurring (DCA), Perps, and Prediction, all behind a single API key. Open-source SDKs and the Jupiter Terminal embed widget extend the platform to wallets, exchanges, and apps.
finops:
- has_sources: false
  method: generated
  name: Jupiter Finops
  primary_unit: ''
  service_category: API
  slug: jupiter-ag-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jupiter-ag.png
json_schemas:
- name: BorrowPosition
  property_count: 17
  slug: jupiter-ag-borrow-position
- name: BorrowVault
  property_count: 42
  slug: jupiter-ag-borrow-vault
- name: ClaimPositionRequest
  property_count: 1
  slug: jupiter-ag-claim-position-request
- name: ClaimPositionResponse
  property_count: 3
  slug: jupiter-ag-claim-position-response
- name: CloseAllPositionsRequest
  property_count: 2
  slug: jupiter-ag-close-all-positions-request
- name: ClosePositionRequest
  property_count: 1
  slug: jupiter-ag-close-position-request
- name: CloseRecurring
  property_count: 3
  slug: jupiter-ag-close-recurring
- name: CreateClaimFeeDBCTransactionRequestBody
  property_count: 3
  slug: jupiter-ag-create-claim-fee-dbctransaction-request-body
- name: CreateDBCTransactionRequestBody
  property_count: 8
  slug: jupiter-ag-create-dbctransaction-request-body
- name: CreateDBCTransactionResponse
  property_count: 5
  slug: jupiter-ag-create-dbctransaction-response
- name: CreateOrderRequest
  property_count: 10
  slug: jupiter-ag-create-order-request
- name: CreateOrderResponse
  property_count: 9
  slug: jupiter-ag-create-order-response
- name: CreateRecurring
  property_count: 4
  slug: jupiter-ag-create-recurring
- name: DepositPriceRecurring
  property_count: 3
  slug: jupiter-ag-deposit-price-recurring
- name: EarnAmountRequestBody
  property_count: 3
  slug: jupiter-ag-earn-amount-request-body
- name: EarnSharesRequestBody
  property_count: 3
  slug: jupiter-ag-earn-shares-request-body
- name: Event
  property_count: 14
  slug: jupiter-ag-event
- name: ExecuteRequest
  property_count: 3
  slug: jupiter-ag-execute-request
- name: ExecuteResponse
  property_count: 4
  slug: jupiter-ag-execute-response
- name: GameScore
  property_count: 13
  slug: jupiter-ag-game-score
- name: GetRecurringOrderResponse
  property_count: 0
  slug: jupiter-ag-get-recurring-order-response
- name: HistoryEvent
  property_count: 39
  slug: jupiter-ag-history-event
- name: HoldingsResponse
  property_count: 4
  slug: jupiter-ag-holdings-response
- name: InstructionResponse
  property_count: 3
  slug: jupiter-ag-instruction-response
- name: Market
  property_count: 27
  slug: jupiter-ag-market
- name: MintInformation
  property_count: 45
  slug: jupiter-ag-mint-information
- name: NativeHoldingsResponse
  property_count: 3
  slug: jupiter-ag-native-holdings-response
- name: OperateInstructionsResponse
  property_count: 3
  slug: jupiter-ag-operate-instructions-response
- name: OperatePayload
  property_count: 6
  slug: jupiter-ag-operate-payload
- name: OperateTransactionResponse
  property_count: 2
  slug: jupiter-ag-operate-transaction-response
- name: Order
  property_count: 27
  slug: jupiter-ag-order
- name: Pagination
  property_count: 4
  slug: jupiter-ag-pagination
- name: Position
  property_count: 37
  slug: jupiter-ag-position
- name: QuoteResponse
  property_count: 10
  slug: jupiter-ag-quote-response
- name: RecurringResponse
  property_count: 2
  slug: jupiter-ag-recurring-response
- name: SubmitDBCTransactionRequestBody
  property_count: 4
  slug: jupiter-ag-submit-dbctransaction-request-body
- name: SwapInstructionsResponse
  property_count: 6
  slug: jupiter-ag-swap-instructions-response
- name: SwapRequest
  property_count: 16
  slug: jupiter-ag-swap-request
- name: SwapResponse
  property_count: 3
  slug: jupiter-ag-swap-response
- name: TradingStatusResponse
  property_count: 1
  slug: jupiter-ag-trading-status-response
- name: TransactionResponse
  property_count: 1
  slug: jupiter-ag-transaction-response
- name: UserEarningsResponse
  property_count: 4
  slug: jupiter-ag-user-earnings-response
- name: UserPositionsResponse
  property_count: 0
  slug: jupiter-ag-user-positions-response
- name: WithdrawPriceRecurring
  property_count: 4
  slug: jupiter-ag-withdraw-price-recurring
jsonld:
- class_count: 102
  name: Jupiter Ag Context
  property_count: 479
  slug: jupiter-ag-context
layout: provider
modified: '2026-05-23'
name: Jupiter
nav: Providers
network: true
overview: 'Jupiter publishes 14 API contracts, indexed on the [APIs.io](https://apis.io/) network as 41 APIs, including Events API, Forecast API, History API, and 38 more. Tagged areas include Solana, DeFi, DEX Aggregator, Swap, and Perpetuals.


  The Jupiter catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Jupiter''s developer surface includes CLI, support, pricing, getting-started guide, API reference, authentication, documentation, and 32 more developer resources.'
plans:
- name: Jupiter Plans Pricing
  plan_count: 1
  slug: jupiter-ag-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 2
  name: Jupiter Rate Limits
  slug: jupiter-ag-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Jupiter API Rules
  rule_count: 57
  severity_counts:
    error: 38
    hint: 0
    info: 5
    warn: 14
  slug: jupiter-ag-rules
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.42
  coverage:
    artifact_dirs: 33
    catalog_earned: 69.8
    catalog_earned_first_party: 0.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 76.0
    discoverability: 78.6
    operational_transparency: 19.0
  previous_composite: 54.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 87.1
      total: 31
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jupiter-ag/jupiter-ag-2026-06-20T183836.png
security:
- kind: authentication
  name: Jupiter Authentication
  slug: jupiter-ag-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Jupiter Domain Security
  slug: jupiter-ag-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: jupiter-ag-borrow-flow
  slug: jupiter-ag-borrow-flow
  url: https://artifacts.apis.io/jupiter-ag/skills/jupiter-ag-borrow-flow.md
- name: jupiter-ag-close-all-positions
  slug: jupiter-ag-close-all-positions
  url: https://artifacts.apis.io/jupiter-ag/skills/jupiter-ag-close-all-positions.md
- name: jupiter-ag-create-and-execute-order
  slug: jupiter-ag-create-and-execute-order
  url: https://artifacts.apis.io/jupiter-ag/skills/jupiter-ag-create-and-execute-order.md
- name: jupiter-ag-get-jupiterz-quote-and-execute
  slug: jupiter-ag-get-jupiterz-quote-and-execute
  url: https://artifacts.apis.io/jupiter-ag/skills/jupiter-ag-get-jupiterz-quote-and-execute.md
slug: jupiter-ag
tags:
- Solana
- DeFi
- DEX Aggregator
- Swap
- Perpetuals
- Limit Orders
- DCA
- Lending
website: https://jup.ag
---
